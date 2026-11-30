from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import json, random

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
D=ROOT/'book/grade10/term_2/4-learning_evidences'
def fs(values): return [F(str(x)) for x in values]
def config(p,cost,reward,vals,pa,pb,p3,v3,p4,v4,rat,v5,inventory,lot):
 return dict(p=fs(p),cost=cost,reward=reward,vals=vals,pa=fs(pa),pb=fs(pb),p3=fs(p3),v3=v3,p4=fs(p4),v4=v4,rat=rat,v5=v5,inventory=inventory,lot=lot)
OLD={
'original':config([.6]*3,4,5,[0,3,8],[.2,.5,.3],[.4,.4,.2],[.1,.1,.15,.2,.15,.1,.1,.1],[0,0,2,4,7,11,16,23],[.2,.1,.15,.15,.1,.15,.05,.1],[0,2,4,6,10,15,15,25],None,[0,2,5,9,14,20],[4,3,2],[5,12,7,25]),
'1':config([.2,.5,.8],5,7,[0,4,9],[.3,.4,.3],[.5,.2,.3],[.15,.1,.1,.15,.2,.05,.15,.1],[0,0,6,6,10,10,21,21],[.15,.05,.15,.1,.1,.2,.1,.15],[0,0,11,11,22,22,34,34],[2,3,2,2],[0,12,18],[3,4,2],[6,14,8,30]),
'1_1':config([.5,.3,.7],6,9,[0,3,8],[.1,.8,.1],[.1,.15,.75],[.05,.2,.2,.05,.1,.15,.2,.05],[0,0,4,4,9,9,18,18],[.04,.06,.08,.12,.23,.27,.11,.09],[0,0,8,8,19,19,29,29],[3,2,3,3],[0,9,16],[4,7,2],[4,10,6,22]),
'1_2':config([.25,.75,.5],4,10,[0,5,12],[.15,.7,.15],[.15,.3,.55],[.125]*8,[0,0,5,5,12,12,24,24],[.07,.09,.13,.09,.18,.22,.08,.14],[0,0,7,7,17,17,26,26],[4,8,4,4],[0,7,15],[5,3,2],[5,12,7,27])}

def calc(c):
 r={}; steps={}
 def step(key,op,args,refs=None):
  args=list(map(F,args))
  if op=='add': v=sum(args)
  elif op=='multiply': v=prod(args)
  elif op=='subtract': v=args[0]-args[1]
  elif op=='divide': v=args[0]/args[1]
  elif op=='choose': v=F(comb(int(args[0]),int(args[1])))
  elif op=='minimum': v=min(args)
  elif op=='identity': v=args[0]
  else: raise ValueError(op)
  steps[key]=dict(operation=op,arity=len(args),operands=args,result=v,dependencies=refs or [])
  return v
 def grouped(q,rows):
  vals=sorted(set(row['x'] for row in rows)); pm=[]
  for k,x in enumerate(vals):
   group=[i for i,t in enumerate(rows) if t['x']==x]
   pm.append(step(f'{q}.mass.{k}','add' if len(group)>1 else 'identity',[rows[i]['p'] for i in group],[f'{q}.outcome.{i}' for i in group]))
  out=dict(rows=rows,support=vals,pm=pm)
  if q>=3:
   out['cdf']=[step(f'{q}.cdf.{k}','add' if k else 'identity',pm[:k+1],[f'{q}.mass.{i}' for i in range(k+1)]) for k in range(len(pm))]
   for k,v in enumerate(pm):
    step(f'{q}.jump.{k}','subtract',[out['cdf'][k],out['cdf'][k-1] if k else 0])
  assert sum(pm)==1 and all(p>0 for p in pm)
  r[q]=out
  return out
 ps=c['p']; qs=[step(f'1.complement.{i}','subtract',[1,p]) for i,p in enumerate(ps)]
 rows=[]
 for i,bits in enumerate(product([1,0],repeat=3)):
  p=step(f'1.outcome.{i}','multiply',[ps[j] if v else qs[j] for j,v in enumerate(bits)])
  gross=step(f'1.gross.{i}','multiply',[c['reward'],sum(bits)])
  x=step(f'1.money.{i}','subtract',[gross,c['cost']])
  rows.append(dict(label=''.join('S' if b else 'F' for b in bits),p=p,x=x,bits=bits))
 grouped(1,rows)
 rows=[]
 for i,(a,b) in enumerate(product(range(3),repeat=2)):
  p=step(f'2.outcome.{i}','multiply',[c['pa'][a],c['pb'][b]])
  x=step(f'2.money.{i}','add',[c['vals'][a],c['vals'][b]])
  rows.append(dict(label=f"({c['vals'][a]},{c['vals'][b]})",p=p,x=x,indices=[a,b]))
 grouped(2,rows)
 for q in [3,4]:
  rows=[dict(label=str(i),p=p,x=x) for i,(p,x) in enumerate(zip(c[f'p{q}'],c[f'v{q}']))]
  for i,row in enumerate(rows): step(f'{q}.outcome.{i}','identity',[row['p']])
  grouped(q,rows)
 if c['rat']:
  b,cc,d,f=c['rat']; coeff=[F(1)]
  coeff.append(step('5.coeff.B','multiply',[b,1]))
  coeff.append(step('5.coeff.C','multiply',[cc,1]))
  coeff.append(step('5.coeff.D','multiply',[d,coeff[1]]))
  coeff.append(step('5.coeff.E','identity',[coeff[1]]))
  coeff.append(step('5.coeff.F','multiply',[f,coeff[4]]))
  coeff.append(step('5.coeff.G','identity',[coeff[5]]))
  total=step('5.coeff.total','add',coeff)
  a=step('5.baseline','divide',[1,total])
  probs=[step(f'5.outcome.{i}','multiply',[v,a]) for i,v in enumerate(coeff)]
  out=grouped(5,[dict(label=chr(65+i),p=p,x=c['v5'][0 if i<2 else 1 if i<4 else 2]) for i,p in enumerate(probs)])
  out.update(coeff=coeff,total=total,a=a)
 else:
  coeff=[1,2,3,6,3,5]; probs=[F(k,20) for k in coeff]
  grouped(5,[dict(label=chr(65+i),p=p,x=x) for i,(p,x) in enumerate(zip(probs,c['v5']))])
 n0,nl,nh=c['inventory']; lo,hi,bon,cap=c['lot']; nt=n0+nl+nh
 den=step('6.denominator','choose',[nt,3]);rows=[]
 compositions=[(3,0,0),(2,1,0),(1,2,0),(0,3,0),(2,0,1),(1,1,1),(0,2,1),(1,0,2),(0,1,2)]
 for i,(a,b,cc) in enumerate(compositions):
  cs=[step(f'6.choose.{i}.{j}','choose',[n,k]) for j,(n,k) in enumerate(zip(c['inventory'],[a,b,cc]))]
  count=step(f'6.count.{i}','multiply',cs)
  p=step(f'6.outcome.{i}','divide',[count,den])
  faceparts=[step(f'6.facepart.{i}.{j}','multiply',[v,k]) for j,(v,k) in enumerate([(lo,b),(hi,cc)])]
  face=step(f'6.face.{i}','add',faceparts)
  bonus=bon if b and cc else 0
  adjusted=step(f'6.adjusted.{i}','add',[face,bonus])
  x=step(f'6.money.{i}','minimum',[adjusted,cap])
  rows.append(dict(label=f'({a},{b},{cc})',composition=[a,b,cc],count=count,p=p,face=face,bonus=bonus,adjusted=adjusted,x=x))
 out=grouped(6,rows);out.update(den=den,nt=nt)
 for q in range(1,7):
  pm=r[q]['pm']; ids=([2],) if q==1 else ([4],) if q==2 else ([0,1],[3]) if q==3 else ([0],[2,3]) if q==4 else ([0],[2]) if q==5 else ([0,1,2],[5,6])
  # Original has different supports in Q3-Q5: direct final events below are base-role references only.
  if c['rat'] is None and q in [3,4,5]: continue
  r[q]['events']=[]
  for j,indices in enumerate(ids):
   val=step(f'{q}.event.{j}','add' if len(indices)>1 else 'identity',[pm[k] for k in indices])
   r[q]['events'].append(val)
 return r,steps

OLD_RES={k:calc(v) for k,v in OLD.items()}
random.seed(103104)
NEW={}
def forbidden(key):
 return [s[key] for _,s in OLD_RES.values() if key in s]+[s[key] for c,r,s in NEW.values() if key in s]
def clean_steps(steps,keys):
 return all(steps[k]['result'] not in [x['result'] for x in forbidden(k)] for k in keys)
def choose_probs(c,q):
 for attempt in range(200000):
  if q==1:
   p=[random.randrange(20,81,5) for _ in range(3)]
   if any(F(x,100) in [o['p'][i] for o in OLD.values()]+[o[0]['p'][i] for o in NEW.values()] for i,x in enumerate(p)):continue
   c['p']=[F(x,100) for x in p]
  elif q==2:
   p=[]
   for side in ['pa','pb']:
    a,b=random.randrange(10,65,5),random.randrange(10,65,5)
    if a+b>=95:break
    vals=[F(a,100),F(b,100),F(100-a-b,100)]
    if any(v in [o[side][i] for o in OLD.values()]+[o[0][side][i] for o in NEW.values()] for i,v in enumerate(vals)):break
    p.append(vals)
   if len(p)!=2:continue
   c['pa'],c['pb']=p
  else:
   cuts=sorted(random.sample(range(4,97),7)); vals=[F(b-a,100) for a,b in zip([0]+cuts,cuts+[100])]
   if any(v<F(3,100) or v>F(27,100) for v in vals):continue
   if any(v in [o[f'p{q}'][i] for o in OLD.values()]+[o[0][f'p{q}'][i] for o in NEW.values()] for i,v in enumerate(vals)):continue
   c[f'p{q}']=vals
  r,s=calc(c)
  keys=[k for k in s if k.startswith(f'{q}.') and ('.outcome.' in k or '.mass.' in k or '.event.' in k or '.complement.' in k or ('.cdf.' in k and s[k]['result']!=1))]
  if clean_steps(s,keys): return
 raise RuntimeError((q,'no data found'))

for idx,params in [('1_3',dict(reward=12,cost=7,vals=[0,6,14],v3=[0,0,7,7,14,14,27,27],v4=[0,0,9,9,20,20,32,32],rat=[5,4,5,5],v5=[0,10,19],inventory=[6,6,2],lot=[7,17,10,36])),('1_4',dict(reward=14,cost=10,vals=[0,7,16],v3=[0,0,8,8,15,15,29,29],v4=[0,0,10,10,21,21,35,35],rat=[6,5,6,6],v5=[0,11,21],inventory=[7,8,2],lot=[8,19,11,41]))]:
 c=dict(OLD['1']);c.update(params)
 for q in [1,2,3,4]:choose_probs(c,q)
 r,s=calc(c)
 assert len(r[6]['support'])==7
 assert r[6]['rows'][5]['x']==r[6]['rows'][7]['x']<c['lot'][3]
 assert r[6]['rows'][6]['x']==r[6]['rows'][8]['x']==c['lot'][3]
 NEW[idx]=(c,r,s)

def serial(x):
 if isinstance(x,F):return str(x)
 if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [serial(v) for v in x]
 return x
if __name__=='__main__':
 (WORK/'model_results.json').write_text(json.dumps(serial(dict(old=OLD_RES,new=NEW)),indent=2))
 for k,(c,r,s) in NEW.items():
  print(k,serial(c))
  for q in r: print('Q',q,'support',serial(r[q]['support']),'PMF',serial(r[q]['pm']),'events',serial(r[q]['events']))
