from pathlib import Path
import re,json,hashlib
repo=Path.cwd();run=repo/'tmp/exam-solution-skill-20261211';skill=repo/'.agents/skills/global-economics-exam-solution'
# Local links in maintained instructions are real paths (no external lookup).
links=[]
for p in [skill/'SKILL.md',*list((skill/'references').glob('*.md'))]:
    for x in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if not x.startswith(('http','mailto','#')):
            links.append((str(p.relative_to(repo)),x,(p.parent/x).resolve().exists()))
print('Documentation link checks:',len(links),'broken:',[x for x in links if not x[2]])
# Independently verify the specimen mathematics, boundaries and row totals.
from fractions import Fraction as F
outcomes=[('A',F(1,4),0),('B',F(1,4),3),('C',F(1,4),8),('D',F(1,4),8)]
pmf={v:sum(p for _,p,x in outcomes if x==v) for v in sorted({x for _,_,x in outcomes})}
assert sum(pmf.values())==1
assert [sum(p for x,p in pmf.items() if x<=v) for v in pmf]==[F(1,4),F(1,2),F(1)]
assert sum(p for x,p in pmf.items() if x<3)==F(1,4)
assert sum(p for x,p in pmf.items() if x>=8)==F(1,2)
assert 2*(8-3)==10 and 3*8+1==25
rows=[[F(1,2),F(3,2),F(1,2),F(1,2)],[F(1,2)]*3,[F(1,2),F(3,4),F(1,4)],[F(1,4)]*4]
assert list(map(sum,rows))==[3,F(3,2),F(3,2),1]
print('Independent specimen mathematics and rubric totals: PASS')
# Frontmatter check without replacing/faking the unavailable PyYAML validator.
s=(skill/'SKILL.md').read_text(encoding='utf-8');head=s.split('---')[1]
f=dict(line.split(': ',1) for line in head.strip().splitlines())
assert set(f)=={'name','description'} and f['name']==skill.name and len(f['description'])<1024
assert not re.search(r'\[TODO:',s)
print('Simple existing frontmatter schema/name/description and unfinished markers: PASS (official validator requires unavailable PyYAML)')
(run/'source-checks.json').write_text(json.dumps({'links':links,'math_and_totals':'pass','frontmatter':'manual-equivalent check; PyYAML unavailable'},indent=2))
