from pathlib import Path
import re
from pypdf import PdfReader

root = Path(__file__).resolve().parent
baseline = (root / 'baseline/lesson.tex').read_text(encoding='utf-8')
final = (root / 'final/lesson.tex').read_text(encoding='utf-8')
assert baseline[baseline.index(r'\section{Problem 1}'): ] == final[final.index(r'\section{Problem 1}'): ]
old_rows = []
for frame in re.findall(r'\\begin\{frame\}\[t\]\{Highlight legend \([1-4]/4\)\}.*?\\end\{frame\}', baseline, re.S):
    rows = frame.split(r'\\\midrule')[1].split(r'\bottomrule')[0]
    old_rows += [tuple(cell.strip() for cell in row.strip().split(' & ')) for row in rows.split(r'\\[3pt]') if row.strip()]
new_rows = []
for line in final.splitlines():
    if not line.startswith(r'  \GELegendRow{'):
        continue
    depth = 0
    cells = []
    for i, character in enumerate(line[len(r'  \GELegendRow'):]):
        if character == '{':
            if depth == 0:
                start = i + 1
            depth += 1
        elif character == '}':
            depth -= 1
            if depth == 0:
                cells.append(line[len(r'  \GELegendRow'):][start:i])
    new_rows.append(tuple(cells))
assert old_rows == new_rows and len(new_rows) == 13
assert final.count('label=highlight-legend-recap') == 1
recap = final.split(r'\begin{frame}[t,label=highlight-legend-recap]')[1].split(r'\end{frame}')[0]
assert not any(token in recap for token in [r'\visible', r'\pause', r'\only', 'shrink', r'\resizebox', r'\tiny', r'\scriptsize'])
assert final.split('% Final assembly:')[0].rstrip().endswith(r'\end{frame}')
assert final.split('label=highlight-legend-recap')[1].split(r'\end{frame}', 1)[1].lstrip().startswith(r'\section{Problem 1}')
pdf = PdfReader(root / 'final/build/lesson.pdf')
off = PdfReader(root / 'disabled/build/lesson.pdf')
assert len(pdf.pages) == len(off.pages) == 54
nav = (root / 'final/build/lesson.nav').read_text()
frames = re.findall(r'\\beamer@framepages \{(\d+)\}\{(\d+)\}', nav)
assert len(frames) == 27 and frames[:6] == [(str(i), str(i)) for i in range(1, 7)]
assert r'\gdef \inserttotalframenumber {27}' in nav
assert pdf.get_destination_page_number(pdf.named_destinations['highlight-legend-recap']) == 5
for title, expected in [('Legend', 0), ('Problem 1', 6), ('Task 1', 9), ('Task 2', 30), ('Synthesis', 51)]:
    outline = next(item for item in pdf.outline if not isinstance(item, list) and item.title == title)
    assert pdf.get_destination_page_number(outline) == expected
for doc in [pdf, off]:
    text = re.sub(r'\s+', '', doc.pages[5].extract_text())
    assert 'Briefmeaning' not in text
    for notation, concept, meaning in old_rows:
        plain_concept = re.sub(r'\\\w+\{([^{}]*)\}', r'\1', concept)
        assert re.sub(r'\s+', '', plain_concept) in text, plain_concept
    assert '6/27' in text
for i in range(54):
    assert pdf.pages[i].mediabox == off.pages[i].mediabox
print('PASS: 13 exact ordered notation/concept/meaning triples and wrappers retained.')
print('PASS: four opening teaching frames, one fully visible recap on frame/page 6, 27 frames/54 pages.')
print('PASS: lesson source unchanged; recap anchor and all five section bookmarks target correct pages.')
print('PASS: recap has every concept and no meaning column in enabled/disabled PDFs; no reveals/scaling/tiny type.')
