from read_sources import *
from fractions import Fraction as F
from math import comb
from itertools import product
DATA=json.loads((Path(__file__).parent/'inventory.json').read_text())
CONFIG={
'1':([.2,.5,.8],7,5,[0,4,9],[.3,.4,.3],[.5,.2,.3],2,3,3,4,6,14,8,30),
'1_3':([.3,.45,.55],12,7,[0,6,14],[.45,.35,.2],[.25,.35,.4],5,4,6,6,7,17,10,36),
'1_4':([.8,.65,.35],14,10,[0,7,16],[.5,.15,.35],[.55,.1,.35],6,5,7,8,8,19,11,41),
'1_5':([.5,.2,.8],19,8,[0,8,18],[.5,.25,.25],[.2,.4,.4],2,3,4,4,9,22,13,47),
'1_6':([.28,.62,.66],17,9,[0,9,20],[.31,.32,.37],[.12,.21,.67],8,7,9,9,10,24,14,51),
'1_7':([.55,.42,.46],20,13,[0,10,23],[.12,.37,.51],[.14,.48,.38],9,10,10,10,11,26,15,55)}
DEFS={
'1':['net contribution from the three meal reservations after the handling cost',"total promotional credit from one credit from each distributor",'handling fee for one produce crate',"provider’s payout for one claim",'account credit for one booking','final payout for one uniformly selected three-ticket subset after the bonus and cap'],
'1_3':['net income from the three energy-saving trials after the inspection cost','total royalty payment for the two recordings for one month','licence fee for one digital design transaction','recovery proceeds for one appliance','conservation charge for one archaeological fragment','final salvage payment for one uniformly selected three-lot subset after the incentive and cap'],
'1_4':['net revenue from the three licensing offers after the digitisation cost','total sale payment for the two recovered-material batches','testing charge for one soil sample','compensation for one field-research participant','procurement payment for one fruit lot','final recovery commission for one uniformly selected three-file subset after the bonus and cap'],
'1_5':['net contribution from the three colonies for one winter after the veterinary cost','total takings from the two vending machines for one day','operating charge for one telescope session','award payment for one wildlife photography entry','refurbishment cost for one used drill bit','final payment for one uniformly selected three-bottle subset after the incentive and cap'],
'1_6':['net contribution from the three hens on one morning after the feed cost','total earnings from the two wind turbines for one day','treatment cost for one reservoir sample','deposit return for one ended tenancy','restoration cost for one forest parcel after a storm','final payment for one uniformly selected three-stamp subset after the bonus and cap'],
'1_7':['net contribution from the three rock samples after the assay cost','total sale proceeds from the two fishing traps','dye cost for one fabric batch','dividend payment for one cooperative member','response cost for one security alert','final payment for one uniformly selected three-module subset after the bonus and cap']}
def fraction(cell):
    s=plain(cell)
    m=re.search(r'\\frac\{(\d+)\}\{(\d+)\}|(\d+)\s*/\s*(\d+)',s)
    if m:return F(int(m[1] or m[3]),int(m[2] or m[4]))
    raise ValueError(cell)
def table_rows(t):
    s=plain(t)
    s=re.search(r'\\begin\{tabular\}.*?\\midrule(.*?)\\bottomrule',s,re.S)[1]
    return [r.strip() for r in re.split(r'\\\\(?:\[[^\]]*\])?',s) if r.strip()]
def grouping(rows):
    g={}
    for r in rows:g[r['x']]=g.get(r['x'],F(0))+r['p']
    return dict(sorted(g.items()))
def build(v):
    p,reward,cost,vals,p1,p2,k,l,z,lo,lv,hv,bonus,cap=CONFIG[v]
    qs=DATA[v]
    for i,q in enumerate(qs):
        q['definition']=DEFS[v][i]
        q['n']=i+1
    qs[0]['trial_p']=[F(str(x)) for x in p]; qs[0]['reward']=reward; qs[0]['cost']=cost
    symbols=('K','C') if v=='1' else ('S','F')
    qs[0]['symbols']=symbols
    qs[0]['rows']=[dict(name=''.join(symbols[a] for a in bits),p=__import__('functools').reduce(lambda a,b:a*b,[F(str(p[j])) if b==0 else 1-F(str(p[j])) for j,b in enumerate(bits)],F(1)),x=reward*bits.count(0)-cost,bits=bits) for bits in product([0,1],repeat=3)]
    qs[1]['values']=vals; qs[1]['marginals']=[[F(str(a)) for a in p1],[F(str(a)) for a in p2]]
    qs[1]['rows']=[dict(name=f'({a},{b})',p=F(str(p1[i]))*F(str(p2[j])),x=a+b,pair=(a,b)) for i,a in enumerate(vals) for j,b in enumerate(vals)]
    for i in [2,3]:
        q=qs[i]; original=table_rows(q['tasks'][0]['raw'])
        desc=q['description']
        probs=[F(s) for s in re.search(r'Their probabilities are (.*?), respectively',desc)[1].replace(' and ', ', ').split(', ')]
        values=[int(s) for s in re.search(r'The corresponding .*? are (.*?) USD, respectively',desc)[1].replace(' and ', ', ').split(', ')]
        assert len(probs)==len(values)==len(original)==8
        q['rows']=[dict(name=r.split('&')[0].strip(),p=pr,x=x) for r,pr,x in zip(original,probs,values)]
    q=qs[4]; w=[1,k,l,k*k,k,k*k,k*k]; d=sum(w)
    meanings=re.findall(r'([A-G]) \(([^)]+)\)',q['description'])
    assert len(meanings)==7
    monetary=[int(a) for a in re.findall(r'(\d+) USD',q['description'])[:3]]
    q.update(k=k,l=l,weights=w,denominator=d,rows=[dict(name=f'{a}: {b}',p=F(ww,d),x=monetary[j],letter=a) for (a,b),ww,j in zip(meanings,w,[0,0,1,1,2,2,2])])
    q=qs[5]; denom=comb(z+lo+2,3)
    comps=[(3,0,0),(2,1,0),(1,2,0),(0,3,0),(2,0,1),(1,1,1),(0,2,1),(1,0,2),(0,1,2)]
    rows=[]
    for a,b,c in comps:
        count=comb(z,a)*comb(lo,b)*comb(2,c); face=lv*b+hv*c; add=bonus if b>=1 and c>=1 else 0
        rows.append(dict(name=f'({a},{b},{c})',comp=(a,b,c),count=count,p=F(count,denom),face=face,bonus=add,y=face+add,x=min(face+add,cap)))
    q.update(z=z,lo=lo,lv=lv,hv=hv,bonus=bonus,cap=cap,denominator=denom,rows=rows)
    for q in qs:
        q['pmf']=grouping(q['rows']);q['support']=list(q['pmf'])
        q['cdf']=[];cum=F(0)
        for mass in q['pmf'].values():cum+=mass;q['cdf'].append(cum)
        assert cum==1 and all(r['p']>0 for r in q['rows'])
        for t in q['tasks']:
            assert sum((F(s) for s in re.findall(r'&\s*([\d.]+)\\\\',t['rubric'])),F(0))==F(t['total'])
        # Compare EVERY original distinct mapping and exact probability to an
        # independently generated scenario model before using the new payloads.
        t=q['tasks'][1 if q['n']<=2 else 0]['raw']
        src=table_rows(t)
        assert len(src)==len(q['rows']),(v,q['n'],len(src))
        for r,new in zip(src,q['rows']):
            cells=r.split('&')
            pc=cells[2] if q['n']<=2 or q['n']==6 else cells[1]
            assert fraction(pc)==new['p'],(v,q['n'],r,new)
            assert int(re.findall(r'-?\d+',cells[-1])[-1])==new['x'],(v,q['n'],r,new)
        q['events']=[]
        inst=q['tasks'][2]['instruction']
        for op,bound in re.findall(r'(exactly|less than|at least) (\d+) USD',inst):
            b=int(bound); chosen=[x for x in q['support'] if (x==b if op=='exactly' else x<b if op=='less than' else x>=b)]
            q['events'].append(dict(op=op,bound=b,chosen=chosen,p=sum((q['pmf'][x] for x in chosen),F(0))))
        assert len(q['events'])==(1 if q['n']<=2 else 2)
    return qs
MODELS={v:build(v) for v in VERSIONS}
if __name__=='__main__':
    for v,qs in MODELS.items():
        print(v,'all outcome mappings, exact probabilities and rubric rows agree; totals:',[sum(F(t['total']) for t in q['tasks']) for q in qs])
        for q in qs:print(' Q',q['n'],'PMF',q['pmf'],'CDF',q['cdf'],'events',[(e['op'],e['bound'],str(e['p'])) for e in q['events']])
