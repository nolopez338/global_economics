"""Bounded text indexing and deliberately conservative cleanup recommendations."""
from collections import defaultdict
from bisect import bisect_left
import ast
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
DEPENDENCY = re.compile(r'''(?:\b(?:src|href|poster)\s*=\s*|\b(?:from|import)\s+|\b(?:fetch|require|import|open)\s*\(\s*)["']([^"'\r\n]{1,500})["']|(?:url|@import)\s*\(?\s*["']?([^\s"');]{1,500})|\\(?:input|include|includegraphics|bibliography|addbibresource)(?:\[[^\]\r\n]*\])?\s*\{([^}\r\n]{1,500})\}''')


def classify(item):
    p = PurePosixPath(item['path'])
    lower = item['path'].lower()
    suffix = p.suffix.lower()
    evidence = ['Heuristic recommendation; lack of references never proves a file is useless.']
    category, decision, confidence = 'authored-or-unknown', 'Keep', 'medium'
    questions = ['Confirm purpose and retention policy before overriding this recommendation.']
    if item.get('protected'):
        category, confidence = ('cloud-protected' if item.get('placeholder') else 'application'), 'high'
        evidence.append(item.get('protection_reason') or 'Application source and runtime cannot be deleted through this tool.')
    elif suffix in {'.pdf', '.doc', '.docx', '.pptx', '.odt', '.tex', '.sty', '.cls'}:
        category = 'teaching-or-source-document'
        evidence.append('Teaching documents and their sources are preserved, including unique PDF baselines.')
    elif (suffix in {'.zip', '.7z', '.rar', '.tar', '.gz', '.bak', '.old'} and not lower.endswith('.synctex.gz')) or 'backup' in lower:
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
        producer = (p.as_posix()[:-len('.synctex.gz')]+'.tex') if lower.endswith('.synctex.gz') else p.with_suffix('.tex').as_posix()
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
    directories = {str(parent) for p in paths for parent in PurePosixPath(p).parents if str(parent) != '.'}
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
                    truncated_references=0,
                    limitations=['Static heuristic parsing: computed paths, macro expansion, external consumers and implicit tools may be missed.',
                                 'Text budget: 80 MiB total; 2 MiB per file. No binary extraction; no repository code is executed.',
                                 'Lexical matches and dynamic leads are not proven dependencies.'])
    seen = set()
    glob_cache = {}

    def add(target, source, line, kind, snippet):
        key = (target, source, line, kind)
        if key in seen or target == source:
            return
        if len(paths[target]['references']) >= 2000 or coverage['reference_count'] >= 200000:
            coverage['truncated_references'] += 1
            return
        seen.add(key)
        paths[target]['references'].append(dict(source=source, line=line, kind=kind, snippet=snippet[:300]))
        coverage['reference_count'] += 1

    for file in files:
        if cancel.is_set():
            raise InterruptedError('Audit cancelled')
        name = file['path']
        if coverage['reference_count'] >= 200000:
            coverage['skipped'].append(dict(path=name, reason='Reference evidence budget reached'))
            coverage['truncated_references'] += 1
            continue
        if file.get('category') == 'application-runtime':
            coverage['skipped'].append(dict(path=name, reason='Application evidence is not a repository dependency consumer'))
            continue
        if PurePosixPath(name).name in ('.gitignore', '.dockerignore'):
            # Exclusion patterns are not consumers of the ignored files.
            continue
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
        lines = text.splitlines()
        if suffix == '.py':
            try:
                tree = ast.parse(text)
                for node in ast.walk(tree):
                    modules = []
                    if isinstance(node, ast.Import):
                        modules = [alias.name.replace('.', '/') for alias in node.names]
                    elif isinstance(node, ast.ImportFrom):
                        base = (node.module or '').replace('.', '/')
                        if node.level:
                            folder = parent
                            for _ in range(node.level-1):
                                folder = posixpath.dirname(folder)
                            base = posixpath.join(folder, base)
                        modules = [base] + [posixpath.join(base, alias.name.replace('.', '/')) for alias in node.names if alias.name != '*']
                    for module in modules:
                        stems = (module,) if isinstance(node, ast.ImportFrom) and node.level else (module, posixpath.normpath(posixpath.join(parent, module)))
                        for stem in stems:
                            for target in (stem+'.py', stem+'/__init__.py'):
                                if target in paths:
                                    add(target, name, node.lineno, 'resolved dependency', lines[node.lineno-1])
            except (SyntaxError, ValueError, RecursionError) as exc:
                coverage['skipped'].append(dict(path=name, reason='Python import syntax could not be parsed: '+str(exc)))
        for line_no, line in enumerate(lines, 1):
            if cancel.is_set():
                raise InterruptedError('Audit cancelled')
            if coverage['reference_count'] >= 200000:
                coverage['skipped'].append(dict(path=name, reason=f'Reference budget reached at line {line_no}'))
                break
            words = set(WORD.findall(line))
            quoted_tokens = {m.group(1).strip() for m in TOKEN.finditer(line) if m.group(1) and m.group(1).strip()}
            tokens = quoted_tokens | words
            # Inspect each source line once; minified lines can be megabytes long.
            tex_input = suffix in {'.tex', '.sty', '.cls'} and bool(re.search(r'\\(?:input|include|includegraphics|bibliography|addbibresource)', line))
            js_import = suffix in {'.js', '.mjs', '.ts', '.tsx', '.jsx'} and bool(re.search(r'\b(?:import|require|from)\b', line))
            py_import = suffix == '.py' and bool(re.match(r'\s*(?:from|import)\s', line))
            dependency_tokens = {unquote(value).replace('\\', '/').split('#')[0].split('?')[0]
                                 for match in DEPENDENCY.finditer(line) for value in match.groups() if value}
            dynamic_kind = 'dynamic-reference lead' if any(c in line for c in ('${', '{', '+')) else 'lexical match'
            glob_context = bool(re.search(r'\b(?:glob|rglob|fnmatch|include|exclude|paths|files|pattern)\b', line))
            snippet = line.strip()[:300]
            for token in tokens:
                if cancel.is_set():
                    raise InterruptedError('Audit cancelled')
                if coverage['reference_count'] >= 200000:
                    break
                if len(token) > 500:
                    continue
                value = unquote(token).replace('\\', '/')
                if not value or value in ('.', '..', '/'):
                    continue
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', value) or value.startswith(('//', '#', 'data:')):
                    continue
                value = value.split('#')[0].split('?')[0] if not any(c in value for c in '*[') else value
                candidates = [posixpath.normpath(posixpath.join(parent, value)), value.lstrip('/')]
                # TeX include/input/includegraphics/bibliography permits omitted extensions.
                if tex_input:
                    candidates += [c+ext for c in list(candidates) for ext in ('.tex', '.pdf', '.png', '.jpg', '.bib')]
                # Relative JS imports commonly omit module extensions.
                if js_import:
                    candidates += [c+ext for c in list(candidates) for ext in ('.js', '.ts', '/index.js')]
                if py_import:
                    module = value.replace('.', '/')
                    candidates += [posixpath.join(parent, module+'.py'), module+'.py', module+'/__init__.py']
                for target in set(candidates):
                    if target in paths:
                        add(target, name, line_no, 'resolved dependency' if value in dependency_tokens else 'lexical match', snippet)
                    elif any(c in target for c in '*['):
                        if target in ('*', '**') or value in ('*', '**'):
                            continue
                        # Banner comments and regex literals are not file globs.
                        meaningful_pattern = bool(re.search(r'[\w.-]+/[^/]*[*\[]|\*+\.[a-zA-Z0-9]{1,10}(?:$|/)', value))
                        if not meaningful_pattern and not (glob_context and token in quoted_tokens):
                            continue
                        fixed = re.split(r'[\[*?]', target, 1)[0]
                        # One lookup per pattern, rather than re-scanning text per file.
                        if target not in glob_cache:
                            glob_cache[target] = [match for match in prefixed(fixed) if fnmatch.fnmatchcase(match, target)]
                        for match in glob_cache[target]:
                            add(match, name, line_no, 'directory/glob reference', snippet)
                    elif ((value.endswith('/') and value not in ('./', '../')) or (token in quoted_tokens and target in directories)) and target not in ('', '.'):
                        prefix = target.rstrip('/')+'/'
                        for match in prefixed(prefix):
                            add(match, name, line_no, 'directory/glob reference', snippet)
                basename = PurePosixPath(value).name
                for target in basenames.get(basename, []):
                    if target not in candidates:
                        add(target, name, line_no, dynamic_kind, snippet)
        progress['processed'] = coverage['scanned_text_files']
        progress['message'] = f'Indexing references: {name}'
    for f in files:
        if f['references'] and f['classification'] == 'Safe to remove':
            f['classification'] = 'Needs review'
            f['evidence'].append('Inbound reference found; the producer alone does not make this disposable.')
    if coverage['truncated_references']:
        coverage['limitations'].append(f"Reference evidence truncated: {coverage['truncated_references']} further matches, maximum 2,000 per target / 200,000 total. Classifications remain recommendations.")
    return coverage
