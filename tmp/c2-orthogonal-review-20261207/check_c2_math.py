"""Independent expectations for this C2 activity, not a reusable validator."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
import ast, json, hashlib

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
DIR=ROOT/'book/grade10/term_2/1-practice_activities'
tree=ast.parse((HERE/'update_c2.py').read_text(encoding='utf-8'))
cases=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in n.targets))
report={}
for key,title,support,masses,heights,model,unit in cases:
    xs=list(map(F,support.split(','))); ps=list(map(F,masses.split(','))); hs=list(map(F,heights.split(',')))
    assert xs==sorted(set(xs)) and len(xs)==len(ps)==len(hs)
    assert min(ps)>=0 and sum(ps)==1
    assert [sum(ps[:i+1]) for i in range(len(ps))]==hs
    report[key]={'support':support,'mass_total':str(sum(ps)),'cumulative_values':heights}

prizes=Counter()
for selection in combinations([0,0,0,2,2,5,5],3):
    prizes[min(10,sum(selection)+(3 if 2 in selection and 5 in selection else 0))]+=1
assert dict(sorted(prizes.items()))=={0:1,2:6,4:3,5:6,10:19}
maintenance=Counter()
for failure_probability,charge in [(F(1,4),2),(F(3,4),5)]:
    for pattern in product((0,1),repeat=3):
        weight=F(1,2)
        for failure in pattern: weight*=failure_probability if failure else 1-failure_probability
        maintenance[min(6,max(charge*sum(pattern)-1,0))]+=weight
assert dict(sorted(maintenance.items()))==dict(zip([0,1,3,4,5,6],map(F,['28/128','27/128','9/128','9/128','1/128','54/128'])))
assert F(1,2)*F(1,4)+F(1,2)*F(3,4)==F(1,2)
assert F(1,2)*F(1,4)**2+F(1,2)*F(3,4)**2==F(5,16)
reserves=Counter()
for receipt_positions in combinations(range(10),5):
    balance=lowest=0
    for j in range(10):
        balance+=1 if j in receipt_positions else -1
        lowest=min(lowest,balance)
    reserves[-lowest]+=1
assert dict(sorted(reserves.items()))=={0:42,1:90,2:75,3:35,4:9,5:1}
counts=(1,0,0); pmf=[]
for n in range(1,11):
    a,b,c=counts
    counts=(a+c,a+b,b)
    if n>=3:pmf.append(F(c,2**n))
assert counts==(114,151,86)
assert pmf==list(map(F,['1/8','1/8','3/32','5/64','9/128','1/16','7/128','49/1024']))
assert sum(pmf)==F(673,1024)
for n in range(3,11):
    stopping=sum(1 for bits in product('NS',repeat=n) if ''.join(bits).find('SNS')==n-3)
    assert F(stopping,2**n)==pmf[n-3]
source=(DIR/'G10_T2_L1_C2_practice_activity.tex').read_text(encoding='utf-8')
original=(HERE/'original.tex').read_text(encoding='utf-8-sig')
import re
for pattern in [r'\\addplot[^;]+;',r'\\GTenPMFGraph[^\n]+',r'\\stage\{[^\n]+',r'\\problemTasks\{[^\n]+']:
    assert re.findall(pattern,source)==re.findall(pattern,original),pattern
neighbors=json.loads((HERE/'neighbor-hashes.json').read_text())
drift=[path for path,digest in neighbors.items() if hashlib.sha256((DIR/path).read_bytes()).hexdigest()!=digest]
report['concurrent_neighbor_changes']=drift
report['independent_enumerations']=['35 ticket selections','16 conditional printer patterns','252 balanced transaction strings','all S/N strings through length 10']
report['preserved']=['all original addplot commands','all original PMF graph calls','all worked stage declarations','all question/task declarations']
(HERE/'mathematical-checks.json').write_text(json.dumps(report,indent=2))
print('11 finite PMFs and CDFs agree; all four advanced model checks pass; original graph data preserved.')
print('Concurrent neighboring changes (not written by this task):',drift)
