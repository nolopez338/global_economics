from pathlib import Path
import shutil,re
root=Path(__file__).resolve().parents[2]
dest=root/'book/grade11/term_2/1-practice_activities'
work=root/'tmp/c2-orthogonal-review'
s=(dest/'G11_T2_L1_C2_practice.tex').read_text(encoding='utf-8')
snapshot=work/'diagram-snapshot';snapshot.mkdir(exist_ok=True)
shutil.copytree(root/'book/preamble',snapshot/'preamble',dirs_exist_ok=True)
shutil.copytree(dest/'c2_support',snapshot/'c2_support',dirs_exist_ok=True)
header=s.split(r'\begin{document}')[0]
header=header.replace(' % \\GTenHighlightsfalse % Uncomment to disable instructional highlights.',r'\GTenHighlightsfalse')
ids=re.findall(r'\\CtwoSummary\{([^}]+)\}',s)
body=r'\begin{document}\phantomsection\label{subsec:c2-cycling-example}\label{subsec:c2-coverage-example}\label{subsec:c2-written-procedure}'+'\n'
for id in ids:
    body+=r'\CtwoSummary{'+id+'}'+r'\clearpage'+'\n'
# Exact actual annotation-figure content, with its preceding explanation.
start=s.index(r'\subsection{Choosing the critical value}')
body+=s[start:s.index(r'\clearpage',start)]+r'\clearpage'+'\n'
start=s.index(r'\subsubsection*{Step 2.')
end=s.index(r'\CtwoSummary{cycling-cutoff}',start)
part=s[start:end]
part=part.split(r'\par\vspace{3mm}\secInicio')[0]
body+=part+r'\end{document}'
(snapshot/'disabled.tex').write_text(header+body,encoding='utf-8')
print('Isolated actual-preamble snapshot:',len(ids),'maps and two annotation figures')
