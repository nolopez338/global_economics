"""Bounded text indexing and deliberately conservative cleanup recommendations."""
from collections import defaultdict
from bisect import bisect_left
import fnmatch
import os
from pathlib import PurePosixPath
import posixpath
import re
from urllib.parse import unquote, urlsplit
from .filesystem import safe_path, placeholder, identity

TEXT_EXT = {'.html', '.htm', '.css', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.tex',
            '.sty', '.cls', '.py', '.ps1', '.sh', '.bat', '.cmd', '.md', '.txt', '.json',
            '.yaml', '.yml', '.toml', '.ini', '.cfg', '.xml', '.csv', '.gitignore'}
TOKEN = re.compile(r'''(?:["'`{(])([^"'`{}()\r\n<>]{1,500})["'`})]|(?:https?://[^\s<>]+)''')
WORD = re.compile(r'[\w@.+%~/\\*?\[\]-]+(?:/[\w@.+%~/\\*?\[\]-]+)*', re.UNICODE)


def classify(item):
    p = PurePosixPath(item['path'])
    lower = item['path'].lower()
    suffix = p.suffix.lower()
    evidence = ['Heuristic recommendation; lack of references never proves a file is useless.']
    category, decision, confidence = 'authored-or-unknown', 'Keep', 'medium'
    questions = ['Confirm purpose and retention policy before overriding this recommendation.']
    if item.get('protected'):
        category, confidence = 'application', 'high'
        evidence.append('Application source and runtime cannot be deleted through this tool.')
    elif suffix in {'.pdf', '.doc', '.docx', '.pptx', '.odt', '.tex', '.sty', '.cls'}:
        category = 'teaching-or-source-document'
        evidence.append('Teaching documents and their sources are preserved, including unique PDF baselines.')
    elif suffix in {'.zip', '.7z', '.rar', '.tar', '.gz', '.bak', '.old'} or 'backup' in lower:
        category = 'archive-or-backup'
        evidence.append('Archive or backup may be unique; age and name do not establish redundancy.')
    elif suffix in {'.csv', '.tsv', '.xlsx', '.xls', '.parquet', '.sqlite', '.db'}:
        category = 'dataset-or-external-input'
        evidence.append('Datasets and externally supplied inputs are preserved.')
    elif any(x in lower for x in ('test', 'fixture', 'spec.', 'regression')):
        category = 'test-or-fixture'
        evidence.append('Tests, fixtures and experiments may retain regression value even without runtime references.')
    elif suffix in {'.pyc', '.pyo'}:
        category, decision = 'bytecode', 'Needs review'
        evidence.append('Bytecode may contain a recoverable missing source. Source equivalence has not been established.')
    elif suffix in {'.aux', '.toc', '.lof', '.lot', '.fls', '.fdb_latexmk', '.synctex'} or lower.endswith('.synctex.gz'):
        category, decision = 'latex-intermediate', 'Needs review'
        producer = p.with_suffix('.tex').as_posix()
        if producer in item.get('_paths', set()) and item['git_status'] == '!!':
            decision, confidence = 'Safe to remove', 'medium'
            item['producer'] = producer
            item['regeneration'] = f'latexmk -pdf "{producer}" (suggestion only; never executed)'
            evidence.append('Ignored LaTeX intermediate with a same-stem source present. Confirm no tool consumes it.')
        else:
            evidence.append('Intermediate-like extension; a verified same-stem producer or ignored status is missing.')
    elif suffix in {'.tmp', '.temp', '.log'}:
        category, decision = 'temporary-or-log', 'Needs review'
        evidence.append('Temporary-looking files can be authored data or evidence. Retention is unresolved.')
    elif any(x in lower for x in ('generated', '/build/', '/dist/')):
        category = 'possible-generated-runtime-input'
        evidence.append('Generated assets can be required at runtime; directory name does not justify deletion.')
    else:
        evidence.append('Authored source or unknown purpose; kept by default.')
    if item.get('placeholder'):
        evidence.append('Cloud placeholder: content reads and hashing are blocked to avoid hydration.')
    item.update(category=category, classification=decision, confidence=confidence,
                purpose=category.replace('-', ' '), evidence=evidence, questions=questions,
                references=[], duplicates=[], sha256=None, changed_after_scan=None)


def index_references(root, files, cancel, progress):
    paths = {f['path']: f for f in files}
    ordered = sorted(paths)
    def prefixed(prefix):
        start = bisect_left(ordered, prefix)
        for target in ordered[start:]:
            if not target.startswith(prefix):
                break
            yield target
    basenames = defaultdict(list)
    for path in paths:
        basenames[PurePosixPath(path).name].append(path)
    coverage = dict(scanned_text_files=0, scanned_text_bytes=0, skipped=[], reference_count=0,
                    limitations=['Static heuristic parsing: computed paths, macro expansion, external consumers and implicit tools may be missed.',
                                 'Text budget: 80 MiB total; 2 MiB per file. No binary extraction; no repository code is executed.',
                                 'Lexical matches and dynamic leads are not proven dependencies.'])
    seen = set()

    def add(target, source, line, kind, snippet):
        key = (target, source, line, kind)
        if key in seen or target == source:
            return
        seen.add(key)
        paths[target]['references'].append(dict(source=source, line=line, kind=kind, snippet=snippet[:300]))
        coverage['reference_count'] += 1

    for file in files:
        if cancel.is_set():
            raise InterruptedError('Audit cancelled')
        name = file['path']
        suffix = PurePosixPath(name).suffix.lower()
        if suffix not in TEXT_EXT and PurePosixPath(name).name not in ('Makefile', 'Dockerfile', '.gitignore'):
            continue
        if file['size'] > 2*1024*1024 or coverage['scanned_text_bytes']+file['size'] > 80*1024*1024 or file['placeholder']:
            coverage['skipped'].append(dict(path=name, reason='Text budget or cloud placeholder'))
            continue
        try:
            p = safe_path(root, name)
            if identity(p.lstat()) != file['identity']:
                raise ValueError('Changed since scan')
            text = p.read_bytes().decode('utf-8-sig', 'replace')
            if identity(p.lstat()) != file['identity']:
                raise ValueError('Changed during read')
        except (OSError, ValueError) as exc:
            coverage['skipped'].append(dict(path=name, reason=str(exc)))
            continue
        coverage['scanned_text_files'] += 1
        coverage['scanned_text_bytes'] += file['size']
        parent = posixpath.dirname(name)
        for line_no, line in enumerate(text.splitlines(), 1):
            if cancel.is_set():
                raise InterruptedError('Audit cancelled')
            words = set(WORD.findall(line))
            tokens = set(m.group(1).strip() for m in TOKEN.finditer(line) if m.group(1)) | words
            for token in tokens:
                if len(token) > 500:
                    continue
                value = unquote(token).replace('\\', '/')
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', value) or value.startswith(('//', '#', 'data:')):
                    continue
                value = value.split('#')[0].split('?')[0] if not any(c in value for c in '*[') else value
                candidates = [posixpath.normpath(posixpath.join(parent, value)), value.lstrip('/')]
                # TeX include/input/includegraphics/bibliography permits omitted extensions.
                if suffix in {'.tex', '.sty', '.cls'} and re.search(r'\\(?:input|include|includegraphics|bibliography|addbibresource)', line):
                    candidates += [c+ext for c in list(candidates) for ext in ('.tex', '.pdf', '.png', '.jpg', '.bib')]
                # Relative JS imports commonly omit module extensions.
                if suffix in {'.js', '.mjs', '.ts', '.tsx', '.jsx'} and re.search(r'\b(?:import|require|from)\b', line):
                    candidates += [c+ext for c in list(candidates) for ext in ('.js', '.ts', '/index.js')]
                if suffix == '.py' and re.match(r'\s*(?:from|import)\s', line):
                    module = value.replace('.', '/')
                    candidates += [posixpath.join(parent, module+'.py'), module+'.py', module+'/__init__.py']
                for target in set(candidates):
                    if target in paths:
                        kind = 'resolved dependency' if re.search(r'(?:src|href|url|fetch|import|require|\\input|\\include|\bfrom\b|open\s*\()', line) else 'lexical match'
                        add(target, name, line_no, kind, line.strip())
                    elif any(c in target for c in '*['):
                        fixed = re.split(r'[\[*?]', target, 1)[0]
                        # One lookup per pattern, rather than re-scanning text per file.
                        for match in prefixed(fixed):
                            if fnmatch.fnmatchcase(match, target):
                                add(match, name, line_no, 'directory/glob reference', line.strip())
                    elif value.endswith('/') and target not in ('', '.'):
                        prefix = target.rstrip('/')+'/'
                        for match in prefixed(prefix):
                            add(match, name, line_no, 'directory/glob reference', line.strip())
                basename = PurePosixPath(value).name
                for target in basenames.get(basename, []):
                    if target not in candidates:
                        add(target, name, line_no, 'dynamic-reference lead' if any(c in line for c in ('${', '{', '+')) else 'lexical match', line.strip())
        progress['processed'] = coverage['scanned_text_files']
        progress['message'] = f'Indexing references: {name}'
    for f in files:
        if f['references'] and f['classification'] == 'Safe to remove':
            f['classification'] = 'Needs review'
            f['evidence'].append('Inbound reference found; the producer alone does not make this disposable.')
    return coverage
