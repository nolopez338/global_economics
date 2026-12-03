from pathlib import Path
from decimal import Decimal as D
from math import sqrt,exp,isclose
import re,json,hashlib
root=Path.cwd(); work=root/'tmp/c4-revision-20261203'
s=(root/'book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex').read_text(encoding='utf-8')
expected=json.loads((work/'private-mathematics.json').read_text(encoding='utf-8'))
blocks=re.split(r'\\problemtitle\{[1-5]\}',s)[1:]
assert len(blocks)==5
pat=r'([1-4A-D]) & \$\[([\d.]+),([\d.]+)\]\$ & \$(?:\\sigma|n)=([\d.]+)\$; \$([^$]+)\$; \$z\^\*=([\d.]+)\$'
for i,block in enumerate(blocks):
    records=re.findall(pat,block); assert len(records)==8,(i,len(records))
    recovered=[]; sample=[]
    for ident,l,u,given,level,z in records:
        l,u,given,z=map(D,(l,u,given,z)); e=(u-l)/2; mean=(u+l)/2
        if ident.isdigit():
            n=(z*given/e)**2; assert n==n.to_integral_value()
            expct=expected[i]['reports'][int(ident)-1]
            assert n==expct['n'] and mean==D(expct['m']) and e==D(expct['e'])
            assert mean-z*given/n.sqrt()==l and mean+z*given/n.sqrt()==u
            recovered.append(int(n))
        else:
            sd=e*given.sqrt()/z; width=u-l
            expct=expected[i]['studies']['ABCD'.index(ident)]
            assert sd==D(expct['s']) and width==D(expct['w'])
            assert mean-z*sd/given.sqrt()==l and mean+z*sd/given.sqrt()==u
            sample.append((ident,sd,width))
    assert max(sample,key=lambda r:r[1])[0]=='C' and max(sample,key=lambda r:r[2])[0]=='B'
    minimum=int(re.search(r'n\\ge (\d+)',block)[1])
    assert [str(j+1) for j,n in enumerate(recovered) if n>=minimum]==expected[i]['eligible']
    # Recompute all forward offers from actual source givens.
    mean=D(re.search(r'Keep \$\\bar x=(\d+)',block)[1]); sigma=D(re.search(r'known \$\\sigma=(\d+)',block)[1])
    ns=list(map(int,re.search(r'n\\in\\\{([\d,]+)',block)[1].split(',')))
    a,b,e0=map(D,[re.search(r'\$a=(\d+)',block)[1],re.search(r'\$b=(\d+)',block)[1],re.search(r'\$E_0=(\d+)',block)[1]])
    supplied=re.search(r'Use (.*?)The cost parameters',block,re.S)[1]
    zs=list(map(float,re.findall(r'z\^\*=([\d.]+)',supplied)))
    assert len(ns)==5
    totals=[]
    for z in zs:
        for n in ns:
            e=z*float(sigma)/sqrt(n); penalty=float(b)*(exp(e/float(e0))-1); total=float(a)*n+penalty
            row=next(r for r in expected[i]['costs'] if r['n']==n and r['z']==z)
            assert isclose(total,row['t'],abs_tol=1e-9)
            assert isclose(float(mean)-e,row['L'],abs_tol=1e-10)
            assert isclose(float(mean)+e,row['U'],abs_tol=1e-10)
            totals.append((total,n,z))
    ranked=sorted(totals); assert ranked[0][1]==expected[i]['winner']['n'] and ranked[1][0]>ranked[0][0]
    print(f'Problem {i+1}: {len(totals)} cost combinations; counts {recovered}; separate SD/width winners C/B; ranking gap USD {ranked[1][0]-ranked[0][0]:.2f}')
assert re.findall(r'\\stageheading\{([^}]+)\}',s)==['Equations and basic procedure','General tasks','Worked example','Guided Example','Independent Practice']
assert len(re.findall(r'\\problemtitle\{',s))==5 # five problem uses
ind=s.split(r'\stageheading{Independent Practice}')[1]
assert not any(t in ind for t in [r'\task{',r'\guidedresponsebox',r'\subtaskheading',r'\item'])
assert not re.search(r'\\(?:HL\w+|Highlight\w+|boxed)\b',s)
assert not any(t in s for t in ['priority rule','observed-mean thresholds','width limit'])
criterion=re.search(r'\\criterionbox\{C4\}\{([^}]+)\}',s)[1]
practice=(root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex').read_text(encoding='utf-8')
assert criterion in practice
log=(work/'build/G11_T2_L1_C4_classroom_activity.log').read_text(encoding='utf-8')
assert not re.search(r'Overfull|Underfull|LaTeX Warning|Package .* Warning|^!',log,re.M)
print('Source structure, exact criterion, unsolved independent boundary and log diagnostics passed.')

