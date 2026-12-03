from pathlib import Path
import re,math,json
s=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex').read_text(encoding='utf-8')
# Private numerical verification from local givens, including every offered combination.
results=[]
for block in s.split('\\problemtitle')[2:]:
    m=re.search(r'\\bar x=([\d.]+).*?\\sigma=([\d.]+).*?n\\in\\\{([^}]+)\\\}.*?Use (.*?)The cost parameters are \$a=([\d.]+).*?\$b=([\d.]+).*?E_0=([\d.]+)',block,re.S)
    assert m,block[:70]
    mean,sd=float(m[1]),float(m[2]); ns=[int(x) for x in m[3].split(',')]
    zs=[float(x) for x in re.findall(r'z\^\*=([\d.]+)',m[4])]
    a,b,e0=map(float,m.group(5,6,7)); rows=[]
    for z in zs:
        for n in ns:
            E=z*sd/math.sqrt(n); penalty=b*(math.e**(E/e0)-1); total=a*n+penalty
            rows.append(dict(n=n,z=z,E=E,L=mean-E,U=mean+E,collection=a*n,penalty=penalty,total=total))
    assert len(ns)==4 and len(rows) in (4,8)
    best=min(rows,key=lambda x:x['total'])
    assert best['n'] not in (min(ns),max(ns)), best
    studies=[]
    for id,L,U,n,z in re.findall(r'([ABCD]) & \$\[([\d.]+),([\d.]+)\]\$ & \$n=(\d+)\$; .*?z\^\*=([\d.]+)',block):
        L,U,n,z=float(L),float(U),int(n),float(z); E=(U-L)/2
        studies.append(dict(id=id,E=E,s=E*math.sqrt(n)/z,W=U-L))
    assert len(studies)==4
    assert max(studies,key=lambda x:x['s'])['id']=='C'
    assert max(studies,key=lambda x:x['W'])['id']=='B'
    results.append(dict(rows=rows,best=best,studies=studies))
assert len(results)==5
Path('tmp/c4-two-tasks-review/calculations.json').write_text(json.dumps(results,indent=2))
assert not re.search(r'\\exp|\bK\b|\bP\b|Task 3|Published reports|minimum.count|eligib',s)
assert re.findall(r'\\problemtitle\{(\d+)\}',s)==['1','2','3','4','5']
print('Verified all 28 cost combinations and all 20 approximate studies.')

assert re.findall(r'\\stageheading\{([^}]+)\}',s)==['Equations and basic procedure','General tasks','Worked example','Guided Example','Independent Practice']
assert s.count(r'\textbf{Task 1:}')==s.count(r'\textbf{Task 2:}')==5
assert s.count(r'\task{Task 1')==s.count(r'\task{Task 2')==3
worked=s.split(r'\stageheading{Worked example}')[1].split(r'\stageheading{Guided Example}')[0]
for row in results[0]['rows']:
    assert f"{row['collection']:.2f} & {row['penalty']:.2f} & {row['total']:.2f}" in worked
    assert f"{row['E']:.4f} & $[{row['L']:.4f},{row['U']:.4f}]$" in worked
for row in results[0]['studies']:
    expected=f"{row['id']} & {row['E']:.6f}" # independent floating-point results checked below
    match=re.search(rf"{row['id']} & ([\d.]+) & ([\d.]+) & ([\d.]+)",worked)
    assert match and all(math.isclose(float(match[j]),row[k],abs_tol=1e-9) for j,k in enumerate(['E','s','W'],1))
original=Path('tmp/c4-two-tasks-review/original.tex').read_text()
assert re.search(r'\\criterionbox\{C4\}\{([^}]+)\}',original)[1]==re.search(r'\\criterionbox\{C4\}\{([^}]+)\}',s)[1]
print('Verified worked tables, five sections, two tasks per problem, numbering 1–5 and unchanged criterion.')
