from pathlib import Path

root = Path(__file__).resolve().parents[2]
review = Path(__file__).resolve().parent
source = (review / 'baseline.tex').read_text(encoding='utf-8')
start = source.index('% PAGE A-2:')
end = source.index('% PAGE B-1:')
a2 = source[start:end]
a2 = a2.replace(r'\selectposterpalette{A}', r'''\selectposterpalette{A}
% A-2 only: the baseline ink occupied y=47.31--870.51 PDF pt on Folio.
% Extend the logical vertical allowance by 24 mm without changing either
% scale (0.726936027) or horizontal dimensions. A 444 mm logical extent,
% centered 3.72 physical mm lower, moves the top upward by 5 physical mm.
% Flush the preceding physical page before changing this delayed mapping.
\ifpgfphysicalpageempty\else\pgfshipoutphysicalpage\fi
\begingroup
\enlargethispage{24mm}
\pgfpageslogicalpageoptions{1}{original height=444mm,
  center=\pgfpoint{4.25in}{\dimexpr6.5in-3.72mm\relax}}%
% Heading gaps and all table clearances below are logical dimensions.
\renewcommand{\sectionheading}[1]{%
  {\HeadingFont\color{PosterAccent}#1\par}%
  \vspace{0.6mm}{\color{PosterInk}\hrule height 0.5pt}\vspace{1.1mm}%
}''', 1)
a2 = a2.replace('% Compact spacing and balanced columns apply only to this middle poster.',
                 '% Measured spacing and balanced columns apply only to this poster.')
a2 = a2.replace(r'\setlength{\RowPadding}{0.1mm}', r'\setlength{\RowPadding}{0.45mm}', 1)
a2 = a2.replace(r'\vspace{2mm}', r'\vspace{2.5mm}', 1)
# Give nested context rows symmetric measured clearance without moving columns.
a2 = a2.replace(r'\setlength{\fboxrule}{0.35pt}', r'''\setlength{\fboxrule}{0.35pt}
\renewcommand{\subrowcell}[1]{\begingroup
  \setlength{\RowPadding}{0.15mm}\centeredcell{#1}\endgroup}''', 1)
a2 = a2.replace(r'''  \ExampleFont\color{PosterInk}%
  % Cancel the frame inset''', r'''  \vspace{0.3mm}\ExampleFont\color{PosterInk}%
  % Cancel the frame inset''', 1)
a2 = a2.replace(r'''  \end{tabular}}\par
  \end{minipage}}\par''', r'''  \end{tabular}}\par\vspace{0.3mm}
  \end{minipage}}\par''', 1)
a2 = a2.replace(r'\vspace{0.5mm}', r'\vspace{0.8mm}')
a2 = a2.replace(r'''\vspace{0.7mm}
% Compact this table locally so the complete probability poster stays on one page.
\setlength{\RowPadding}{0.15mm}''', r'''\vspace{1.2mm}
% Content-measured heights retain extra room for fractions and multiline cells.
\setlength{\RowPadding}{0.55mm}''', 1)
# The independence panel has six corresponding rows, including its calculation.
needle = r'''\textbf{Coin example: independence}\par
  \begingroup'''
a2 = a2.replace(needle, r'''\textbf{Coin example: independence}\par\vspace{1mm}
  \begingroup
  \let\subrowcell\independencesubrowcell''', 1)
a2 = a2.replace(r'\newcommand{\probabilityrow}', r'''\newcommand{\independencesubrowcell}[1]{\begingroup
  \setlength{\RowPadding}{0.25mm}\centeredcell{#1}\endgroup}
\newcommand{\probabilityrow}''', 1)
# Ship A-2 before the local mapping group ends; B pages inherit baseline mapping.
last = a2.rindex('\\newpage')
a2 = a2[:last] + a2[last:].replace(r'\newpage', r'''\newpage
\pgfshipoutphysicalpage
\makeatletter\global\pgf@holdingphysicalpagefalse\makeatother
\endgroup''', 1)
(review / 'candidate.tex').write_text(source[:start] + a2 + source[end:], encoding='utf-8')
print('Prepared A-2-only candidate.')
