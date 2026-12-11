from pathlib import Path
from fractions import Fraction
import re
import json
import hashlib
from pypdf import PdfReader

task = Path(__file__).resolve().parent
root = task.parents[1]
source = root / 'book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex'
before = (task / 'original.tex').read_text(encoding='utf-8')
after = source.read_text(encoding='utf-8')
pattern = r'\\begin\{tabular\}.*?\\end\{tabular\}'
old_tables = [m for m in re.finditer(pattern, before, re.S) if 'Probability calculation' in m.group()]
new_tables = [m for m in re.finditer(pattern, after, re.S) if 'Probability calculation' in m.group()]
assert len(old_tables) == len(new_tables) == 2
checked_rows = checked_factors = 0
for old, new in zip(old_tables, new_tables):
    n = int(re.search(r'\\multicolumn\{(\d+)\}\{c\}\{Probability calculation\}', old.group())[1])
    assert f'\\multicolumn{{{2*n}}}{{c}}{{Probability calculation}}' in new.group()
    for heading in ['Decimal factors', 'Rational factors']:
        assert f'\\multicolumn{{{n}}}{{c}}{{{heading}}}' in new.group()
    old_rows = re.findall(r'\$\\GTenHLOutcome.*?\\\\\[4pt\]', old.group(), re.S)
    new_rows = re.findall(r'\$\\GTenHLOutcome.*?\\\\\[4pt\]', new.group(), re.S)
    assert len(old_rows) == len(new_rows)
    for old_row, new_row in zip(old_rows, new_rows):
        old_cells = re.split(r'\s*&\s*', old_row)
        new_cells = re.split(r'\s*&\s*', new_row)
        assert new_cells[:n+1] + new_cells[2*n+1:] == old_cells
        product = Fraction(1)
        for decimal, rational in zip(new_cells[1:n+1], new_cells[n+1:2*n+1]):
            if r'\cdot' in decimal:
                assert rational == decimal
                continue
            d = Fraction(re.search(r'Probability\{([0-9.]+)\}', decimal)[1])
            m = re.fullmatch(r'\$\\GTenHLProbability\{\\frac\{(\d+)\}\{(\d+)\}\}\$', rational)
            assert m
            f = Fraction(int(m[1]), int(m[2]))
            assert f == d and f.numerator == int(m[1]) and f.denominator == int(m[2])
            product *= f
            checked_factors += 1
        exact = re.search(r'Probability\{([^}]+)\}', new_cells[2*n+1])[1]
        assert product == Fraction(exact)
        checked_rows += 1
old_outside, new_outside = before, after
for m in reversed(old_tables):
    old_outside = old_outside[:m.start()] + '<UPDATED TABLE>' + old_outside[m.end():]
for m in reversed(new_tables):
    new_outside = new_outside[:m.start()] + '<UPDATED TABLE>' + new_outside[m.end():]
assert old_outside == new_outside
assert '% \\GTenHighlightsfalse % Uncomment to disable instructional highlights.' in after

pdf = task / 'build/G10_T2_L1_C1C2_exam_solution_1_1.pdf'
off_pdf = task / 'off-build/highlight-disabled.pdf'
pdf_reports = []
for path in [pdf, off_pdf]:
    reader = PdfReader(path)
    pages = [i+1 for i,p in enumerate(reader.pages) if 'Rational factors' in p.extract_text()]
    assert len(pages) == 2
    pdf_reports.append({'file': str(path), 'pages': len(reader.pages), 'changed_table_pages': pages})
report = {'tables_updated': 2, 'rows_verified': checked_rows,
          'reduced_factors_verified': checked_factors,
          'all_existing_row_cells_preserved': True, 'outside_tables_unchanged': True,
          'original_highlight_toggle_preserved': True, 'pdfs': pdf_reports,
          'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
          'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest()}
(task / 'final-audit.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
