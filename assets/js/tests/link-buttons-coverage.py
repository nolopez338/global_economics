"""Offline first-party link inventory, semantic coverage and asset resolution.

Run from the repository root: python assets/js/tests/link-buttons-coverage.py
Uses only Python's standard library and the shared Node classifier.
"""
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
SKIP = {'.git', '.build', 'tmp', 'vendor', 'node_modules', '.agents', '.codex'}
LEGACY = set('page-link pdf-link video-link back-link teacher-back-link open-interactive-link button-link back-to-main-button return-link header-button class-link manager-link primary source-link materials-button'.split())
CARDS = {'class-card', 'tool-card', 'instruction-card', 'block', 'brand'}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors, self.assets = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a':
            self.anchors.append(attrs)
        if tag in ('script', 'link'):
            self.assets.append(attrs.get('src') or attrs.get('href') or '')


pages, records, failures = [], [], []
counts = defaultdict(Counter)
for file in ROOT.rglob('*.html'):
    if SKIP.intersection(file.relative_to(ROOT).parts):
        continue
    page = Page()
    page.feed(file.read_text(encoding='utf-8-sig'))
    relative = file.relative_to(ROOT).as_posix()
    pages.append(relative)
    for suffix in ('/css/button-structure.css', '/js/button-structure.js'):
        refs = [a for a in page.assets if a.endswith(suffix)]
        if len(refs) != 1:
            failures.append(f'{relative}: expected one {suffix}, found {len(refs)}')
        for ref in refs:
            if not (file.parent / unquote(urlsplit(ref).path)).resolve().is_file():
                failures.append(f'{relative}: missing {ref}')
    for attrs in page.anchors:
        classes = set(attrs.get('class', '').split())
        href = attrs.get('href', '')
        candidate = bool(LEGACY.intersection(classes)) and not CARDS.intersection(classes)
        if candidate or 'link-button' in classes or 'data-link-button' in attrs:
            records.append({'page': relative, 'attrs': attrs, 'candidate': candidate})
    if any('link-button' in a.get('class', '').split() or 'data-link-button' in a for a in page.anchors) or any('/js/link-buttons.js' in a for a in page.assets):
        for suffix in ('/css/link-buttons.css', '/js/link-buttons.js'):
            refs = [a for a in page.assets if a.endswith(suffix)]
            if len(refs) != 1:
                failures.append(f'{relative}: expected one {suffix}, found {len(refs)}')
            for ref in refs:
                if not (file.parent / unquote(urlsplit(ref).path)).resolve().is_file():
                    failures.append(f'{relative}: missing {ref}')

script = r"""
const fs=require('node:fs');const {classify}=require('./assets/js/link-buttons.js');
const records=JSON.parse(fs.readFileSync(0,'utf8'));
console.log(JSON.stringify(records.map(r=>classify(r.attrs.href,{
 baseURL:'https://nolopez338.github.io/global_economics/'+r.page,
 category:r.attrs['data-link-category'],download:r.attrs.download
}))));
"""
result = subprocess.run(['node', '-e', script], cwd=ROOT, input=json.dumps(records), text=True, capture_output=True, check=True)
classifications = json.loads(result.stdout)
excluded = []
for record, category in zip(records, classifications):
    attrs, page = record['attrs'], record['page']
    classes = attrs.get('class', '').split()
    modifiers = [c for c in classes if c.startswith('link-button--')]
    pending = 'data-gn-link' in attrs and not attrs.get('href')
    if pending:
        if 'link-button' not in classes:
            failures.append(f'{page}: pending term resource lacks opt-in')
        if attrs.get('data-link-category') and modifiers != ['link-button--' + attrs['data-link-category']]:
            failures.append(f'{page}: pending resource category mismatch')
    elif category:
        runtime_opt_in = 'data-link-button' in attrs and not modifiers and 'link-button' not in classes
        if not runtime_opt_in and ('link-button' not in classes or modifiers != ['link-button--' + category]):
            failures.append(f'{page}: {attrs.get("href")}: expected one {category} modifier, got {modifiers}')
    elif 'link-button' in classes:
        failures.append(f'{page}: excluded destination has component: {attrs.get("href")}')
    elif attrs.get('href') and not attrs['href'].startswith('#'):
        excluded.append({'page': page, 'href': attrs['href']})
    if 'link-button' in classes:
        counts[page.split('/')[0] if '/' in page else 'root'][category or attrs.get('data-link-category') or 'pending'] += 1
        if attrs.get('target') == '_blank' and 'noopener' not in attrs.get('rel', '').split():
            failures.append(f'{page}: missing noopener')

css = ROOT / 'assets/css/link-buttons.css'
icons = re.findall(r'url\([\x22\x27]?([^\x22\x27)]+)', css.read_text(encoding='utf-8'))
for icon in icons:
    if not (css.parent / icon).resolve().is_file():
        failures.append(f'Missing icon: {icon}')
if len(set(icons)) != 6:
    failures.append('Expected six distinct local category icons')
report = {'html_pages': len(pages), 'button_counts': dict(counts), 'excluded_resources': excluded, 'failures': failures}
out = ROOT / '.build/link-buttons'
out.mkdir(parents=True, exist_ok=True)
(out / 'source-report.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
if failures:
    raise SystemExit(1)
