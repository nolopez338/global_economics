from pathlib import Path
run=Path('tmp/exam-solution-skill-20261211')
# Small API fixture, with source-specific metadata and quantities distinct from
# both reference keys. No delivered source or shared preamble is touched.
s=r'''\def\ExamRepositoryRoot{../../../../}
\makeatletter\edef\input@path{{\ExamRepositoryRoot book/preamble/}}\makeatother
\input{preamble_exams.tex}
\input{../../../../.agents/skills/global-economics-exam-solution/assets/exam_solution_support.tex}
\input{../../../../.agents/skills/global-economics-exam-solution/assets/exam_solution_support.tex}
\HighlightBasePalette
\ExamSolutionSetup{variable=Z,argument=t,units=kg,pmf symbol=g_Z,cdf symbol=G_Z,
 result fraction=.86,rubric fraction=.72,pair gap=16pt,correspondence bow=2mm,
 mass ink=violet!80!black,cdf ink=teal!80!black,body font=\normalsize}
\title{Grade 9 --- Term 4 --- M8 Solutions}\author{}\date{}
\begin{document}\maketitle\ExamSolutionBody
\phantomsection\label{toc}\tableofcontents
\sectionScored{Package mass}{M8-\sml{2}}{sec:mass}
\ExamTaskHeading{Task (d) --- Distribution of package mass \score{2}}\label{sol:mass}
\RequiredResultBox{\KeyVariable{mass of one package}{$S_Z=\{1,4\}$}
\ExamResultPair[.4]{Masses: $g_Z(1)=1/3$, $g_Z(4)=2/3$.}{%
\begin{tikzpicture}\begin{axis}[keyaxis,width=\dimexpr\linewidth-20pt\relax,height=4cm,
xmin=0,xmax=5,xtick={1,4},ymin=0,ymax=1,ylabel={$g_Z(t)$}]
\keyMass{1}{1/3}\keyMass{4}{2/3}
\end{axis}\end{tikzpicture}}}
\begin{ProposedPartialCredit}
\ExamCreditTable{2}{Both exact masses & 1\\ Numerical spacing and units & 1\\}
\end{ProposedPartialCredit}
\secInicio[][sec:mass]
\keyConnectionReading
\end{document}
'''
(run/'configuration.tex').write_text(s,encoding='utf-8')
# Direct summary trap verifies that no helper reintroduces frames in the summary.
p=run/'layout_stress.tex';s=p.read_text().replace('\\begin{ExamSolutionSummary}',r'''\begin{ExamSolutionSummary}
\renewcommand{\mdframed}{\PackageError{fixture}{Summary called mdframed}{Use direct payloads}}
''');(run/'summary_trap.tex').write_text(s)
