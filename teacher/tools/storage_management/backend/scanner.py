"""Asynchronous inventory worker; no content hashing during traversal."""
from collections import defaultdict
from datetime import datetime, timezone
import os
from pathlib import Path
import stat
import uuid
from . import git_service as git
from .audit import classify, index_references
from .filesystem import APP, RUNTIME, metadata, reparse, within, identity, placeholder


def now():
    return datetime.now(timezone.utc).isoformat()


def totals(files, git_bytes=0):
    logical = sum(f['size'] for f in files)
    allocated = 0
    seen = set()
    complete = True
    for f in files:
        if f['allocated'] is None:
            complete = False
        elif f['hardlink_key'] not in seen:
            allocated += f['allocated']
            seen.add(f['hardlink_key'])
    return dict(working_bytes=logical, git_bytes=git_bytes, total_bytes=logical+git_bytes,
                allocated_working_bytes=allocated if complete else None,
                runtime_bytes=sum(f['size'] for f in files if f['category'] == 'application-runtime'),
                files=len(files), allocation_note='Allocated working bytes are inode-deduplicated when st_blocks is available; Git allocation is not included. Logical bytes count directory entries. Windows allocation is unavailable. Sparse files, compression, hard links and placeholders make logical size differ from disk usage.')


def scan(root, ctx, cancel, progress, audit=True):
    root = root.resolve(strict=True)
    start = now()
    root_identity = identity(root.stat())[:2]
    progress.update(message='Capturing guidance and Git status', processed=0)
    errors, files, boundaries, guidance = [], [], [], []
    git_error = None
    try:
        statuses, tracked, deleted, fingerprint = git.status(root, ctx, cancel)
    except (ValueError, OSError, TimeoutError) as exc:
        statuses, tracked, deleted, fingerprint = {}, set(), [], 'unavailable'
        git_error = str(exc)
        errors.append(dict(path='.git', error='Git status incomplete: '+str(exc)))
    ignored_dirs = sorted((p for p, code in statuses.items() if p.endswith('/') and code == '!!'), key=len, reverse=True)
    gitdirs = [Path(ctx[k]) for k in ('gitdir', 'common') if k in ctx and within(Path(ctx[k]), root)]

    def fail(exc):
        errors.append(dict(path=str(exc.filename), error=str(exc)))

    for directory, dirs, names in os.walk(root, topdown=True, onerror=fail, followlinks=False):
        if cancel.is_set():
            raise InterruptedError('Scan cancelled')
        base = Path(directory)
        for name in list(dirs):
            path = base/name
            rel = path.relative_to(root).as_posix()
            try:
                info = path.lstat()
                reason = None
                if name.lower() == '.git' or path in gitdirs:
                    reason = 'Git metadata (separate accounting)'
                elif reparse(info):
                    reason = 'Symlink/junction/reparse boundary; not traversed'
                elif (path/'.git').exists():
                    reason = 'Nested repository/submodule; not traversed, storage incomplete'
                if reason:
                    dirs.remove(name)
                    boundaries.append(dict(path=rel, reason=reason))
            except OSError as exc:
                dirs.remove(name)
                fail(exc)
        for name in names:
            if cancel.is_set():
                raise InterruptedError('Scan cancelled')
            path = base/name
            rel = path.relative_to(root).as_posix()
            try:
                info = path.lstat()
                if name.lower() == '.git':
                    boundaries.append(dict(path=rel, reason='Git pointer file (metadata)', size=info.st_size))
                    continue
                if (reparse(info) and not placeholder(info)) or not stat.S_ISREG(info.st_mode):
                    boundaries.append(dict(path=rel, reason='Link/reparse/special file; excluded', size=info.st_size))
                    continue
                code = statuses.get(rel, '  ' if rel in tracked else '??' if ctx['available'] and not git_error else '--')
                if any(rel.startswith(p) for p in ignored_dirs) and rel not in tracked:
                    code = '!!'
                file = dict(path=rel, absolute_path=str(path), git_status=code,
                            staged=code[0] not in (' ', '?', '!', '-'), unstaged=code[1] not in (' ', '?', '!', '-'),
                            tracked=rel in tracked, hidden=any(x.startswith('.') for x in Path(rel).parts) or bool(getattr(info, 'st_file_attributes', 0)&2),
                            protected=within(path, APP) or reparse(info),
                            protection_reason='Cloud reparse file: metadata only, no content access or deletion' if reparse(info) else 'Application' if within(path, APP) else None,
                            **metadata(path, info))
                files.append(file)
                if name == 'AGENTS.md' or rel == 'README.md':
                    if info.st_size <= 64*1024 and not file['placeholder']:
                        guidance.append(dict(path=rel, text=path.read_text('utf-8', errors='replace')))
                progress.update(processed=len(files), message=f'Inventory: {rel}')
            except OSError as exc:
                fail(exc)
    paths = {f['path'] for f in files}
    for f in files:
        f['_paths'] = paths
        classify(f)
        f.pop('_paths')
        if within(Path(f['absolute_path']), RUNTIME):
            f['category'] = 'application-runtime'
    coverage = index_references(root, files, cancel, progress) if audit else dict(limitations=['References not indexed in this rescan'])
    for d in deleted:
        if d['path'] in paths:
            d['note'] = 'Index deletion with an existing working copy; historical record is not a cleanup authorization'
    storage = git.git_storage(root, ctx, cancel)
    # A worktree .git pointer contributes local metadata bytes too.
    storage['internal_bytes'] += sum(b.get('size', 0) for b in boundaries if b['reason'].startswith('Git pointer'))
    directories, extensions = defaultdict(int), defaultdict(int)
    for f in files:
        extensions[Path(f['path']).suffix.lower() or '(none)'] += f['size']
        parent = Path(f['path']).parent
        while str(parent) != '.':
            directories[parent.as_posix()] += f['size']
            parent = parent.parent
    progress['message'] = 'Checking for concurrent Git changes'
    try:
        end_fingerprint = git.status(root, ctx, cancel)[3]
    except (OSError, ValueError, TimeoutError):
        end_fingerprint = 'changed-or-unavailable'
    return dict(schema_version=1, id=uuid.uuid4().hex, repository=str(root), root_identity=root_identity, references_indexed=audit,
                timestamp=start, completed=now(), git_context=ctx, git_fingerprint=fingerprint,
                stale=fingerprint != end_fingerprint, summary=totals(files, storage['internal_bytes']),
                files=files, existing_deletions=deleted, git_storage=storage, guidance=guidance,
                directories=sorted((dict(path=p, size=s) for p, s in directories.items()), key=lambda r: r['size'], reverse=True),
                extensions=sorted((dict(path=p, size=s) for p, s in extensions.items()), key=lambda r: r['size'], reverse=True),
                errors=errors, boundaries=boundaries, coverage=coverage,
                limitations=['Point-in-time traversal is not an atomic filesystem snapshot; concurrent edits are rechecked for preview, approval and deletion.',
                             'Logical totals cover inventoried regular files and internal Git metadata. Excluded nested repositories, links and inaccessible paths make coverage incomplete.',
                             'Allocated sizes, if available, cover working files only; never a guarantee of physically recoverable space.'])
