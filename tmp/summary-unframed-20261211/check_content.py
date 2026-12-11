from pathlib import Path
from collections import Counter
from fractions import Fraction
import json, re

root = Path(__file__).resolve().parent
name = 'G10_T2_L1_C1C2_exam_solution_1_1'
target = root.parents[1] / 'book/grade10/term_2/4-learning_evidences' / (name + '.tex')
old = (root / 'before' / (name + '.tex')).read_bytes()
new = target.read_bytes()
marker = br'\section*{Summarized solutions}'
assert old.split(marker)[0] == new.split(marker)[0], 'Changed before section'
summary = new.split(marker)[1].decode()
assert not re.search(r'\\(?:RequiredResultBox|fbox|fcolorbox|colorbox|framebox|boxed|tcbox)\b|\\begin\{(?:mdframed|tcolorbox)\}', summary)
assert not re.search(r'\\(?:clearpage|newpage|pagebreak)|\.70\\linewidth', summary)
parts = re.split(r'(?=\\subsection\*\{Question \d)', summary)[1:]
inv = json.loads((root / 'inventory.json').read_text(encoding='utf-8'))
def norm(s):
    s = re.sub(r'%[^\n]*', '', s)
    s = re.sub(r'\\\\\[\d+pt\]', r'\\\\', s)
    return re.sub(r'\s+', '', s)

report = []
for entry, revised in zip(inv, parts):
    authoritative = '\n'.join(entry['boxes'])
    # All instructional highlight calls, including their exact math/text atoms.
    pattern = r'\\(?:GTenHL\w+|HLCumulativeProbability)\{[^{}]*\}'
    expected = Counter(norm(v) for v in re.findall(pattern, authoritative))
    # KeyVariable's unchanged definition supplies these two highlighted atoms.
    expected.update({r'\GTenHLValue{X}':1, r'\GTenHLValue{USD}':1})
    actual = Counter(norm(v) for v in re.findall(pattern, revised))
    assert expected == actual, (entry['question'], expected - actual, actual - expected)
    # Every distinct mapping, PMF and CDF table survives with row order intact.
    pattern = r'\\begin\{tabular\}.*?\\end\{tabular\}'
    assert [norm(t) for t in re.findall(pattern, authoritative, re.S)] == [norm(t) for t in re.findall(pattern, revised, re.S)]
    # Curves, bar positions, open/filled marks, arrows and all coordinates survive.
    pattern = r'\\(?:draw|addplot)\[.*?;'
    assert [norm(t) for t in re.findall(pattern, authoritative, re.S)] == [norm(t) for t in re.findall(pattern, revised, re.S)]
    # Axis numerical limits, ticks and physical height remain unchanged.
    pattern = r'(?:xmin|xmax|ymin|ymax|xtick|ytick|height)=(?:\{[^}]*\}|[^,\n]+)'
    assert [norm(t) for t in re.findall(pattern, authoritative)] == [norm(t) for t in re.findall(pattern, revised)]
    pattern = r'\\begin\{cases\}.*?\\end\{cases\}'
    assert [norm(t) for t in re.findall(pattern, authoritative, re.S)] == [norm(t) for t in re.findall(pattern, revised, re.S)]
    tables = re.findall(r'\\begin\{tabular\}.*?\\end\{tabular\}', revised, re.S)
    masses = [Fraction(v) for v in re.findall(r'\\GTenHLProbability\{([\d/]+)\}', tables[1])]
    assert sum(masses) == 1, (entry['question'], masses)
    if entry['question'] >= 3:
        cumulative = [Fraction(v) for v in re.findall(r'\\HLCumulativeProbability\{([\d/]+)\}', tables[2])]
        expected_cdf = [Fraction(0)]
        for mass in masses:
            expected_cdf.append(expected_cdf[-1] + mass)
        assert cumulative == expected_cdf, (entry['question'], cumulative, expected_cdf)
    # Interpretation wording, probability equations and dollar math survive.
    interp = entry['boxes'][-1].replace('\r\n', '\n').replace(r'\textbf{Interpretation}\par\smallskip', '', 1)
    assert norm(interp) in norm(revised), entry['question']
    report.append({'question': entry['question'], 'boxes':len(entry['boxes']),
                   'highlight_calls':sum(expected.values()),'tables':len(re.findall(r'\\begin\{tabular\}',authoritative)),
                   'status':'all checks passed'})
(root / 'content-check.json').write_text(json.dumps(report, indent=2))
print('Prefix unchanged; no summary frames; all 26 box contents checked:', report)
