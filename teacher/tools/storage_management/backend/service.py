"""Session-scoped workers, plan approval, and auditable permanent deletion."""
from collections import defaultdict
import copy
from pathlib import Path
import threading
import uuid
from contextlib import nullcontext
from . import git_service as git
from . import reports
from .filesystem import APP, within, safe_path, hash_file, identity, reparse, delete_exact, preserve_copy
from .scanner import scan, now


class Service:
    def __init__(self):
        self.lock = threading.RLock()
        self.session = None
        self.jobs = {}
        self.report = None
        self.plans = {}
        self.receipts = {}
        self.history_cache = {}
        self.prior = None

    def select(self, path):
        with self.lock:
            if any(j['kind'] == 'delete' and j['state'] == 'running' for j in self.jobs.values()):
                raise ValueError('Wait for the active deletion receipt before switching repositories')
            if not isinstance(path, str) or not Path(path).is_absolute():
                raise ValueError('Enter an absolute repository path')
            candidate = Path(path)
            if reparse(candidate.lstat()) or not candidate.is_dir():
                raise ValueError('Select a real directory, not a link or junction')
            root = candidate.resolve(strict=True)
            self.disconnect()
            ctx = git.context(root)
            if ctx.get('error', '').startswith('Select the repository root'):
                raise ValueError(ctx['error'])
            self.session = dict(id=uuid.uuid4().hex, root=root, root_identity=identity(root.stat())[:2],
                                git=ctx, git_marker=self._marker(root), write=False, selected=now())
            return self.session_info()

    def disconnect(self):
        with self.lock:
            if any(j['kind'] == 'delete' and j['state'] == 'running' for j in self.jobs.values()):
                raise ValueError('Deletion is completing; wait for its receipt')
            for job in self.jobs.values():
                job['cancel'].set()
            self.session = None
            self.report = None
            self.plans = {}
            self.history_cache = {}
            self.prior = None
            self.jobs = {}

    def require(self, sid):
        if not self.session or sid != self.session['id']:
            raise PermissionError('Session disconnected or repository switched; select again')
        if not self.session['root'].exists() or identity(self.session['root'].stat())[:2] != self.session['root_identity']:
            self.session['write'] = False
            raise PermissionError('Repository identity changed; reselect repository')
        if self._marker(self.session['root']) != self.session['git_marker']:
            self.session['write'] = False
            raise PermissionError('Git marker identity changed; reselect repository')
        return self.session

    @staticmethod
    def _marker(root):
        marker = root/'.git'
        try:
            info = marker.lstat()
            return identity(info) if marker.is_file() else identity(info)[:2]
        except FileNotFoundError:
            return None

    def session_info(self):
        s = self.session
        return dict(id=s['id'], repository=str(s['root']), write=s['write'], git=s['git'], selected=s['selected'])

    def start(self, kind, sid, payload=None):
        with self.lock:
            session = self.require(sid)
            if any(j['state'] == 'running' for j in self.jobs.values()):
                raise ValueError('A job is already running; cancel it or wait')
            job = dict(id=uuid.uuid4().hex, kind=kind, state='running', progress=dict(processed=0, message='Starting'),
                       cancel=threading.Event(), result=None, error=None)
            self.jobs[job['id']] = job
            thread = threading.Thread(target=self._worker, args=(job, session, payload or {}), daemon=True)
            thread.start()
            return self.job_info(job['id'])

    def _worker(self, job, session, payload):
        try:
            root, cancel, progress = session['root'], job['cancel'], job['progress']
            if job['kind'] == 'scan':
                result = scan(root, session['git'], cancel, progress)
                if cancel.is_set():
                    raise InterruptedError('Cancelled')
                reports.save('audits', result)
                with self.lock:
                    if self.session is not session:
                        raise InterruptedError('Repository switched')
                    self.prior, self.report = self.report, result
                    self.plans.clear()
                result = self.summary()
            elif job['kind'] == 'history':
                fresh = git.status(root, session['git'], cancel)[3]
                storage = git.git_storage(root, session['git'], cancel)
                # Reflogs and packs may change without worktree status changing.
                refs = git.run(root, ['reflog', 'show', '--all', '--format=%H %gD'], cancel)
                import hashlib
                key = hashlib.sha256((fresh+str(storage)).encode()+refs).hexdigest()
                result = self.history_cache.get(key)
                if not result:
                    result = git.history(root, session['git'], cancel, progress)
                    result.update(timestamp=now(), snapshot=key, storage=storage)
                    self.history_cache = {key: result}
            elif job['kind'] == 'duplicates':
                result = self._duplicates(session, cancel, progress)
            elif job['kind'] == 'plan':
                result = self._plan(session, payload, cancel, progress)
            elif job['kind'] == 'delete':
                result = self._delete(session, payload, cancel, progress)
            else:
                raise ValueError('Unknown job')
            with self.lock:
                if job['kind'] != 'delete' and (self.session is not session or cancel.is_set()):
                    raise InterruptedError('Session changed or operation cancelled; results discarded')
                job.update(state='done', result=result)
        except InterruptedError as exc:
            job.update(state='cancelled', error=str(exc))
        except Exception as exc:
            job.update(state='error', error=f'{type(exc).__name__}: {exc}')

    def job_info(self, jid):
        j = self.jobs[jid]
        return {k: copy.deepcopy(v) for k, v in j.items() if k != 'cancel'}

    def summary(self):
        if not self.report:
            raise ValueError('Scan the selected repository first')
        return {k: v for k, v in self.report.items() if k not in ('files', 'directories', 'extensions', 'guidance')}

    def file(self, path):
        if not self.report:
            raise ValueError('Scan first')
        result = next((f for f in self.report['files'] if f['path'] == path), None)
        if not result:
            raise ValueError('Path is not part of the fresh inventory')
        return result

    def scoped(self, session, relative, mutation=False):
        path = safe_path(session['root'], relative, protect_app=mutation)
        for key in ('gitdir', 'common'):
            if key in session['git'] and within(path, Path(session['git'][key])):
                raise ValueError('Git storage is protected')
        return path

    def details(self, session, relative):
        file = copy.deepcopy(self.file(relative))
        try:
            path = self.scoped(session, relative)
            file['changed_after_scan'] = identity(path.lstat()) != file['identity']
            if file['placeholder']:
                file['preview'] = 'Cloud placeholder: preview disabled to avoid hydration.'
            elif file['size'] > 256*1024:
                file['preview'] = 'Preview limited to text files no larger than 256 KiB.'
            elif file['changed_after_scan']:
                file['preview'] = 'File changed; rescan before reading or approving.'
            else:
                data = path.read_bytes()
                file['preview'] = data.decode('utf-8') if b'\0' not in data else 'Binary preview unavailable; open in its native application.'
        except (OSError, ValueError, UnicodeError) as exc:
            file.update(changed_after_scan=True, preview=f'Preview unavailable: {exc}')
        self.file(relative)['changed_after_scan'] = file.get('changed_after_scan')
        return file

    def override(self, path, classification, reason):
        if classification not in ('Safe to remove', 'Needs review', 'Keep') or not reason.strip():
            raise ValueError('Choose a classification and record a reason')
        f = self.file(path)
        if f['protected']:
            raise ValueError('Application files remain protected')
        f.setdefault('overrides', []).append(dict(previous=f['classification'], classification=classification, reason=reason, timestamp=now()))
        f['classification'] = classification
        self.plans.clear()
        return f

    def _duplicates(self, session, cancel, progress):
        if not self.report:
            raise ValueError('Scan first')
        groups = defaultdict(list)
        for f in self.report['files']:
            if not f['placeholder'] and not f['protected']:
                groups[f['size']].append(f)
        errors, hashed = [], 0
        for group in groups.values():
            if len(group) < 2:
                continue
            matches = defaultdict(list)
            for f in group:
                if cancel.is_set():
                    raise InterruptedError('Cancelled')
                try:
                    digest = hash_file(self.scoped(session, f['path']), cancel, f['identity'])
                    f['sha256'] = digest
                    matches[digest].append(f)
                    hashed += 1
                    progress.update(processed=hashed, message='Hashing duplicate candidates: '+f['path'])
                except (ValueError, OSError) as exc:
                    errors.append(dict(path=f['path'], error=str(exc)))
            for match in matches.values():
                if len(match) > 1:
                    for f in match:
                        f['duplicates'] = [x['path'] for x in match if x is not f]
                        if len({x['hardlink_key'] for x in match}) == 1:
                            f['evidence'].append('Identical hard links share storage; removing one is not a physical-space saving.')
        self.plans.clear()
        return dict(hashed=hashed, errors=errors, note='SHA-256 equality proves identical current content, not redundancy or retention permission.')

    def _plan(self, session, payload, cancel, progress):
        if not session['write']:
            raise PermissionError('Explicit write authorization is required')
        paths = payload.get('paths', [])
        if not isinstance(paths, list) or not paths or len(paths) > 1000 or len(set(paths)) != len(paths):
            raise ValueError('Select 1–1000 distinct exact files')
        if not self.report or self.report['stale'] or not self.report.get('references_indexed'):
            raise ValueError('A fresh, stable scan is required')
        fresh = git.status(session['root'], session['git'], cancel)[3]
        if git.context(session['root']) != session['git']:
            raise ValueError('Git directory configuration changed; reselect the repository')
        if fresh == 'unavailable' or fresh != self.report['git_fingerprint']:
            raise ValueError('Git checks unavailable or changed since scan; rescan before approval')
        entries = []
        for relative in paths:
            f = self.file(relative)
            if f['classification'] == 'Keep':
                raise ValueError('Record a reasoned override for Keep files before selecting them')
            path = self.scoped(session, relative, mutation=True)
            digest = hash_file(path, cancel, f['identity'])
            f['sha256'] = digest
            f['changed_after_scan'] = False
            preserved = None
            if f['duplicates']:
                for other in f['duplicates']:
                    if other not in paths:
                        other_file = self.file(other)
                        try:
                            other_path = self.scoped(session, other)
                            if hash_file(other_path, cancel, other_file['identity']) == digest:
                                preserved = dict(path=other, identity=other_file['identity'], sha256=digest)
                                break
                        except (OSError, ValueError):
                            pass
                if not preserved:
                    raise ValueError('A preserved identical copy outside the selection is required for '+relative)
            entry = copy.deepcopy(f)
            entry.update(sha256=digest, preserved_copy=preserved)
            entries.append(entry)
            progress.update(processed=len(entries), message='Verifying approval identity: '+relative)
        plan = dict(id=uuid.uuid4().hex, session=session['id'], scan=self.report['id'], repository=str(session['root']),
                    timestamp=now(), behavior='PERMANENT deletion of exact files; no recycle bin or quarantine',
                    bytes=sum(f['size'] for f in entries), count=len(entries), files=entries, git_fingerprint=fresh,
                    status_counts={key: sum(1 for f in entries if f['git_status'] == key) for key in sorted({f['git_status'] for f in entries})})
        with self.lock:
            self.require(session['id'])
            if cancel.is_set() or not session['write']:
                raise InterruptedError('Planning cancelled or write access revoked')
            reports.save('plans', plan)
            self.plans[plan['id']] = plan
        return plan

    def _delete(self, session, payload, cancel, progress):
        if not session['write'] or payload.get('confirmation') != 'DELETE':
            raise PermissionError('Explicit permanent deletion confirmation is required')
        plan = self.plans.pop(payload.get('plan'), None)
        if not plan or plan['session'] != session['id'] or plan['scan'] != self.report['id']:
            raise ValueError('Unknown, consumed, stale, or cross-session plan')
        root = session['root']
        self.require(session['id'])
        if git.context(root) != session['git']:
            raise ValueError('Git directory configuration changed; reselect the repository')
        if git.status(root, session['git'], cancel)[3] != plan['git_fingerprint']:
            raise ValueError('Git state changed after approval; create a fresh scan and plan')
        progress['message'] = 'Measuring live storage before deletion'
        before = scan(root, session['git'], cancel, progress, audit=False)
        if git.status(root, session['git'], cancel)[3] != plan['git_fingerprint']:
            raise ValueError('Git state changed during before-measurement; rescan and approve again')
        receipt = dict(id=uuid.uuid4().hex, plan=plan['id'], repository=str(root), started=now(), behavior=plan['behavior'],
                       results=[], existing_deletions=before['existing_deletions'], approved_bytes=plan['bytes'])
        protected = {f['path']: f['identity'] for f in before['files'] if f['protected']}
        # Reserve evidence before touching the first file. If this fails, no deletion occurs.
        reports.save('operations', dict(id=receipt['id'], started=receipt['started'], plan=plan, before=before['summary']))
        for f in plan['files']:
            row = dict(path=f['path'], absolute_path=f['absolute_path'], prior_sha256=f['sha256'], prior_size=f['size'],
                       prior_git_status=f['git_status'], prior_identity=f['identity'], timestamp=now(), result='skipped', error=None)
            try:
                if cancel.is_set():
                    raise ValueError('Cancelled before this file; prior deletions cannot be undone')
                self.require(session['id'])
                if not session['write']:
                    raise PermissionError('Write access revoked; remaining files skipped')
                path = self.scoped(session, f['path'], mutation=True)
                # Selected-file Git state can change independently of file bytes.
                code = git.file_status(root, f['path'], f['tracked'], cancel)
                if code != f['git_status']:
                    raise ValueError('Selected file Git status changed since approval')
                copy_info = f.get('preserved_copy')
                guard = nullcontext()
                if copy_info:
                    preserved_path = self.scoped(session, copy_info['path'])
                    guard = preserve_copy(preserved_path, copy_info['identity'], copy_info['sha256'])
                with guard:
                    delete_exact(root, f['path'], f['identity'], f['sha256'])
                if path.exists():
                    raise ValueError('Path still exists or was concurrently recreated')
                row['result'] = 'deleted'
            except Exception as exc:
                row['error'] = str(exc)
            receipt['results'].append(row)
            progress.update(processed=len(receipt['results']), message='Deleting exact approved files')
        # Always finish verification and receipt even after cancellation.
        after = None
        try:
            after = scan(root, session['git'], threading.Event(), progress, audit=False)
        except Exception as exc:
            receipt['post_scan_error'] = str(exc)
        missing = []
        for path in protected:
            try:
                self.scoped(session, path)
            except (OSError, ValueError):
                missing.append(path)
        comparison = reports.compare(before, after) if after else dict(added=[], removed=[], resized=[], logical_delta=None,
                    note='Post-deletion scan failed; no before/after storage delta can be claimed.')
        own = [r['path'] for r in receipt['results'] if r['result'] == 'deleted']
        receipt.update(completed=now(), before=before['summary'], after=after['summary'] if after else dict(total_bytes=None), comparison=comparison,
                       deleted_by_operation=own, concurrent_or_other_removed=sorted(set(comparison['removed'])-set(own)),
                       protected_missing=missing, protected_checked=len(protected),
                       verified_deleted_bytes=sum(r['prior_size'] for r in receipt['results'] if r['result'] == 'deleted'),
                       measurement_note='Before/after are fresh traversals including runtime artifacts present at each measurement. Operation evidence adds bytes; final receipt/audit persistence occurs after the measurement. Allocation may be unavailable and no physical-space savings are promised.')
        try:
            sealed = reports.save('receipts', receipt)
        except OSError as exc:
            import hashlib
            # Evidence remains downloadable even if the local disk becomes full.
            receipt['persistence_error'] = str(exc)
            sealed = dict(data=receipt, sha256=hashlib.sha256(reports.encoded(receipt)).hexdigest())
        self.receipts[receipt['id']] = sealed
        self.prior, self.report = before, after or dict(before, stale=True)
        self.plans.clear()
        return sealed
