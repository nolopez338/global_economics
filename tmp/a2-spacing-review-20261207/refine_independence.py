from pathlib import Path
review = Path(__file__).resolve().parent
s = (review / 'isolated-final.tex').read_text(encoding='utf-8')
s = s.replace(r'\setlength{\RowPadding}{0.55mm}', r'\setlength{\RowPadding}{0.50mm}', 1)
s = s.replace(r'\newcommand{\independencesubrowcell}', r'''% Measure symbol cells too: the final fractions exceed a single text line.
\newcommand{\independencesymbolcell}[1]{%
  \sbox{\CellContent}{#1}%
  \raisebox{\dimexpr(\dp\CellContent-\ht\CellContent)/2\relax}%
    [\dimexpr(\ht\CellContent+\dp\CellContent)/2+0.65mm\relax]%
    [\dimexpr(\ht\CellContent+\dp\CellContent)/2+0.65mm\relax]%
    {\usebox{\CellContent}}%
}
\newcommand{\independencesubrowcell}''', 1)
s = s.replace(r'\let\subrowcell\independencesubrowcell',
              '\\let\\contextcell\\independencesymbolcell\n  \\let\\subrowcell\\independencesubrowcell', 1)
(review / 'refined.tex').write_text(s, encoding='utf-8')
prefix = s[:s.index(r'\begin{document}')+len(r'\begin{document}')]
block = s[s.index('% PAGE A-2:'):s.index('% PAGE B-1:')]
(review / 'refined-a2.tex').write_text(prefix + '\n' + block + '\\end{document}\n', encoding='utf-8')
