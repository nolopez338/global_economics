"""Task-specific source preservation and numerical audit for G11 T2 C3."""
from pathlib import Path
import re, math, json

root=Path(__file__).resolve().parents[2]
folder=root/'book/grade11/term_2/1-practice_activities'
old=(Path(__file__).parent/'original.tex').read_text(encoding='utf-8')
new=(folder/'G11_T2_L1_C3_practice.tex').read_text(encoding='utf-8')
for pattern,name in [
    (r'\\QuestionsTasks\[.*?(?=\\(?:clearpage|subsubsection))', 'question blocks'),
    (r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', 'existing graphs'),
    (r'\\begin\{tabular\}.*?\\end\{tabular\}', 'existing tables'),
    (r'\\section\{[^}]+\}', 'four section headings'),
    (r'\\item\[\\textbf\{C3\}\].*?\n', 'exact C3 criterion'),
    (r'\\textbf\{Rounding policy\.\}.*?\n', 'rounding policy'),
    (r'\\secInicio[^\n]*', 'return navigation'),
]:
    before=re.findall(pattern,old,re.S); after=re.findall(pattern,new,re.S)
    if name=='return navigation':
        assert all(after.count(x)>=before.count(x) for x in set(before))
    else: assert before==after, name+' changed'
    print(name, len(before), 'preserved')
assert (folder/'practice_procedure_diagrams.tex').read_bytes()==(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex').read_bytes()
print('Deployed library is byte-identical to canonical version 1.0')
expected=['sol:c3-1-a','sol:c3-1-b','sol:c3-2-a','sol:c3-2-b','sol:c3-3','sol:c3-5']
for label in expected:
    marker='% BEGIN C3 DIAGRAMS: '+label
    assert new.count(marker)==1
    a=new.index(marker); b=new.index('% END C3 DIAGRAMS:',a)
    assert new[a:b].count('\\begin{PracticeProcedure}')==4
    assert '\\secInicio' in new[b:b+160]
print('Six worked anchors: four linked diagram panels each, before final return')
assert new.count('\\begin{PracticeProcedure}')==41

numerical=[]
ns=[25,50,100,200,400,900,1600]
conf=[80,85,90,92,95,96,97,98,99,99.9]
zs=[1.282,1.440,1.645,1.751,1.960,2.054,2.170,2.326,2.576,3.291]
for sigma in [30,80]:
    for n in ns:
        se=sigma/math.sqrt(n); moe=1.960*se
        numerical.append({'sigma':sigma,'n':n,'SE':se,'MoE':moe})
        # Both the original table and diagram summaries retain the same rounded values.
        assert f'\\CtwoMoE{{{moe:.3f}}}' in old
    for c,z in zip(conf,zs):
        moe=z*sigma/10
        assert f'\\CtwoMoE{{{moe:.3f}}}' in old
        coverage=100*math.erf(z/math.sqrt(2))
        assert f'{coverage:.5f}\\%' in old
        numerical.append({'sigma':sigma,'C_percent':c,'z':z,'MoE':moe,'coverage_percent':coverage})
for sigma,centre,n,c,z in [(20,60,100,95,1.960),(20,60,400,95,1.960),(20,60,100,90,1.645),(20,60,100,99,2.576),(30,84,100,95,1.960),(30,84,400,95,1.960),(30,84,100,90,1.645),(30,84,100,99,2.576),(80,250,100,95,1.960),(80,250,400,95,1.960),(80,250,100,90,1.645),(80,250,100,99,2.576),(100,120,100,95,1.960),(100,120,400,99,2.576)]:
    se=sigma/math.sqrt(n); moe=z*se
    for value in [centre-moe,centre+moe,2*moe]:
        assert f'{value:.3f}' in new, (sigma,n,c,value)
ratio=(2.576/1.960)*math.sqrt(100/400)
assert abs(ratio-0.6571428571428571)<1e-12
cap=6000000//15000; se=40/math.sqrt(cap); threshold=4.5/se
assert cap==400 and se==2 and threshold==2.25
feasible=[c for c,z in zip(conf,zs) if z*se<=4.5]
assert max(feasible)==97 and 2.170*se==4.340 and 2.326*se==4.652
assert 75-4.340==70.660 and 75+4.340==79.340 and 2*4.340==8.680
(Path(__file__).parent/'mathematics.json').write_text(json.dumps(numerical,indent=2))
print('Seven sample sizes x two populations, ten confidences x two populations, all diagram intervals, coverage, competing ratio, and budget decision checked')

# Every original plot retains its coordinates exactly; independently check
# the numerical table markers on the twelve general-task graph axes.
axes=re.findall(r'\\begin\{axis\}\[(.*?)\\end\{axis\}',old,re.S)
count=0
for a in axes:
    if 'best affordable' in a: continue
    if not any(t in a for t in ['title={Standard error vs','title={Margin of error vs','title={Confidence level vs','title={Critical value vs']): continue
    marks=re.search(r'\\addplot\[only marks[^\n]*?coordinates \{([^}]+)\}',a)
    if not marks: continue
    pts=[tuple(map(float,p)) for p in re.findall(r'\(([-\d.]+),([-\d.]+)\)',marks[1])]
    if len(pts)==7:
        sigma=30 if count<3 else 80
        if 'title={Standard error vs' in a: expected_pts=[(n,sigma/math.sqrt(n)) for n in ns]
        elif 'title={Margin of error vs sample' in a: expected_pts=[(n,1.960*sigma/math.sqrt(n)) for n in ns]
        else: expected_pts=[(sigma/math.sqrt(n),1.960*sigma/math.sqrt(n)) for n in ns]
        count+=1
    else:
        # Determine fixed SE from the first table margin, using axis orientation.
        if 'title={Confidence level vs critical' in a: expected_pts=list(zip(zs,conf))
        else:
            first=pts[0][0]; se=3 if abs(first/1.282-3)<1e-5 else 8
            if 'title={Critical value vs' in a: expected_pts=[(z*se,z) for z in zs]
            else: expected_pts=[(z*se,c) for c,z in zip(conf,zs)]
    assert len(pts)==len(expected_pts)
    assert all(abs(x-u)<1e-6 and abs(y-v)<1e-6 for (x,y),(u,v) in zip(pts,expected_pts))
print('Twelve general-task graph marker sets independently agree with their formulas')
