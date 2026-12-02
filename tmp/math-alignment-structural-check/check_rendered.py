"""Rendered evidence, supplementary to visual and semantic source inspection."""
from pathlib import Path
from collections import Counter
import json
import re
import pdfplumber

root = Path(__file__).resolve().parent
report = {}
with pdfplumber.open(root / 'examples.pdf') as pdf:
    report['before_after_math_characters_preserved'] = []
    for index, page in enumerate(pdf.pages, 1):
        headings = {w['text']: w for w in page.extract_words() if w['text'] in ('Before', 'After')}
        before = [c for c in page.chars if headings['Before']['bottom'] < c['top'] < headings['After']['top']]
        after = [c for c in page.chars if c['top'] > headings['After']['bottom']]
        # Character multiplicity is an omission/duplication diagnostic, not a
        # proof of term order, equivalence, or semantic correspondence.
        # The piecewise brace becomes shorter in case 6: its PDF construction
        # contains fewer U+F8F4 extender glyphs, which are layout, not content.
        ignored = {'\uf8f4'} if index == 6 else set()
        inventory = lambda chars: Counter(c['text'] for c in chars if not c['text'].isspace() and c['text'] not in ignored)
        assert inventory(before) == inventory(after), (index, inventory(before) - inventory(after), inventory(after) - inventory(before))
        report['before_after_math_characters_preserved'].append(index)
        if index in (7, 8, 9):
            positions = {}
            for label, chars in [('before', before), ('after', after)]:
                rows = {}
                for c in chars:
                    if c['text'] == '=':
                        row = round(c['top'], 1)
                        rows[row] = min(rows.get(row, float('inf')), c['x0'])
                positions[label] = [round(v, 4) for k, v in sorted(rows.items())]
            report[f'case_{index}_first_equality_x_pt'] = positions
    listing = report['case_8_first_equality_x_pt']
    assert len(listing['before']) == len(listing['after']) == 4
    assert max(listing['before']) - min(listing['before']) > 10
    assert max(listing['after']) - min(listing['after']) < 0.02
    derivation = report['case_7_first_equality_x_pt']['after']
    assert max(derivation) - min(derivation) < 0.02
    unrelated = report['case_9_first_equality_x_pt']['after']
    assert max(unrelated) - min(unrelated) > 1

measure_log = (root / 'measure.log').read_text(encoding='utf-8')
measurements = {name: float(value) for name, value in re.findall(r'MEASURE ([\w-]+)=([\d.]+)pt', measure_log)}
assert measurements['wrapped'] < 160 < measurements['full']
assert measurements['listing-full-0'] < 150 < measurements['listing-full-1']
assert measurements['listing-wrapped-1'] < 150
report['widths_tex_pt'] = measurements
assert 'Overfull' not in (root / 'narrow.log').read_text(encoding='utf-8')
assert 'Overfull' in (root / 'controls.log').read_text(encoding='utf-8')
report['narrow_hosts_no_overfull'] = True
report['overwide_control_rejected'] = True

with pdfplumber.open(root / 'narrow.pdf') as pdf:
    page = pdf.pages[2]
    rows = {}
    for c in page.chars:
        if c['text'] == '=':
            row = round(c['top'], 1)
            rows[row] = min(rows.get(row, float('inf')), c['x0'])
    # Result equalities occur on wrapped continuation rows; the primary ones
    # are the four signs at the common leftmost anchor.
    primary = sorted(rows.values())[:4]
    assert max(primary) - min(primary) < 0.02
    report['narrow_listing_primary_equality_x_pt'] = [round(v, 4) for v in primary]

# Markdown/YAML integrity: resolve links against each document's own location.
skill = root.parent.parent / '.agents/skills/math-alignment-layout'
links = []
for path in skill.rglob('*.md'):
    content = path.read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', content):
        if '://' not in target:
            assert (path.parent / target).is_file(), (path, target)
            links.append(str((path.parent / target).resolve()))
report['local_reference_links_checked'] = len(links)
(root / 'verification.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
