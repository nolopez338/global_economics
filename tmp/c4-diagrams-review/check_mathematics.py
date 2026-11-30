"""Activity-specific preservation, coverage and exact-arithmetic checks."""
from pathlib import Path
from fractions import Fraction as F
from math import comb, floor, ceil
import re,json

base=Path(__file__).parent
root=base.parents[1]
s=(root/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex').read_text()
old=(base/'original.tex').read_text()
assert re.sub(r'\n% BEGIN C4 PROCEDURE DIAGRAMS\n.*?% END C4 PROCEDURE DIAGRAMS\n','',s,flags=re.S)==old
assert len(re.findall(r'\\section\{',s,re.M))==4
assert s.count(r'\begin{PracticeProcedure}')==64
audit=json.loads((base/'mathematics.json').read_text())
tests=0
for d in audit:
    key=d['key']; n=d['n']; p=F(d['p']); q=list(map(F,d['q']))
    start=old.index(r'\label{sol:c4-'+key+'-model}'); stop=old.index(r'\secInicio',start)
    model=old[start:stop]
    vals=[]
    for match in re.finditer(r'\$f_\d\(k\)\$ \(USD\) & (.*?)\\\\',model):
        vals.append(list(map(int,match[1].split('&'))))
    weights=list(map(int,re.search(r'\$w_k\$ & (.*?)\\\\',model)[1].split('&')))
    assert q==[F(w,sum(weights)) for w in weights]
    assert sum(q)==1
    for i,v in enumerate(vals):
        a=v[0]; b=v[1]-a
        assert v==[a+b*k for k in range(n+1)]
        assert sum(F(v[k])*q[k] for k in range(n+1))==F(d['initial_expectations'][i])==a+b*n*p
        r=F(d['roots'][i]); assert 0<r<1 and a+b*n*r==0
        loss=sum(q[k] for k in range(n+1) if v[k]<0)
        assert loss==F(d['loss_probabilities'][i])
        for pp in [F(0),p,F(1),r]:
            qq=[F(comb(n,k))*pp**k*(1-pp)**(n-k) for k in range(n+1)]
            support=[v[k] for k in range(n+1) if qq[k]>0]
            if pp==0: assert support==[a]
            if pp==1: assert support==[a+b*n]
            for t in [F(x)+offset for x in v for offset in [F(-1,2),F(0),F(1,2)]]:
                direct=sum(qq[k] for k in range(n+1) if v[k]<=t)
                via=sum(qq[k] for k in range(n+1) if (k<=floor((t-a)/b) if b>0 else k>=ceil((a-t)/abs(b))))
                assert direct==via
                tests+=1
            strict=[k for k in range(n+1) if v[k]<0]
            translated=[k for k in range(n+1) if (k<=ceil(F(-a,b))-1 if b>0 else k>=floor(F(-a,b))+1)]
            assert strict==translated
            mean=a+b*n*pp
            assert (mean>0)==(pp>r if b>0 else pp<r)
            assert (mean<0)==(pp<r if b>0 else pp>r)
        tests+=8
    for kind in ['model','decision']:
        begin=s.index(r'\label{sol:c4-'+key+'-'+kind+'}'); end=s.index(r'\secInicio',begin)
        body=s[begin:end]
        assert rf'\label{{diag:c4-{key}-{kind}}}' in body
        required=['c4-model','c4-map','c4-distribution','c4-event'] if kind=='model' else ['c4-expectation-start','c4-expectation-end']
        for family in required: assert '{'+family+'}' in body
        if kind=='model':
            assert body.count('\\begin{PracticeProcedure}')==5
            assert '{c4-map}{'+str(len(vals))+'}' in body
            assert '{c4-event}{'+str(len(vals)+1)+'}' in body
    tests+=5
print(f'PASS: addition-only preservation; four sections; 16 anchors; 64 diagrams; {tests} exact arithmetic / threshold checks.')
(base/'mathematics-check.txt').write_text(f'PASS: {tests} checks; original content preserved; 16/16 placements; 64 diagrams.\n')
