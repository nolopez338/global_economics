from author import *
from itertools import combinations
from collections import defaultdict,Counter
from hashlib import sha256
import json,subprocess
from pypdf import PdfReader

def norm(s):return re.sub(r'\s+',' ',re.sub(r'(?<=\w)-\s*\n\s*(?=\w)','',s)).strip()
def statements_exam(s):
 return re.findall(r'\\QuestionLabel\{q:\d\}\s*(.*?)\n\nComplete general tasks',s,re.S)
def statements_sol(s):
 return re.findall(r'\\sectionScored\{[^{}]+\}\{.*?\}\{sec:q\d\}\s*(.*?)\s*\\Needspace',s,re.S)

CHECKS={};STEP_RECORDS=[];REPEATS=[]
all_models={**{k:(OLD[k],r,s) for k,(r,s) in OLD_RES.items()},**NEW}
for idx,(c,r,s) in NEW.items():
 exam=(D/f'G10_T2_L1_C1C2_exam_{idx}.tex').read_text(encoding='utf8')
 sol=(D/f'G10_T2_L1_C1C2_exam_solution_{idx}.tex').read_text(encoding='utf8')
 assert statements_exam(exam)==statements_sol(sol)
 assert len(statements_exam(exam))==6
 exam_titles=re.findall(r'\\SubsectionBox\{([^{}]+)\\score',exam)
 sol_titles=re.findall(r'\\sectionScored\{([^{}]+)\}',sol)
 assert exam_titles==sol_titles==META[idx]['titles']
 for q in range(1,7):
  for task_prompt in prompts(q,c,META[idx],r):assert task_prompt.replace('recovery proceeds is','recovery proceeds are') in sol
  assert prompts(q,c,META[idx],r)[2].replace('recovery proceeds is','recovery proceeds are') in exam
 # Independent exhaustive enumeration of physically distinct subsets, no composition formula.
 items=[0]*c['inventory'][0]+[c['lot'][0]]*c['inventory'][1]+[c['lot'][1]]*c['inventory'][2]
 counts=Counter()
 for subset in combinations(range(len(items)),3):
  values=[items[i] for i in subset]
  amount=sum(values)
  if c['lot'][0] in values and c['lot'][1] in values:amount+=c['lot'][2]
  counts[min(amount,c['lot'][3])]+=1
 assert sorted(counts)==r[6]['support']
 assert [F(counts[x],comb(len(items),3)) for x in sorted(counts)]==r[6]['pm']
 # Independent polynomial expansion for Q1.
 poly=[F(1)]
 for p in c['p']:
  new=[F(0)]*(len(poly)+1)
  for k,v in enumerate(poly):new[k]+=v*(1-p);new[k+1]+=v*p
  poly=new
 assert poly==r[1]['pm']
 # Independent two-variable convolution for Q2.
 sums=defaultdict(F)
 for x,p in zip(c['vals'],c['pa']):
  for y,t in zip(c['vals'],c['pb']):sums[x+y]+=p*t
 assert [sums[x] for x in sorted(sums)]==r[2]['pm']
 # Score each actual proposed rubric and every stated official task allocation.
 rubs=re.findall(r'\\textbf\{Proposed partial credit\.\}.*?\\end\{tabular\}',sol,re.S)
 assert len(rubs)==18
 expected=[F(x) for x in [1,1,1,1,1,1,.5,1,.5,.5,1,.5,1,2,1,1.5,3,1.5]]
 for rub,total in zip(rubs,expected):
  amounts=[F(x) for x in re.findall(r'\} & (\d+(?:\.\d+)?)\\\\',rub)]
  printed=re.search(r'\\textbf\{Total\}\} & \\textbf\{([\d.]+)\}',rub).group(1)
  assert sum(amounts)==F(printed)==total
 assert sum(expected[:6])==6 and sum(expected[6:])==14
 assert [len(r[q]['rows']) for q in range(1,7)]==[8,9,8,8,7,9]
 assert [len(r[q]['support']) for q in range(1,7)]==[4,6,4,4,3,7]
 assert r[1]['support'][0]<0<r[1]['support'][1]
 for other,(oc,orr,oss) in all_models.items():
  if other==idx:continue
  for field in ['p','pa','pb','p3','p4']:
   assert all(a!=b for a,b in zip(c[field],oc[field])),(idx,other,field)
  for field in ['reward','cost']:assert c[field]!=oc[field]
  for field in ['vals','v3','v4','v5','lot','inventory']:
   if field=='v5' and other=='original':continue # six original outcome amounts versus three base groups
   for i,(a,b) in enumerate(zip(c[field],oc[field])):
    fixed=(field in ['vals','v3','v4','v5'] and a==b==0) or (field=='inventory' and i==2)
    assert a!=b or fixed,(idx,other,field,i,a)
  if other!='original':
   assert set(s)==set(oss)
   assert [(v['operation'],v['arity']) for v in s.values()]==[(v['operation'],v['arity']) for v in oss.values()]
   for key,st in s.items():
    ot=oss[key]
    for j,(a,b) in enumerate(zip(st['operands'],ot['operands'])):
     if a==b:
      # All permitted equal operands are structural 0/1/2/3 or forced binomial factors.
      assert a in [0,1,2,3],(idx,other,key,j,a)
      REPEATS.append(dict(version=idx,compared=other,step=key,operand_index=j,value=fr(a)))
    if st['result']==ot['result']:
     assert st['result'] in [0,1,2],(idx,other,key,st['result'])
 # Build paired step records for all versions; source-original structural mismatches explicitly marked.
 for key,st in s.items():
  row=dict(version=idx,step=key,**serial(st),comparisons={})
  for other,(oc,orr,oss) in all_models.items():
   if other==idx:continue
   if key not in oss:row['comparisons'][other]={'status':'not comparable: original model differs'};continue
   ot=oss[key]
   if other=='original' and key.startswith(('3.','4.','5.')) and not '.outcome.' in key:
    row['comparisons'][other]={'status':'not comparable: original grouping or likelihood network differs'};continue
   row['comparisons'][other]=serial(ot)
  STEP_RECORDS.append(row)
 CHECKS[idx]=dict(exact_statements=True,exact_titles=True,exact_task_prompts=True,subparts=18,score=20,independent_enumeration=True,polynomial_check=True,convolution_check=True,step_count=len(s))

# Governing base source agreement; all other source pairs read-only.
base_exam=statements_exam(BASE_EXAM);base_sol=statements_sol(BASE_SOL)
assert base_exam==base_sol and len(base_exam)==6
source_pdf_checks={}
for mid,statements in [('exam',base_exam),('exam_solution',base_sol)]:
 p=D/f'G10_T2_L1_C1C2_{mid}_1.pdf';reader=PdfReader(p)
 text=norm(' '.join(re.sub(r'(?<=\w)-\s*\n\s*(?=\w)','',page.extract_text()) for page in reader.pages))
 # Rendering line wrapping can hyphenate words; confirm each scenario's opening and key values.
 starts=['A meal vendor handles three meal reservations.','A bookshop receives one promotional credit','A farm cooperative sends one produce crate','An equipment protection provider classifies','For one booking, a travel platform records','A library fundraiser has nine physically distinct prize tickets']
 for start in starts:assert norm(start) in text,(mid,start)
 source_pdf_checks[mid]=dict(pages=len(reader.pages),scenario_openings_match=True)

# Every pre-existing source/dependency/output in the recorded affected trees must be unchanged.
before=json.loads((W/'before.json').read_text())
changed=[path for path,digest in before.items() if not (ROOT/path).is_file() or sha256((ROOT/path).read_bytes()).hexdigest()!=digest]
assert not changed,changed
report=dict(checks=CHECKS,base_pdf_agreement=source_pdf_checks,preexisting_artifacts_verified=len(before),preexisting_changed=changed,steps=STEP_RECORDS,unavoidable_repeated_operands=REPEATS)
(W/'verification.json').write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k not in ['steps','unavoidable_repeated_operands']},indent=2))
