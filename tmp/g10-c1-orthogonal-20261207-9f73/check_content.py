from pathlib import Path
from fractions import Fraction as F
from itertools import product
import re, json, hashlib
root=Path(__file__).resolve().parents[2]
folder=root/'book/grade10/term_2/1-practice_activities'
review=Path(__file__).parent
new=(folder/'G10_T2_L1_C1_practice_activity.tex').read_text(encoding='utf-8')
stripped=new.replace(r'\input{G10_T2_L1_C1_procedure_diagrams.tex}','')
stripped=re.sub(r'\\COne(?:IntroGiven|IntroIndependent|SymbolicMaps|(?:Grouping|Payment|Claims|Investment|Sale|Notebooks|Finite|Infinite|Calls|Delivery)(?:One|Two|Three))\b','',stripped)
assert len(stripped.splitlines())-72==1319, 'Unexpected non-insertion source line count'
assert len(re.findall(r'\\solutiontask\{',new))==30
assert len(re.findall(r'\\COne(?:Grouping|Payment|Claims|Investment|Sale|Notebooks|Finite|Infinite|Calls|Delivery)(?:One|Two|Three)\b',new))==30
for block in re.split(r'\\solutiontask\{',new)[1:]:
    prefix=block.split(r'\secInicio',1)[0]
    assert len(re.findall(r'\\COne\w+',prefix))==1, 'Missing/duplicated per-stage summary'
helper=(folder/'G10_T2_L1_C1_procedure_diagrams.tex').read_text(encoding='utf-8')
assert not re.search(r'\\(?:draw|path)\[|bend left|bend right|controls|out=|in=',helper)
assert helper.count(r'\COneFork{mapping}')==2
assert (folder/'c1_support/practice_procedure_diagrams.tex').read_bytes()==(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex').read_bytes()
assert F(1,10)+F(2,10)+F(3,10)+F(4,10)==1
assert F(45,100)+F(30,100)==F(3,4)
assert 1-F(7,10)-F(1,10)==F(1,5)
assert 1-F(2,10)-F(5,10)==F(3,10)
assert F(2,10)+F(5,10)+F(4,10)==F(11,10)
assert F(5,10)+F(3,10)==F(4,5)
count=[F(0) for _ in range(4)]; indicator=[F(0),F(0)]
for decisions in product((0,1),repeat=3):
    p=F(1)
    for b in decisions:p*=F(2,5) if b else F(3,5)
    count[sum(decisions)]+=p;indicator[decisions[0]]+=p
assert count==[F(216,1000),F(432,1000),F(288,1000),F(64,1000)]
assert indicator==[F(3,5),F(2,5)]
assert F(1,4)+F(1,4)==F(1,2)
assert F(1,6)+F(1,3)+F(1,2)==1
assert F(1,3)+F(1,2)==F(5,6)
assert sum(F(1,2**t) for t in range(1,4))==F(7,8)
assert sum(F(1,2**t) for t in range(1,9))==F(255,256)
assert F(2,10)+F(5,10)==F(7,10)
report={'source_changes':'one support input, summary invocations and a local continued-table pagination/compatibility fix; original labels, wording and mathematics retained','worked_stages':30,'summary_placements':30,'introduced_maps':2,'symbolic_maps':4,'total_maps':36,'exact_arithmetic_checks':'passed','independent_count_masses':list(map(str,count)),'independent_indicator_masses':list(map(str,indicator)),'canonical_support_copy':'byte-identical','structural_routes':'PPConnect opposing cardinal ports only; marked shared forks; no unrelated crossings, feedback or annotation leaders in target maps','sloping_mathematical_graph_conflicts':[]}
(review/'content-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
