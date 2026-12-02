"""Isolated fixtures; extend the existing build_examples.py extraction pattern.

Only fenced LaTeX is extracted. No course files or mathematical source are rewritten.
"""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
skill = root.parent.parent / '.agents/skills/math-alignment-layout'
text = (skill / 'references/examples.md').read_text(encoding='utf-8')
sections = re.split(r'^## (\d+)\. ', text, flags=re.M)
cases = {}
for i in range(1, len(sections), 2):
    number, section = int(sections[i]), sections[i + 1]
    blocks = re.findall(r'```latex\n(.*?)\n```', section, re.S)
    assert len(blocks) in (1, 2), (number, len(blocks))
    cases[number] = (section.splitlines()[0], blocks[0], blocks[-1])

header = r'''\documentclass[11pt]{article}
\usepackage[paperwidth=210mm,paperheight=190mm,margin=20mm]{geometry}
\usepackage{amsmath,array,xcolor,hyperref}
\pagestyle{empty}
\begin{document}
'''
pages = []
for number, (title, before, after) in cases.items():
    content = f'\\section*{{Case {number}}}\n' + title + '\n'
    for label, code in [('Before', before), ('After', after)]:
        content += f'\n\\subsection*{{{label}}}\n'
        if number == 5:
            content += '\\noindent\\begin{minipage}{160pt}\n' + code + '\n\\end{minipage}\n'
        else:
            content += code + '\n'
    pages.append(content)
(root / 'examples.tex').write_text(header + '\n\\newpage\n'.join(pages) + '\n\\end{document}\n', encoding='utf-8')

# Natural-width measurements include ALL column maxima, not the placement box.
wrapped = cases[5][2].strip()[2:-2].strip()
full = r'''\begin{array}{@{}>{\displaystyle}l@{}>{\displaystyle}l@{}
>{\displaystyle}r@{}>{\displaystyle}l@{}>{\displaystyle}r@{}>{\displaystyle}l@{}>{\displaystyle}r@{}}
F(u,v)&{}={}&\alpha u^2&{}+{}&\beta v^2&{}+{}&\gamma uv\\
F(12,15)&{}={}&4\cdot12^2&{}+{}&3\cdot15^2&{}+{}&2\cdot12\cdot15\\
&{}={}&\multicolumn{5}{@{}l@{}}{\displaystyle576+675+360}\\
&{}={}&\multicolumn{5}{@{}l@{}}{\displaystyle1611}
\end{array}'''
measurement = header + r'''
\newsavebox{\AlignmentCheckBox}
\newcommand{\MeasureBlock}[2]{\sbox{\AlignmentCheckBox}{$\displaystyle#2$}%
\typeout{MEASURE #1=\the\wd\AlignmentCheckBox}}
\MeasureBlock{full}{''' + full + '}\n\\MeasureBlock{wrapped}{' + wrapped + r'''}
\noindent\begin{minipage}{160pt}
\typeout{MEASURE narrow-host=\the\linewidth}
\end{minipage}
'''

# Narrow hosts: preserve semantic reading order, full substitution rows, and
# structural relation anchor; the case-5 array also preserves collapsed groups.
narrow_pages = []
for width in (160, 175):
    narrow_pages.append(f'\\section*{{Wrapped minipage: {width}pt}}\n'
        + f'\\noindent\\begin{{minipage}}{{{width}pt}}\n'
        + cases[5][2] + '\n\\end{minipage}\n')

# Same family as case 8, now in a host requiring the longer pair to wrap.
# q_1's two corresponding rows wrap at the same factor-stage boundary.
listing = cases[8][2]
listing = listing.replace(
    r'2 &{}\cdot{}& p &{}\cdot{}& (1-p) &\\',
    r'2 &{}\cdot{}& p & & &\\' + '\n' + r'&& && {}\cdot(1-p) & & &\\')
listing = listing.replace(
    r'2 &{}\cdot{}& 0.2 &{}\cdot{}& (1-0.2) &{}=0.32',
    r'2 &{}\cdot{}& 0.2 & & &\\' + '\n' + r'&& && {}\cdot(1-0.2) & & &{}=0.32')
narrow_pages.append('\\section*{Related displays: narrow host}\n'
    + '\\noindent\\begin{minipage}{150pt}\n' + listing + '\n\\end{minipage}\n')

# Measure both listing layouts after the structural width has been imposed.
for variant, snippet in [('full', cases[8][2]), ('wrapped', listing)]:
    setup = snippet.split(r'\[')[0]
    blocks = re.findall(r'\\begin\{alignedat\}.*?\\end\{alignedat\}', snippet, re.S)
    measurement += setup + '\n'
    for index, block in enumerate(blocks):
        measurement += f'\\MeasureBlock{{listing-{variant}-{index}}}{{{block}}}\n'
    measurement += '\\endgroup\n'
measurement += '\\end{document}\n'
(root / 'measure.tex').write_text(measurement, encoding='utf-8')

# Highlights and an enclosure change the actual width budget, not font size.
highlighted = cases[5][2].replace(r'\alpha u^2', r'\colorbox{yellow!25}{$\displaystyle\alpha u^2$}')
narrow_pages.append('\\section*{Highlighted and enclosed}\n'
    + '\\begingroup\\setlength{\\fboxsep}{6pt}\n'
    + '\\noindent\\fbox{\\begin{minipage}{180pt}\n' + highlighted
    + '\n\\end{minipage}}\\endgroup\n')
(root / 'narrow.tex').write_text(header + '\n\\newpage\n'.join(narrow_pages) + '\n\\end{document}\n', encoding='utf-8')

# Keep intentional failures separate from passing fixtures.
controls = header + '\\section*{Negative width control}\n'
controls += '\\noindent\\begin{minipage}{160pt}\n\\[\n' + full + '\n\\]\n\\end{minipage}\n'
controls += '\\newpage\\section*{Negative semantic control}\n'
controls += r'''\[
\begin{alignedat}{2}
2&x+6&{}={}&10\\
 &x  &{}={}&2
\end{alignedat}
\]
'''
controls += '\\end{document}\n'
(root / 'controls.tex').write_text(controls, encoding='utf-8')
print(f'Extracted {len(cases)} cases; created measurement, narrow-host and negative-control fixtures.')
