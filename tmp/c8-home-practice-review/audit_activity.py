"""Task-specific acceptance checks for this C8 activity (not a reusable validator)."""
from pathlib import Path
import json
import math
import re
from collections import Counter
from pypdf import PdfReader

root = Path(__file__).resolve().parents[2]
work = Path(__file__).parent
source = root / 'book/grade11/term_2/1-practice_activities/G11_T2_L3_C8_practice.tex'
s = source.read_text(encoding='utf-8')
old = (work / 'original.tex').read_text(encoding='utf-8')
sections = re.findall(r'\\section\{([^}]+)\}', s)
assert sections == ['Introduction', 'Notation Reference and Practice Procedure', 'General Worked Problems', 'Advanced Problems']
criterion = 'Constructs confidence intervals for a population mean or population proportion with unknown variance using the Student\'s t-distribution, interpreting the result in finance and economics contexts.'
assert criterion in s and criterion in old
assert r'\begin{description}' in s and r'\item[\textbf{C8}]' in s
assert r'\phantomsection\label{toc}' + '\n\t' + r'\tableofcontents' in s
assert r'\clearpage' + '\n' + r'\section{Introduction}\label{sec:introduction}' in s
assert r'\setcounter{tocdepth}{1}' in s and r'\setcounter{secnumdepth}{2}' in s
labels = re.findall(r'\\label\{([^}]+)\}', s)
assert len(labels) == len(set(labels)), 'Duplicate source labels'
assert set(re.findall(r'\\label\{([^}]+)\}', old)) <= set(labels), 'Lost old labels'
assert s.count(r'% \GTenHighlightsfalse') == 1
assert s.count(r'\PracticeHighlightLegend{G11-T2-C8-coordinated}') == 1
assert s.index(r'\subsection*{Highlight legend}') < s.index(r'\label{ex:intro-one}') < s.index(r'\label{ex:intro-two}') < s.index(r'\label{tab:notation-reference}') < s.index(r'\label{subsec:c8-procedure}')
solution_labels = ['sol:c8-1-a', 'sol:c8-1-b', 'sol:c8-1-c', 'sol:c8-2-a', 'sol:c8-2-b', 'sol:c8-advanced']
for label in solution_labels:
    fragment = s.split('\\label{' + label + '}', 1)[1].split(r'\secInicio', 1)[0]
    assert r'\CEightSummary' in fragment or r'\begin{PracticeMap}' in fragment, label
    assert ('{' + label + '}') in s.split('\\label{' + label + '}', 1)[0], label
assert s.count(r'\begin{PracticeMap}') - 1 + s.count('\n\t\\CEightSummary') + s.count('\n\\CEightSummary') == 9
assert s.count('Meaning in the introductory examples') == 2 # repeated longtable headers
assert s.count(r'\CEightExample{ex:intro-one}') >= 12 and s.count(r'\CEightExample{ex:intro-two}') >= 12

calculations = []
for name, x, sd, n, t, expected in [
    ('intro-one',24,4,16,2.131,(21.87,26.13)),
    ('intro-two',18,3,9,1.860,(16.14,19.86)),
    ('loading-95',84.6,6.8,12,2.201,(80.28,88.92)),
    ('loading-90',84.6,6.8,12,1.796,(81.07,88.13)),
    ('customs-90',42.3,5.1,18,1.740,(40.21,44.39)),
    ('advanced-A',42.3,5.1,18,2.110,(39.76,44.84)),
    ('advanced-B',42.3,5.1,36,2.030,(40.57,44.03)),
]:
    se = sd/math.sqrt(n)
    margin = t*se
    limits = (round(x-margin,2), round(x+margin,2))
    assert limits == expected, name
    calculations.append(dict(case=name,se=se,margin=margin,limits=limits))
assert round(2.030/2.110/math.sqrt(2),4) == .6803

pdf = PdfReader(work / 'G11_T2_L3_C8_practice.pdf')
titles = [entry['/Title'] for entry in pdf.outline if isinstance(entry, dict)]
assert titles == sections, titles
assert 'Evaluated criteria' in pdf.pages[0].extract_text()
assert 'Evaluated criteria' not in str(pdf.outline)
assert all(title in pdf.pages[0].extract_text() for title in sections)
assert '1 Introduction' in pdf.pages[1].extract_text()

disabled = PdfReader(work / 'disabled/G11_T2_L3_C8_practice_disabled.pdf')
def tokens(reader):
    text = ''.join(p.extract_text() for p in reader.pages)
    # Text positions/line wraps and ligature segmentation can differ with markers off.
    return re.sub(r'\s+', '', text).replace('\u00ad', '')
disabled_source = (work / 'disabled/G11_T2_L3_C8_practice_disabled.tex').read_text(encoding='utf-8')
assert disabled_source == s.replace('% \\GTenHighlightsfalse % Uncomment to disable instructional highlights.', '\\GTenHighlightsfalse % Disabled only in this isolated validation copy.')
# PDF math-font encodings differ between boxed markers and plain glyphs (e.g.
# the square-root glyph can extract as p, r or a Unicode radical). Check all
# numerical content independently, alongside source identity and visual review.
assert Counter(re.findall(r'\d', tokens(pdf))) == Counter(re.findall(r'\d', tokens(disabled))), 'Toggle lost numerical glyphs'
report = dict(source=str(source),sections=sections,exact_C8_preserved=True,old_labels_preserved=True,
              diagrams=9,solutions=solution_labels,calculations=calculations,pages=len(pdf.pages),
              outline=titles,disabled_pages=len(disabled.pages),toggle_source_identity=True,numeric_glyphs_retained=True)
(work / 'acceptance.json').write_text(json.dumps(report, indent=2),encoding='utf-8')
print(json.dumps(report, indent=2))
