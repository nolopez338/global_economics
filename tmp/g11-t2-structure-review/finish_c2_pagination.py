"""Page-break fixes for the specific orphans observed in this batch's C2 renders."""
from refactor import *
p=next(p for p in FILES if '_C2_' in p.name)
s=p.read_text(encoding='utf-8')
for lab in ('prob:c2-compare-three','prob:c2-advanced-c','prob:c2-advanced-d'):
    a=s.index('\\label{'+lab+'}')
    b=s.index('\\QuestionsTasks',a)
    s=s[:b]+'\\clearpage\n'+s[b:]
for lab in ('sol:c2-1-c','sol:c2-2-c','sol:c2-advanced-a-c','sol:c2-advanced-b-c','sol:c2-advanced-c-c'):
    a=s.index('\\label{'+lab+'}')
    b=s.index('\\textbf{Calculations and interpretation.}',a)
    s=s[:b]+'\\clearpage\n'+s[b:]
p.write_text(s,encoding='utf-8',newline='\r\n')
