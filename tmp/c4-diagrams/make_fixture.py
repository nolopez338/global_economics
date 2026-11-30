from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[2]
out=Path(__file__).parent/'fixture'
out.mkdir(exist_ok=True)
scaffold=(root/'.agents/skills/global-economics-home-practice/assets/template_home_practice.tex').read_text(encoding='utf-8')
preamble=scaffold[:scaffold.index('\\begin{document}')]
preamble=preamble.replace('% Define source-appropriate role macros', '\\input{highlights/specific_highlights.tex}\n\\CoordinatedTermTwoPalette\n% Define source-appropriate role macros')
decl=r'''
\input{practice_procedure_diagrams.tex}% Repeated input is intentionally guarded.
\newcommand{\FixtureBase}{\PPStage{known}{Shared known quantities}\PPStage{calc}{Rate and substitution}}
\newcommand{\FixtureEnd}{\PPStage{check}{Result and reconstruction check}}
\PPDeclareFamily{fixture-base}{\FixtureBase\FixtureEnd}
\PPDeclareFamily{fixture-extended}{\FixtureBase\PPExtension{credit}{Credit}{Extra operation}\FixtureEnd}
\PPDeclareFamily{fixture-start}{\FixtureBase}
\PPDeclareFamily{fixture-end}{\FixtureEnd}
\PPDeclareFamily{fixture-inverse}{\PPStage{report}{Reported total}\PPStage{recover}{Recover missing rate}\PPStage{check}{Reconstruct}}
'''
body=r'''
\begin{document}
\section*{Isolated diagram integration fixture}
Same article scaffold and declared repository preamble dependencies; no lesson
document is used as a fixture. Normal-size text throughout.
\textbf{Detailed two-case shared input and merge.}
\begin{PracticeProcedure}[mode=detailed,lane height=32mm,heading height=23mm]{fixture-base}{2}
\PPShared{known}{$F=8$ credits\\$q=12$ units}
\PPCell{calc}{1}{A: $r_A=1.5$\\$8+1.5(12)=26$}
\PPCell{calc}{2}{B: $r_B=2$\\$8+2(12)=32$}
\PPShared{check}{Both totals reconstruct the inputs.\\$32-26=6$ credits}
\PPConnect{known-shared}{calc-1}{}
\PPConnect{known-shared}{calc-2}{}
\PPConnect{calc-1}{check-shared}{}
\PPConnect{calc-2}{check-shared}{}
\end{PracticeProcedure}
\textbf{Symbolic version of the same family.}
\begin{PracticeProcedure}[mode=compact,lane height=28mm,heading height=23mm]{fixture-base}{1}
\PPCell{known}{1}{$F,q,r$ known}
\PPCell{calc}{1}{$T=F+rq$}
\PPCell{check}{1}{$T-F=rq$}
\PPConnect{known-1}{calc-1}{}
\PPConnect{calc-1}{check-1}{}
\end{PracticeProcedure}
\clearpage
\textbf{Compact three-case extension, long headings, multiline maths.}
\begin{PracticeProcedure}[mode=compact,lane height=34mm,heading height=27mm,column gap=7mm]{fixture-extended}{3}
\PPShared{known}{$F=8$\\$q=12$\\Credit $=6$}
\PPCell{calc}{1}{A: $r=1.5$\\$T=8+18$\\$=26$}
\PPCell{calc}{2}{B: $r=2$\\$T=8+24$\\$=32$}
\PPCell{calc}{3}{C: $r=2.5$\\$T=8+30$\\$=38$}
\PPCell{credit}{1}{$26-6=20$}
\PPCell{credit}{2}{$32-6=26$}
\PPCell{credit}{3}{$38-6=32$}
\PPCell{check}{1}{$20+6=26$}
\PPCell{check}{2}{$26+6=32$}
\PPCell{check}{3}{$32+6=38$}
\PPConnect{known-shared}{calc-1}{}
\PPConnect{known-shared}{calc-2}{}
\PPConnect{known-shared}{calc-3}{}
\PPConnect{calc-1}{credit-1}{}
\PPConnect{calc-2}{credit-2}{}
\PPConnect{calc-3}{credit-3}{}
\PPConnect{credit-1}{check-1}{}
\PPConnect{credit-2}{check-2}{}
\PPConnect{credit-3}{check-3}{}
\end{PracticeProcedure}
\textbf{A different inverse family.}
\begin{PracticeProcedure}[mode=compact,lane height=30mm,heading height=23mm]{fixture-inverse}{1}
\PPCell{report}{1}{$T=26$, $F=8$\\$q=12$}
\PPCell{recover}{1}{$r=(T-F)/q$\\$=18/12=1.5$}
\PPCell{check}{1}{$8+1.5(12)=26$}
\PPConnect{report-1}{recover-1}{}
\PPConnect{recover-1}{check-1}{}
\end{PracticeProcedure}
\clearpage
\textbf{Linked panel 1 of 2: continues with $T_A,T_B$ in credits.}
\begin{PracticeProcedure}[mode=compact,lane height=32mm,heading height=23mm]{fixture-start}{2}
\PPShared{known}{$F=8$, $q=12$}
\PPCell{calc}{1}{A: $8+1.5(12)=26$}
\PPPanel{calc}{2}{\begin{tabular}{@{}lr@{}}B rate&2\\B total&32\end{tabular}}
\PPConnect{known-shared}{calc-1}{}
\PPConnect{known-shared}{calc-2}{}
\end{PracticeProcedure}
\textbf{Linked panel 2 of 2: continues from $T_A=26,T_B=32$ credits.}
\begin{PracticeProcedure}[mode=compact,lane height=28mm,heading height=23mm]{fixture-end}{2}
\PPCell{check}{1}{A: $26-8=18=1.5(12)$}
\PPCell{check}{2}{B: $32-8=24=2(12)$}
\end{PracticeProcedure}
\end{document}
'''
body=body.replace('\\PPConnect{','\\PPConnect[shorten <=3mm,shorten >=3mm]{')
body=body.replace('$T=F+rq$',r'$\HighlightStroke{yellow}{T}=F+rq$')
(out/'fixture.tex').write_text(preamble+decl+body,encoding='utf-8')
(out/'fixture-off.tex').write_text(preamble+decl+r'\GTenHighlightsfalse'+'\n'+body,encoding='utf-8')
shutil.copyfile(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex',out/'practice_procedure_diagrams.tex')
print(out)
