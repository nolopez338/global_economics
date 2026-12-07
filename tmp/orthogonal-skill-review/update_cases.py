from pathlib import Path
import re,difflib
p=Path('.agents/skills/math-summary-diagrams-slides/assets/diagram_validation_cases.tex')
old=p.read_text(encoding='utf-8-sig');s=old
# Reconcile direct and fork/join patterns with the native corridor helper.
pattern=r'\\draw\[ge procedure arrow\] \((\w+)\.south\)--(?:\+\+\(0,-[.\d]+\)-\|\s*|\s*)\((\w+)\.north\);'
s,n=re.subn(pattern,lambda m:r'\GEConnectV{'+m[1]+'.south}{'+m[2]+r'.north}{($('+m[1]+r'.south)!.5!('+m[2]+r'.north)$)}',s)
assert n==18,n
extra=r'''
% Unequal cards, explicit group-to-group dependency and a real budget feedback.
% Shared geometry includes connectors and annotation in every view/state.
\GEDeclareDiagram{routing}{-.9}{-9.8}{15.9}{.4}{%
 \GEProcedureCard{quantity}{(7,0)}{10cm}{10mm}{Known: $q=\M{12}$ units, fixed fee \M{8} credits; budget \M{30}.}
 \GEProcedureCard{costA}{(3,-2.3)}{4.3cm}{12mm}{Tariff A\par
  \GEDiagramField{$C_A=8+1.5q=\E{26}$}{\Pending{Cost A}}}
 \GEProcedureCard{costB}{(11,-2.3)}{5.7cm}{19mm}{Tariff B (longer explanation)\par
  \GEDiagramField{$C_B=8+2q=\E{32}$ credits\par Fixed fee plus usage charge.}{\Pending{Cost B}}}
 \GEProcedureCard{difference}{(7,-5.9)}{8.8cm}{14mm}{Genuine comparison\par
  \GEDiagramField{$C_B-C_A=32-26=\E{6}$ credits; A is cheaper.}{\Pending{Comparison}}}
 \GEProcedureCard{budget}{(7,-8.1)}{8.8cm}{10mm}{%
  \GEDiagramField{$26\le30$: A fits the budget. If cost exceeds it, reconsider $q$.}{\Pending{Budget check}}}
 \GEConnectV{quantity.south}{costA.north}{(0,-1.8)}
 \GEConnectV{quantity.south}{costB.north}{(0,-1.8)}
 % Unequal source heights use the SAME deliberately reserved join channel.
 \coordinate (cost-join) at (7,-5.4);
 \draw[ge procedure arrow,sharp corners,-] (costA.south) |- (cost-join);
 \draw[ge procedure arrow,sharp corners,-] (costB.south) |- (cost-join);
 \fill[gray!75] (cost-join) circle[radius=1.5pt];
 \draw[ge procedure arrow,sharp corners] (cost-join)--(difference.north);
 \GEConnectV{difference.south}{budget.north}{(0,-7.9)}
 % Same-side exterior feedback avoids both unequal branches and their join.
 \draw[ge procedure arrow,sharp corners] (budget.west)
   -- (-.5,0 |- budget.west) |- (quantity.west);
 \node[anchor=south west,fill=white,inner sep=2pt] at (-.4,-7.8) {Reconsider $q$ if over budget};
 % Cross-group correspondence on the other exterior corridor, not a false join.
 \draw[ge procedure arrow,sharp corners,dashed,-] (costB.east)
   -- (15,0 |- costB.east) |- (difference.east);
 \node[anchor=west,fill=white,inner sep=2pt] (route-note) at (12.4,-8.6) {Compare costs};
 \draw[ge procedure arrow,sharp corners,-] (difference.east)
   -- (14.8,0 |- difference.east) |- (route-note.north);
}
\GEDeclareDiagramView{routing}{upper}{-.8}{-5.55}{15.8}{.3}
\GEDeclareDiagramView{routing}{lower}{-.8}{-9.7}{15.8}{-2.1}
\newcommand{\RoutingSequence}{%
 \begin{frame}[t]{Routing: full map}\centering
  \GEDiagramFull{routing}{\linewidth}{\ViewHeight}\end{frame}
 \begin{frame}[t]{Routing: locate upper}\centering
  \GEDiagramLocator{routing}{upper}{\linewidth}{\ViewHeight}\end{frame}
 \begin{frame}[t]{Routing: upper detail}\centering
  \GEDiagramZoom{routing}{upper}{\linewidth}{\ViewHeight}\end{frame}
 \begin{frame}[t]{Routing: locate lower}\centering
  \GEDiagramLocator{routing}{lower}{\linewidth}{\ViewHeight}\end{frame}
 \begin{frame}[t]{Routing: lower detail}\centering
  \GEDiagramZoom{routing}{lower}{\linewidth}{\ViewHeight}\end{frame}}
'''
s=s.replace(r'\begin{document}',extra+'\n'+r'\begin{document}',1)
s=s.replace(r'\end{document}',r'''
\section{Orthogonal routing}
\GEDiagramCompletefalse\RoutingSequence
\GEDiagramCompletetrue\RoutingSequence
\end{document}''')
print('*** Begin Patch\n*** Update File: '+p.as_posix())
for line in list(difflib.unified_diff(old.splitlines(True),s.splitlines(True),n=3))[2:]:
 print('@@' if line.startswith('@@') else line,end='\n' if line.startswith('@@') else '')
print('*** End Patch')
