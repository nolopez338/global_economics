from pathlib import Path
base=Path(__file__).parent
prefix=(base/'portable/lesson.tex').read_text().split(r'\begin{document}')[0]
code=r'''
\newcommand{\FixtureContent}{Compute $\Cnt3\cdot\Cnt4$.\par
\ifGEMapComplete $\Cnt3\cdot\Cnt4=\Exp{12}$.\par\CountCDF
\else Reasoning and representation pending.\fi}
\newcommand{\FixtureNode}[2]{\GEProcessNode{#1}{#2}{#1}{26mm}{12mm}{\FixtureContent}}
\newcommand{\FixtureSequence}{\begin{tikzpicture}
\FixtureNode{s1}{(0,0)}\FixtureNode{s2}{(4,0)}\FixtureNode{s3}{(8,0)}
\draw[ge process arrow](s1.east)--(s2.west);\draw[ge process arrow](s2.east)--(s3.west);
\end{tikzpicture}}
\newcommand{\FixtureFork}{\begin{tikzpicture}
\FixtureNode{p1}{(0,0)}\FixtureNode{p2}{(4,1.2)}\FixtureNode{p3}{(4,-1.2)}\FixtureNode{p4}{(8,0)}
\draw[ge process arrow](p1.east)--(p2.west);\draw[ge process arrow](p1.east)--(p3.west);
\draw[ge process arrow](p2.east)--(p4.west);\draw[ge process arrow](p3.east)--(p4.west);
\end{tikzpicture}}
\newcommand{\FixtureGroups}{\begin{tikzpicture}
\FixtureNode{a1}{(0,0)}\FixtureNode{a2}{(4,0)}\FixtureNode{b1}{(0,-2.8)}\FixtureNode{c1}{(4,-2.8)}
\begin{scope}[on background layer]
\node[ge process group,fit=(a1)(a1-heading)(a2)(a2-heading)](ga){};
\node[ge process group,fit=(b1)(b1-heading)](gb){};
\node[ge process group,fit=(c1)(c1-heading)](gc){};
\end{scope}
\draw[ge process arrow](a1.east)--(a2.west);
\draw[ge process arrow](a2.west)--(2,-.25)--(2,-1.5)-|(b1-heading.north);
\draw[ge process arrow](a2.south)--(c1-heading.north);
\end{tikzpicture}}
\begin{document}
'''
for name in ['Sequence','Fork','Groups']:
 for state in ['false','true']:
  code+=r'\begin{frame}[t]{Fixture: '+name+' / '+state+'}\n'+r'\GEMapComplete'+state+r'\centering\Fixture'+name+'\n'+r'\end{frame}'+'\n'
code+=r'''
\begin{frame}[t]{Shared content: stable overlays}
\GEInstructiontrue\Question{Compute $3\cdot4$.}
\Show{2}{$\Cnt3\cdot\Cnt4=\Exp{12}$.}
\Show{3}{\CountCDF}
\end{frame}
\end{document}
'''
for v in ['fixture-on','fixture-off']:
 d=base/v; (d/'build').mkdir(parents=True,exist_ok=True)
 text=prefix+code
 if v.endswith('off'):text=text.replace(r'\GTenHighlightstrue',r'\GTenHighlightsfalse')
 (d/'lesson.tex').write_text(text)
print('Prepared native helper sequence, fork/join and grouped fixtures in both toggle states.')
