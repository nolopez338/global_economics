from pathlib import Path
import re,subprocess,json
repo=Path.cwd(); run=repo/'tmp/exam-solution-skill-20261211'; book=repo/'book/grade10/term_2/4-learning_evidences'
asset=repo/'.agents/skills/global-economics-exam-solution/assets'
src=(book/'G10_T2_L1_C1C2_exam_solution_1_1.tex').read_text(encoding='utf-8')
support=r'\input{../../../../.agents/skills/global-economics-exam-solution/assets/exam_solution_support.tex}'
# Preserve palette before support color refresh; remove all inline local helpers.
a=src.index('\\input{highlights/highlights.tex}');b=src.index('\\title{')
new=src[:a]+r'\input{highlights/highlights.tex}'+'\n'+r'\input{highlights/specific_highlights.tex}'+'\n'+r'\CoordinatedTermTwoPalette'+'\n'+support+'\n'+src[b:]
new=re.sub(r'\\makeatletter\s*\\renewcommand\{\\@maketitle\}.*?\\makeatother\s*','',new,flags=re.S)
(run/'reference_support.tex').write_text(new,encoding='utf-8')
(run/'reference_baseline.tex').write_text(src,encoding='utf-8')
scaffold=(asset/'template_exam_solution.tex').read_text(encoding='utf-8')
(run/'scaffold.tex').write_text(scaffold,encoding='utf-8')
(run/'scaffold_off.tex').write_text(scaffold.replace('% \\GTenHighlightsfalse', '\\GTenHighlightsfalse'),encoding='utf-8')
# Non-probability example: different grade/term, criterion, unit, symbol/domain.
non=scaffold.replace('Illustrative assessment --- adaptable grade and term','Grade 12 --- Term 1 --- D4').replace('\\ProbabilityWorkedQuestion','').replace('\\ProbabilitySummary','')
non=non.replace('\\input{\\ExamRepositoryRoot.agents/skills/global-economics-exam-solution/assets/example_probability.tex}','')
non=non.replace('\\CoordinatedTermTwoPalette','\\HighlightBasePalette')
start=non.index('\\section*{Evaluated criteria}');end=non.index('\\sectionScored{Crate order')
non=non[:start]+r'''\section*{Evaluated criteria}
\begin{description}\item[D4] Solve and interpret a linear quantity model.\end{description}
\textbf{Available points:} Question 1, Task (i)--(ii), D4: 3. Total D4: 3.
\par\textbf{Marking policy.} Task allocation is fixed; the Partial credit subdivision is proposed.
\section*{Highlight legend}
\GTenHLValue{Quantity}: measured quantities, values and units.
'''+non[end:]
non=non.replace('variable=X,argument=x,units=USD','variable=q,argument=t,units=crates,variable label=Quantity,body font=\\normalsize')
# Exercise configurable variable table without adding probability content.
non=non.replace('\\RequiredResultBox{\\AlgebraAnswer}',r'\RequiredResultBox{\KeyVariable{order quantity}{$q\in\mathbb{Z}_{\geq0}$}\AlgebraAnswer}')
# Duplicate load verifies guard; two setup calls must not repatch headings.
non=non.replace('\\title{',support+'\n'+r'\ExamSolutionSetup{}'+'\n'+r'\title{',1)
(run/'nonprobability.tex').write_text(non,encoding='utf-8')
# Wrapped heading and narrower paired layouts; frame/summary width assertions.
stress=scaffold.replace('Task (i)--(ii) --- Order quantity and transport', 'Task (i)--(ii) --- Determine the feasible order quantity and interpret the complete transport-cost model with all requested contextual units and boundary conditions')
# Insert metrics and runtime frame trap in summary, without altering delivery scaffold.
stress=stress.replace('\\begin{ExamSolutionSummary}',r'''\begin{ExamSolutionSummary}
\renewcommand{\RequiredResultBox}[1]{\PackageError{fixture}{Summary called a result frame}{Use direct payloads}}
''')
(run/'layout_stress.tex').write_text(stress,encoding='utf-8')
print('Fixtures prepared under',run)
