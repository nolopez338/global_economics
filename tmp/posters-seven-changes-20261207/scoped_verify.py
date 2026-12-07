from pathlib import Path
import json
import pypdfium2 as pdfium
from pypdf import PdfReader

d = Path(__file__).resolve().parent
root = d.parents[1]
s = (root/'book/fundamentals/mathematics_notation_posters.tex').read_text(encoding='utf-8')
original = (d/'original.tex').read_text(encoding='utf-8')
assert '\\PosterHighlightstrue' in s
assert s.split('% PAGE B-1:')[1].split('% PAGE B-2:')[0] == original.split('% PAGE B-1:')[1].split('% PAGE B-2:')[0]
rows = s.split('{Function mapping}', 1)[1].split('\\end{tabularx}', 1)[0]
assert [rows.index('{'+name+'}') for name in ['Domain', 'Codomain', 'Range', 'Mapping rule', 'Function value']] == sorted(rows.index('{'+name+'}') for name in ['Domain', 'Codomain', 'Range', 'Mapping rule', 'Function value'])
for application in ['f(3)', 'f(-2)', 'g(9)', 'g(16)', r'\beta(3)', r'\beta(-1)']:
    assert r'\notationhighlight{' + application + '}' in rows
assert s.count(r'\notationroot{') == 2
assert s.count(r'\notationroot[') == 5
assert '1. Approaching an input' not in s
assert r'\notationhighlight{r}e^{i\notationhighlight{\theta}}' in s
assert r'\sqrt{2}}e^{i\notationhighlight{\pi/4}}' in s
for section in ['Change and derivatives', 'Integrals and evaluation', 'Calculus in pictures', 'Relevant examples']:
    assert section in s.split('% PAGE B-2:')[1]

report = {'source_scope_and_order': 'pass', 'pdfs': {}}
for name, path in [('on', d/'on/mathematics_notation_posters.pdf'), ('off', d/'off/posters-off.pdf'), ('original', d/'original.pdf')]:
    r = PdfReader(path)
    sizes = [(float(p.mediabox.width), float(p.mediabox.height)) for p in r.pages]
    assert len(r.pages) == 4 and all(x == (612.,936.) for x in sizes)
    assert [next(label for label in ['A-1', 'A-2', 'B-1', 'B-2'] if label in p.extract_text()) for p in r.pages] == ['A-1', 'A-2', 'B-1', 'B-2']
    report['pdfs'][name] = {'pages':len(r.pages), 'sizes_pt':sizes}
    if name == 'on':
        assert all(heading in r.pages[3].extract_text() for heading in ['Limits and approaching values', 'Change and derivatives', 'Integrals and evaluation', 'Calculus in pictures', 'Relevant examples'])

docs = [pdfium.PdfDocument(d/'on/mathematics_notation_posters.pdf'), pdfium.PdfDocument(d/'off/posters-off.pdf')]
text_checks = []
for page_index in range(4):
    pages = [doc[page_index] for doc in docs]
    texts = [p.get_textpage() for p in pages]
    strings = [t.get_text_range() for t in texts]
    assert ''.join(strings[0].split()) == ''.join(strings[1].split()), f'Notation lost with highlights disabled on page {page_index+1}'
    indices = [[i for i in range(t.count_chars()) if not t.get_text_range(i,1).isspace()] for t in texts]
    changed = []
    for i,j in zip(*indices):
        b = [texts[0].get_charbox(i), texts[1].get_charbox(j)]
        if max(abs(a-c) for a,c in zip(b[0],b[1])) > 0.001:
            changed.append(i)
    # Exact geometry across A-1 proves that the native radicals/radicands,
    # their indices/overbars, and both juxtaposed examples retain positions.
    if page_index == 0:
        assert not changed, 'A-1 glyph positions changed with highlights'
    text_checks.append({'page':page_index+1, 'nonwhitespace_text_identical':True, 'changed_char_boxes':len(changed)})
report['highlight_text_and_geometry'] = text_checks
report['metric_assertions'] = (d/'metrics/metrics.log').read_text(encoding='utf-8', errors='replace').count('MATH-METRICS PASS')
assert report['metric_assertions'] == 992
assert 'known-width-failure: width differs' in (d/'metrics/fail.log').read_text(encoding='utf-8', errors='replace')
(d/'verification.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report))
