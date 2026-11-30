"""Approved read-only Git plumbing. No shell, hooks, GC, or history mutation."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
from .filesystem import RUNTIME, within, reparse


def run(root, args, cancel=None, input_data=None, timeout=120, output_file=None):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_TERMINAL_PROMPT='0',
               GIT_NO_REPLACE_OBJECTS='1', GIT_NO_LAZY_FETCH='1')
    # Inherited Git environment must not redirect the selected repository.
    for key in list(env):
        if key.startswith('GIT_') and key not in ('GIT_OPTIONAL_LOCKS', 'GIT_TERMINAL_PROMPT',
                                                 'GIT_NO_REPLACE_OBJECTS', 'GIT_NO_LAZY_FETCH'):
            env.pop(key)
    command = ['git', '--no-pager', '-c', 'core.fsmonitor=false', '-c', 'core.hooksPath=/dev/null',
               '-c', 'core.untrackedCache=false', '-c', 'protocol.allow=never', '-C', str(root)] + args
    proc = subprocess.Popen(command, stdin=subprocess.PIPE if input_data is not None else subprocess.DEVNULL,
                            stdout=output_file or subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    start = time.monotonic()
    first = True
    try:
        while True:
            if cancel and cancel.is_set():
                raise InterruptedError('Git analysis cancelled')
            if time.monotonic() - start > timeout:
                raise TimeoutError('Git command timed out; results are incomplete')
            try:
                out, err = proc.communicate(input=input_data if first else None, timeout=.2)
                if proc.returncode:
                    raise ValueError(err.decode('utf-8', 'replace')[:3000])
                return out or b''
            except subprocess.TimeoutExpired:
                first = False
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.communicate()


def context(root):
    root = root.resolve(strict=True)
    try:
        top = Path(os.fsdecode(run(root, ['rev-parse', '--show-toplevel'])).strip()).resolve()
        if top != root:
            raise ValueError('Select the repository root, not a child folder')
        gitdir = Path(os.fsdecode(run(root, ['rev-parse', '--absolute-git-dir'])).strip()).resolve()
        common = Path(os.fsdecode(run(root, ['rev-parse', '--path-format=absolute', '--git-common-dir'])).strip()).resolve()
        external = [str(p) for p in {gitdir, common} if not within(p, root)]
        return dict(available=True, gitdir=str(gitdir), common=str(common), external=external,
                    limitation='External Git storage is identified but is not traversed. Git plumbing may read its repository metadata.' if external else '')
    except FileNotFoundError:
        return _unavailable(root, 'Git executable unavailable; file scan only')
    except ValueError as exc:
        return _unavailable(root, str(exc))


def _unavailable(root, error):
    result = dict(available=False, error=error, external=[])
    marker = root/'.git'
    if marker.is_dir() and not reparse(marker.lstat()):
        result.update(gitdir=str(marker), common=str(marker))
    return result


def status(root, ctx, cancel=None):
    if not ctx['available']:
        return {}, [], [], 'unavailable'
    data = run(root, ['status', '--porcelain=v1', '-z', '--untracked-files=all', '--ignored=matching'], cancel)
    tracked = set(os.fsdecode(p) for p in run(root, ['ls-files', '-z'], cancel).split(b'\0') if p)
    records, deleted = {}, []
    entries = iter(data.split(b'\0'))
    for entry in entries:
        if not entry:
            continue
        code, name = os.fsdecode(entry[:2]), os.fsdecode(entry[3:])
        if 'R' in code or 'C' in code:
            next(entries, None)
        records[name] = code
        if 'D' in code:
            deleted.append(dict(path=name, git_status=code, working_bytes=0,
                                historical_size=None, note='Pre-existing deletion; no recoverable working bytes'))
    # ls-files --stage exposes index sizes via object metadata, without opening old contents.
    index = run(root, ['ls-files', '--stage', '-z'], cancel)
    object_ids = {}
    for row in index.split(b'\0'):
        if b'\t' not in row:
            continue
        meta, name = row.split(b'\t', 1)
        fields = meta.split()
        if len(fields) == 3:
            object_ids[os.fsdecode(name)] = fields[1]
    missing_ids = [(d, object_ids.get(d['path'])) for d in deleted]
    valid = [(d, oid) for d, oid in missing_ids if oid]
    if valid:
        lines = run(root, ['cat-file', '--batch-check=%(objectsize)'], cancel,
                    b'\n'.join(oid for _, oid in valid)+b'\n').splitlines()
        for (item, _), size in zip(valid, lines):
            if size.isdigit():
                item['historical_size'] = int(size)
    refs = run(root, ['for-each-ref', '--format=%(refname) %(objectname)'], cancel)
    try:
        head = run(root, ['rev-parse', '--verify', 'HEAD'], cancel)
    except ValueError:
        head = b'unborn'
    fingerprint = hashlib.sha256(data + index + refs + head).hexdigest()
    return records, tracked, deleted, fingerprint


def file_status(root, relative, tracked, cancel):
    # Whole-repository porcelain preserves rename pairing; a pathspec can turn
    # a staged rename into an apparent addition and invalidate a correct plan.
    data = run(root, ['status', '--porcelain=v1', '-z', '--ignored=matching', '--untracked-files=all'], cancel)
    entries = iter(data.split(b'\0'))
    ignored = False
    for entry in entries:
        if not entry:
            continue
        code, path = os.fsdecode(entry[:2]), os.fsdecode(entry[3:])
        if 'R' in code or 'C' in code:
            next(entries, None)
        if path == relative:
            return code
        if code == '!!' and path.endswith('/') and relative.startswith(path):
            ignored = True
    return '!!' if ignored and not tracked else '  ' if tracked else '??'


def git_storage(root, ctx, cancel=None):
    result = dict(internal_bytes=0, external=ctx.get('external', []), packs=[], loose_bytes=0,
                  loose_count=0, other_bytes=0, errors=[])
    # Count selected-root Git directories once, never follow reparse points.
    bases = sorted(set(Path(ctx[k]) for k in ('gitdir', 'common') if k in ctx), key=lambda p: len(p.parts))
    visited = []
    for base in bases:
        if not within(base, root) or any(within(base, p) for p in visited):
            continue
        visited.append(base)
        for directory, dirs, files in os.walk(base, followlinks=False, onerror=lambda e: result['errors'].append(str(e))):
            if cancel and cancel.is_set():
                raise InterruptedError('Cancelled')
            for d in list(dirs):
                try:
                    if reparse((Path(directory)/d).lstat()):
                        dirs.remove(d)
                except OSError as exc:
                    dirs.remove(d)
                    result['errors'].append(str(exc))
            for name in files:
                p = Path(directory)/name
                try:
                    info = p.lstat()
                    if reparse(info):
                        continue
                    size = info.st_size
                    result['internal_bytes'] += size
                    rel = p.relative_to(base).as_posix()
                    if rel.startswith('objects/pack/'):
                        result['packs'].append(dict(path=rel, size=size, mtime_ns=info.st_mtime_ns,
                                                    identity=[info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns]))
                    elif rel.startswith('objects/') and len(p.parent.name) == 2:
                        result['loose_bytes'] += size
                        result['loose_count'] += 1
                    else:
                        result['other_bytes'] += size
                except OSError as exc:
                    result['errors'].append(f'{p}: {exc}')
    if ctx['available']:
        try:
            result['count_objects'] = run(root, ['count-objects', '-v'], cancel).decode('utf-8', 'replace')
            result['external_alternates'] = [line.partition(': ')[2] for line in result['count_objects'].splitlines()
                                             if line.startswith('alternate: ')]
            result['external'] = sorted(set(result['external']+result['external_alternates']))
        except (ValueError, OSError) as exc:
            result['errors'].append(str(exc))
    else:
        result['errors'].append(ctx.get('error', 'Git unavailable; raw internal metadata only'))
    result['packs'].sort(key=lambda p: p['size'], reverse=True)
    return result


def history(root, ctx, cancel, progress):
    if not ctx['available']:
        raise ValueError(ctx.get('error', 'Git unavailable'))
    RUNTIME.mkdir(exist_ok=True)
    # Spool plumbing output to disk; never send the object inventory to the browser.
    with tempfile.TemporaryFile(dir=RUNTIME) as listing, tempfile.TemporaryFile(dir=RUNTIME) as checked:
        run(root, ['rev-list', '--objects', '--all', '--reflog'], cancel, timeout=600, output_file=listing)
        listing.seek(0)
        names = {}
        for row in listing:
            if cancel.is_set():
                raise InterruptedError('Cancelled')
            oid, _, name = row.rstrip(b'\n').partition(b' ')
            names[oid.decode('ascii')] = name.decode('utf-8', 'replace')
        progress['message'] = f'Checking {len(names):,} reachable/reflog objects'
        # Batched bounded chunks keep cancellation responsive and memory bounded by IDs, not contents.
        largest, total, blobs = [], 0, 0
        keys = iter(names)
        while True:
            batch = []
            for _ in range(2000):
                value = next(keys, None)
                if value is None:
                    break
                batch.append(value)
            if not batch:
                break
            out = run(root, ['cat-file', '--batch-check=%(objectname) %(objecttype) %(objectsize) %(objectsize:disk)'],
                      cancel, ('\n'.join(batch)+'\n').encode())
            for line in out.splitlines():
                fields = line.split()
                if len(fields) != 4 or fields[1] != b'blob':
                    continue
                oid, _, size, disk = fields
                size, disk = int(size), int(disk)
                total += size
                blobs += 1
                largest.append(dict(oid=oid.decode(), path=names[oid.decode()], size=size, compressed_object_bytes=disk))
            largest = sorted(largest, key=lambda x: x['size'], reverse=True)[:100]
            progress['processed'] = progress.get('processed', 0)+len(batch)
        for item in largest[:20]:
            try:
                item['commit'] = run(root, ['log', '--all', '--reflog', '-1', '--format=%h %aI %s',
                                           '--find-object='+item['oid']], cancel, timeout=20).decode('utf-8', 'replace').strip()
            except (ValueError, TimeoutError) as exc:
                item['commit'] = f'Unavailable: {exc}'
        return dict(largest=largest, blob_count=blobs, logical_blob_bytes=total,
                    scope='Objects reachable from local refs and reflogs; not a proof of all-object reachability. Unreachable objects, alternates, remote refs and expired reflogs limit coverage.',
                    explanation='Blob bytes are uncompressed content; objectsize:disk describes one object representation and delta bases may be shared. Neither sum equals physical pack totals. Deleting a working file or committing its deletion retains earlier blobs.')
