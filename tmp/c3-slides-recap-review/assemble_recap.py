from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
target = root / 'book/grade11/term_2/3-slides/G11_T2_L1_C3_slides.tex'
source = target.read_text(encoding='utf-8')
frames = list(re.finditer(r'\\begin\{frame\}\[t\]\{Highlight legend \([1-4]/4\)\}.*?\\end\{frame\}', source, re.S))
assert len(frames) == 4
parts = []
for frame in frames:
    body = frame.group()
    rows = body.split(r'\\\midrule', 1)[1].split(r'\bottomrule', 1)[0]
    parsed = [tuple(cell.strip() for cell in row.strip().split(' & '))
              for row in rows.split(r'\\[3pt]') if row.strip()]
    assert all(len(row) == 3 for row in parsed)
    parts.append(parsed)
assert [len(part) for part in parts] == [4, 3, 3, 3]
names = ['One', 'Two', 'Three', 'Four']
definitions = ['% Shared faithful inline snapshot: the original 13 teaching rows, in order.',
               '% Meanings remain in the data; only the recap callback discards them.',
               r'\newcommand{\GELegendTeachingRow}[3]{#1 & #2 & #3\\[3pt]}',
               r'\newcommand{\GELegendRecapRow}[3]{#1 & #2\\[1pt]}']
for name, rows in zip(names, parts):
    definitions.append(r'\newcommand{\GELegendPart' + name + 'Rows}{%')
    for row in rows:
        definitions.append('  ' + r'\GELegendRow' + ''.join('{' + cell + '}' for cell in row) + '%')
    definitions.append('}')
definitions += [r'\newcommand{\GEOpeningLegendRows}{%',
                r'  \GELegendPartOneRows\GELegendPartTwoRows%',
                r'  \GELegendPartThreeRows\GELegendPartFourRows}',
                r'\newcommand{\GELegendRecapBlock}[2]{%',
                r'  \begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{#1\linewidth}>{\raggedright\arraybackslash}X@{}}\toprule',
                r'  \textbf{Symbol or notation}&\textbf{Concept}\\\midrule',
                r'  #2\bottomrule\end{tabularx}}', '']
for frame, name in reversed(list(zip(frames, names))):
    body = frame.group()
    before, remaining = body.split(r'\\\midrule', 1)
    _, after = remaining.split(r'\bottomrule', 1)
    replacement = before + r'\\\midrule' + '\n' + r'\GELegendPart' + name + 'Rows\n' + r'\bottomrule' + after
    replacement = replacement.replace(r'\small\begin{tabular}', r'\let\GELegendRow\GELegendTeachingRow' + '\n' + r'\small\begin{tabular}')
    source = source[:frame.start()] + replacement + source[frame.end():]
source = source.replace(r'\begin{document}', '\n'.join(definitions) + '\n' + r'\begin{document}', 1)
recap = r'''% Final assembly: four logical opening legend frames (2--5), ignoring overlays.
% Exactly one generated recap follows immediately; contiguous rows 1--7, then 8--13.
\begin{frame}[t,label=highlight-legend-recap]{Highlight legend recap}
\small
\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.05}
\let\GELegendRow\GELegendRecapRow
\begin{columns}[T,onlytextwidth]
\begin{column}{.43\textwidth}
\GELegendRecapBlock{.26}{\GELegendPartOneRows\GELegendPartTwoRows}
\end{column}
\begin{column}{.54\textwidth}
\GELegendRecapBlock{.43}{\GELegendPartThreeRows\GELegendPartFourRows}
\end{column}
\end{columns}
\end{frame}

'''
source = source.replace(r'\section{Problem 1}', recap + r'\section{Problem 1}', 1)
source = source.replace('% Source map (line numbers refer to original activities):',
    '% Source map (line numbers refer to original activities):\n'
    '% Final logical frames: 1 title; 2--5 teaching legend; 6 derived recap;\n'
    '% 7 problem context; 8--15 Task 1; 16--26 Task 2; 27 synthesis.\n'
    '% Existing lesson frames and overlay specifications are preserved.\n'
    '% No process-map frames are present in the source deck; none are changed.')
target.write_text(source, encoding='utf-8', newline='\n')
print('Shared snapshot: 13 rows; teaching frames: 4; recap: 1; lesson unchanged.')
