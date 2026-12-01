"""Task-specific preservation checks for the five requested response sheets."""
from pathlib import Path
from collections import Counter
import json
import re
import subprocess
import sys
import pdfplumber

task = Path(__file__).resolve().parent
root = task.parents[1]
source_dir = root / 'book/grade10/term_2/4-learning_evidences'
results = []
for suffix in ['', '_1', '_2', '_3', '_4']:
    name = 'G10_T2_L1_C1C2_exam_1' + suffix
    old = (task / 'approved-baseline' / (name + '.tex')).read_text(encoding='utf-8')
    new = (source_dir / (name + '.tex')).read_text(encoding='utf-8')
    marker = r'\begingroup % Response styling'
    assert old.split(marker)[0] == new.split(marker)[0], name + ': question source changed'
    for first, last in [('ResponseBox', 'ResponseStage'), ('MappingTable', 'PMFTable'),
                        ('PMFTable', 'CDFTable'), ('CDFTable', 'COneMappingTable'),
                        ('COneMappingTable', 'COne')]:
        start, end = r'\newcommand{' + chr(92) + first + '}', r'\newcommand{' + chr(92) + last + '}'
        assert old.split(start)[1].split(end)[0] == new.split(start)[1].split(end)[0], (name, first)
    start, end = r'\begin{tikzpicture}[x=', r'\end{tikzpicture}\par}'
    assert old.split(start)[1].split(end)[0] == new.split(start)[1].split(end)[0], name + ': graph changed'
    start, end = r'\begingroup\setlength{\tabcolsep}{1.5pt}', r'\end{tabularx}\endgroup\par'
    assert old.split(start)[1].split(end)[0] == new.split(start)[1].split(end)[0], name + ': payout table changed'
    for pattern in [r'\\COne\{\d\}\{\d+\}\{\d+\}',
                    r'\\DistributionBlock\{\d\}\{\d+\}\{\d+\}\{\d+\}\{\d+mm\}',
                    r'\\ResponseBox\{[^}]+\}']:
        assert re.findall(pattern, old) == re.findall(pattern, new), (name, pattern)
    for instruction in ['Define $X$ and support; derive likelihoods and normalize.',
                        'Define $X$ and support; total selections and payout rule.',
                        'Use sheet 1 derivations. Show grouping and cumulative working in the tables; include both CDF tails.',
                        'Label support on all graphs; use monetary spacing and open/filled CDF endpoints.',
                        'For each (c), show calculation and contextual interpretation. Thresholds are on the question pages.']:
        assert instruction in old and instruction in new, (name, instruction)
    build = task / 'build' / ('exam-1' + suffix)
    before_build = task / ('approved-baseline-build-' + name)
    if suffix == '_1':
        before_build = task / 'approved-1_1-retry'
    before_pdf = before_build / (name + '.pdf')
    after_pdf = build / (name + '.pdf')
    before = pdfplumber.open(before_pdf)
    after = pdfplumber.open(after_pdf)
    assert len(before.pages) == len(after.pages) == 4, name + ': pagination'
    assert [p.extract_text() for p in before.pages[:2]] == [p.extract_text() for p in after.pages[:2]], name
    for index, identifiers, title_count in [(2, ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6'], 10),
                                             (3, ['Q3', 'Q4', 'Q5', 'Q6'], 12)]:
        p, previous = after.pages[index], before.pages[index]
        boxes = [c for c in p.curves if c['fill'] and c['non_stroking_color'] == .98]
        titles = [c for c in p.curves if c['fill'] and c['non_stroking_color'] == .95]
        assert len(boxes) == len(identifiers), (name, index, 'question containers')
        assert len(titles) == title_count, (name, index, 'task titles')
        assert Counter(w['text'] for w in p.extract_words() if re.fullmatch('Q[1-6]', w['text'])) == Counter(identifiers), name
        for box in boxes:
            assert box['stroking_color'] == .9, name + ': container border color'
            contained_ids = [w for w in p.extract_words() if re.fullmatch('Q[1-6]', w['text'])
                             and box['x0'] < w['x0'] < box['x1'] and box['top'] - 2 < w['top'] < box['bottom']]
            assert len(contained_ids) == 1, (name, index, 'identifier per box')
        for color in [.75]:
            # Same table-rule segments and thicknesses, allowing PDF coordinate rounding.
            a = Counter((round(l['width'], 2), round(l['height'], 2), round(l['linewidth'], 3))
                        for l in previous.lines if l['stroking_color'] == color)
            b = Counter((round(l['width'], 2), round(l['height'], 2), round(l['linewidth'], 3))
                        for l in p.lines if l['stroking_color'] == color)
            assert a == b, (name, index, 'table rule dimensions')
        a = sorted((round(c['width'], 2), round(c['height'], 2)) for c in previous.curves if c['non_stroking_color'] == .99)
        b = sorted((round(c['width'], 2), round(c['height'], 2)) for c in p.curves if c['non_stroking_color'] == .99)
        assert a == b, (name, index, 'writing-area dimensions')
        for item in p.lines + [c for c in p.curves if c['non_stroking_color'] in [.99, .95]]:
            if item['stroking_color'] != .75 and item['non_stroking_color'] not in [.99, .95]:
                continue
            assert any(box['x0'] <= item['x0'] + .02 and box['x1'] >= item['x1'] - .02
                       and box['top'] <= item['top'] + .02 and box['bottom'] >= item['bottom'] - .02
                       for box in boxes), (name, index, 'object crosses container')
    logfile = (build / (name + '.log')).read_text(encoding='utf-8', errors='replace')
    baseline_log = (before_build / (name + '.log')).read_text(encoding='utf-8', errors='replace')
    diagnostics = re.findall(r'(?:Overfull|Underfull) \\[hv]box[^\n]*', logfile)
    original_diagnostics = re.findall(r'(?:Overfull|Underfull) \\[hv]box[^\n]*', baseline_log)
    assert len(diagnostics) == len(original_diagnostics) == 16, (name, diagnostics)
    assert all('0.79999pt too wide' in line for line in diagnostics), (name, diagnostics)
    assert not re.search(r'LaTeX Warning|Package .* Warning|^!', logfile, re.M), name
    comparison = task / 'comparison' / ('exam-1' + suffix)
    run = subprocess.run([sys.executable, str(root / '.agents/skills/update-latex-complete/scripts/compare_pdf_rendering.py'),
                          str(before_pdf), str(after_pdf), str(comparison), '--dpi', '150', '--pages', '4',
                          '--size-mm', '215.9', '279.4'], capture_output=True, text=True)
    assert run.returncode == 1, (name, run.stderr)  # The two response pages intentionally differ.
    report = json.loads((comparison / 'report.json').read_text())
    assert report['page_counts'] == [4, 4] and all(p['equal'] for p in report['pages'][:2]), name + ': question rendering changed'
    assert all(not p['equal'] for p in report['pages'][2:]), name + ': response design not rendered'
    results.append({'exam': name, 'pages': 4, 'question_pages_pixel_identical': True,
                    'question_boxes_per_sheet': [6, 4], 'task_titles_per_sheet': [10, 12],
                    'source_and_dimension_preservation': True, 'preexisting_0.8pt_table_warnings': 16})
    print(name + ': all preservation and structural checks passed', flush=True)
    before.close()
    after.close()
(task / 'preservation-results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
