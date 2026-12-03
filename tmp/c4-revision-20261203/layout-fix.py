from pathlib import Path
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8')
s=s.replace('reproduces margins $6.58,6.86,5.7575,4.9$;', 'reproduces margins $6.58$, $6.86$, $5.7575$, and $4.9$;')
s=s.replace('guidedresponsebox[15mm]', 'guidedresponsebox[12mm]').replace('guidedresponsebox[19mm]', 'guidedresponsebox[15mm]')
s=s.replace(r'\Needspace{42\baselineskip}',r'\begin{minipage}{\linewidth}\vspace{0pt}')
s=s.replace(r'\problemtitle{4}',r'\end{minipage}\par\medskip'+'\n'+r'\problemtitle{4}') if False else s
# Keep each independent description intact without allocating answer space.
for n in [4,5]:
    marker=r'\begin{minipage}{\linewidth}\vspace{0pt}'+'\n'+r'\problemtitle{'+str(n)+'}'
    s=s.replace(marker,r'\end{minipage}\par\medskip'+'\n'+marker)
s=s.replace(r'\par\clearpage'+'\n'+r'\endgroup'+'\n'+r'\end{document}',r'\end{minipage}\par\clearpage'+'\n'+r'\endgroup'+'\n'+r'\end{document}')
p.write_text(s,encoding='utf-8')
