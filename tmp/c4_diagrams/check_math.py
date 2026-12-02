"""Task-specific mathematical/source checks, not a reusable diagram validator."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,lcm
import re,json,hashlib
w=Path(__file__).resolve().parent
root=w.parents[1]
dest=root/'book/grade10/term_2/1-practice_activities'
old=(w/'before.tex').read_text(encoding='utf-8')
new=(dest/'G10_T2_L1_C4_practice_activity.tex').read_text(encoding='utf-8')
assert re.sub(r'% BEGIN C4 DIAGRAM INSERTION\n.*?% END C4 DIAGRAM INSERTION\n','',new,flags=re.S)==old
plain=(w/'plain.tex').read_text(encoding='utf-8')
maps=(dest/'G10_T2_L1_C4_practice_maps.tex').read_text(encoding='utf-8')
unwrapped=maps
roles=re.compile(r'\\(?:Indicator|SuccessProb|FailureProb|Money|TransformationFunction|ExpectedValue|TrialCount|Count|HLProbability|HLCumulativeProbability|HLMathEvent)\{')
while (mm:=roles.search(unwrapped)):
 start=mm.end();depth=1;j=start
 while depth:
  if unwrapped[j]=='{':depth+=1
  elif unwrapped[j]=='}':depth-=1
  j+=1
 unwrapped=unwrapped[:mm.start()]+unwrapped[start:j-1]+unwrapped[j:]
def fmt(x):
 x=F(x)
 return str(x.numerator) if x.denominator==1 else rf'\frac{{{x.numerator}}}{{{x.denominator}}}'
def val(s):
 s=s.strip('$ .')
 f=re.fullmatch(r'\\frac\{(-?\d+)\}\{(\d+)\}',s)
 return F(*map(int,f.groups())) if f else F(s)
report=[]
for d in json.loads((w/'data.json').read_text()):
 key=d['key'];n=d['n'];p=F(d['p0']);plans=d['plans']
 block=plain.split(r'\label{sol:c4-'+key+'-model}')[1].split(r'\secInicio')[0]
 decision=plain.split(r'\label{sol:c4-'+key+'-decision}')[1].split(r'\secInicio')[0]
 probs=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
 assert sum(probs)==1
 den=lcm(*(x.denominator for x in probs))
 for detail in ([False,True] if key in ['art','internet'] else [False]):
  stem=key.capitalize()+('Detailed' if detail else '')
  mb=unwrapped.split(r'\newcommand{\CFour'+stem+'Model}')[1].split(r'\newcommand')[0]
  eb=unwrapped.split(r'\newcommand{\CFour'+stem+'Expectation}')[1].split(r'\newcommand')[0]
  assert f'D={den}' in mb
  model_tables=re.findall(r'\\begin\{tabular\}\{@\{\}ccc@\{\}\}(.*?)\\end\{tabular\}',mb,re.S)
  assert len(model_tables)==len(plans)
  for i,((name,a,b),t) in enumerate(zip(plans,model_tables),1):
   actual=re.findall(r'\$(-?\d+)\$ & \$q_(\d+)\$ & \$(\d+)\$',t)
   running=F(0);expected=[]
   for k in sorted(range(n+1),key=lambda k:a+b*k):
    running+=probs[k]
    expected.append((str(a+b*k),str(k),str(int(running*den))))
   assert actual==expected,(key,detail,i,actual,expected)
   exact_root=F(-a,b*n);mean=a+b*n*p;lp=sum(probs[k] for k in range(n+1) if a+b*k<0)
   assert rf'P_{{p_0}}(Y_{i}<0)={fmt(lp)}' in mb
   assert rf'p_{i}^*={fmt(exact_root)}' in eb
   assert f'={fmt(mean)}$ USD per {d["period"]}' in eb
   assert f'{a}+({b*n})({fmt(exact_root)})=0' in eb
   pos='('+fmt(exact_root)+',1]' if b>0 else '[0,'+fmt(exact_root)+')'
   neg='[0,'+fmt(exact_root)+')' if b>0 else '('+fmt(exact_root)+',1]'
   assert rf'\mathbb E[Y_{i}]>0\iff p\in '+pos in eb
   assert rf'\mathbb E[Y_{i}]<0\iff p\in '+neg in eb
 pmfs=re.findall(r'Initial (?:count|monetary) distribution:.*?\\begin\{tabular\}\{cccl\}(.*?)\\end\{tabular\}',block,re.S)
 assert len(pmfs)==len(plans)+1
 for i,t in enumerate(pmfs):
  rows=re.findall(r'\$([^$]+)\$ & \$q_\{(\d+)\}\(p_0\)\$ & \$([^$]+)\$ & \$([\d.]+)\$',t)
  assert len(rows)==n+1
  order=range(n+1) if i==0 else sorted(range(n+1),key=lambda k:plans[i-1][1]+plans[i-1][2]*k)
  for row,k in zip(rows,order):
   y,ki,mass,approx=row
   expected=k if i==0 else plans[i-1][1]+plans[i-1][2]*k
   assert val(y)==expected and int(ki)==k
   assert val(mass)==probs[k] and approx==f'{float(probs[k]):.4f}'
 # Check complete numerical CDF values in every count/monetary block.
 cdfblocks=re.findall(r'The complete initial CDF is(.*?)Each left endpoint',block,re.S)
 assert len(cdfblocks)==len(plans)+1
 for i,t in enumerate(cdfblocks):
  order=list(range(n+1)) if i==0 else sorted(range(n+1),key=lambda k:plans[i-1][1]+plans[i-1][2]*k)
  cum=F(0)
  for k in order[:-1]:
   cum+=probs[k]
   frac=rf'\frac{{{cum.numerator}}}{{{cum.denominator}}}'
   assert frac in t,(key,i,cum)
 # Supports and separate existing graphs are an independent cross-check.
 graphs=re.findall(r'\\BreakEvenGraph\{(\d+)\}\{(-?\d+)\}\{(-?\d+)\}\{(\d+/\d+)\}',decision)
 assert len(graphs)==len(plans)
 alternatives=[]
 for i,((name,a,b),g) in enumerate(zip(plans,graphs),1):
  support=sorted(a+b*k for k in range(n+1));rootp=F(-a,b*n)
  assert 0<rootp<1
  assert tuple(map(int,g[:3]))==(i,a,a+b*n) and F(g[3])==rootp
  assert a+b*n*rootp==0
  sm=re.search(r'S_\{Y_'+str(i)+r'\}=\\\{([^}]+)\\\}',block)
  assert sm and [int(x) for x in sm[1].split(',')]==support
  loss=[k for k in range(n+1) if a+b*k<0]
  lp=sum(probs[k] for k in loss)
  mean=sum((a+b*k)*probs[k] for k in range(n+1))
  assert mean==a+b*n*p
  # Check signs on both sides, endpoint distributions, and strict zero exclusion.
  for z in [F(0),rootp/2,(rootp+1)/2,F(1)]:
   assert ((a+b*n*z)>0)==((z>rootp) if b>0 else (z<rootp))
  zero=[k for k in range(n+1) if a+b*k==0]
  assert not set(zero)&set(loss)
  for z,k0 in [(F(0),0),(F(1),n)]:
   ep=[F(comb(n,k))*z**k*(1-z)**(n-k) for k in range(n+1)]
   assert ep[k0]==1 and sum(ep)==1
  alternatives.append(dict(name=name,support=support,loss_counts=loss,loss_probability=str(lp),initial_mean=str(mean),root=str(rootp),endpoints=[a,a+b*n]))
 report.append(dict(scenario=key,n=n,p0=str(p),masses=list(map(str,probs)),requested_probability=str(sum(probs[d['lo']:d['hi']+1])),alternatives=alternatives))
assert maps.count(r'\begin{PracticeMap}')==22
assert new.count('% BEGIN C4 DIAGRAM INSERTION')==19
assert (dest/'practice_procedure_diagrams_v2.tex').read_bytes()==(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex').read_bytes()
(w/'math-checks.json').write_text(json.dumps({'insertion_only_preservation':True,'map_count':22,'scenarios':report},indent=2))
print('Passed: original text; original PMFs/CDFs/supports; generated map tables, loss probabilities, means, exact roots/root checks and sign intervals; 18 alternatives and both detailed repetitions; endpoint distributions; 22 map bodies; exact v2 snapshot.')
