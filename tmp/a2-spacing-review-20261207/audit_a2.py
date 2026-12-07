"""Task-specific A-2 content, geometry, and spacing audit."""
import json
import re
import sys
from pathlib import Path
import pdfplumber
from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')
review = Path(__file__).resolve().parent
baseline = (review / 'baseline.tex').read_text(encoding='utf-8')
candidate = (review / 'isolated-final.tex').read_text(encoding='utf-8')
assert baseline[:baseline.index('% PAGE A-2:')] == candidate[:candidate.index('% PAGE A-2:')]
assert baseline[baseline.index('% PAGE B-1:'):] == candidate[candidate.index('% PAGE B-1:'):]
assert re.findall(r'(?<!\\)\$.*?(?<!\\)\$', baseline, re.S) == re.findall(r'(?<!\\)\$.*?(?<!\\)\$', candidate, re.S)
assert re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', baseline, re.S) == re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', candidate, re.S)
print('Source audit: unchanged neighboring page sources; identical math and TikZ arguments.')
report = {}
for name in sys.argv[1:] or ['baseline.pdf']:
    path = Path(name)
    if not path.is_absolute():
        path = review / path
    reader = PdfReader(path)
    assert len(reader.pages) == 4
    for p, identifier in zip(reader.pages, ['A-1', 'A-2', 'B-1', 'B-2']):
        assert tuple(map(float, (p.mediabox.width, p.mediabox.height))) == (612, 936)
        assert identifier in p.extract_text()
    with pdfplumber.open(path) as doc:
        p = doc.pages[1]
        rules = sorted(set(round(e['top'], 3) for e in p.edges if e['x1'] - e['x0'] > 580))
        report[path.name] = {'page_sizes_pt': [[float(p.mediabox.width), float(p.mediabox.height)] for p in reader.pages],
                             'top_ink_pt': min(c['top'] for c in p.chars),
                             'bottom_ink_pt': max(max(c['bottom'] for c in p.chars), rules[-1]),
                             'full_width_rules_y_pt': rules,
                             'consecutive_rule_distances_pt': [round(b-a, 3) for a,b in zip(rules, rules[1:])]}
        if path.name != 'baseline.pdf':
            with pdfplumber.open(review / 'baseline.pdf') as old:
                # Same glyph stream, font, point size, color and x origin: only y may move.
                old_chars = old.pages[1].chars
                new_chars = p.chars
                assert len(old_chars) == len(new_chars), (len(old_chars), len(new_chars))
                for i, (a,b) in enumerate(zip(old_chars, new_chars)):
                    for key in ['text', 'fontname', 'non_stroking_color']:
                        assert a[key] == b[key], (i, key, a[key], b[key])
                    for key in ['x0', 'x1', 'size']:
                        assert abs(a[key]-b[key]) < .002, (i, key, a[key], b[key])
                print('PDF A-2 audit: every glyph, font, size, color and horizontal origin preserved.')
(review / 'measurement.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
