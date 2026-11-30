"""Task-specific preservation and arithmetic audit for the C4 map migration."""
from pathlib import Path
import re, json, math, hashlib
base=Path(__file__).resolve().parent
root=base.parents[1]
old=(base/'original.tex').read_text(encoding='utf-8')
new=(root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex').read_text(encoding='utf-8')

def curly(s,p):
    depth=1;e=p+1
    while depth:
        if s[e]=='{' and s[e-1]!='\\':depth+=1
        if s[e]=='}' and s[e-1]!='\\':depth-=1
        e+=1
    return s[p+1:e-1],e

def questions(s):
    return [curly(s,s.index('{',m.end()))[0] for m in re.finditer(r'\\QuestionsTasks',s)]
assert questions(old)==questions(new),'A task/point allocation changed'
labels=lambda s:re.findall(r'\\label\{([^}]+)\}',s)
assert set(labels(old))<=set(labels(new))
assert len(labels(new))==len(set(labels(new)))
nav=lambda s:re.findall(r'\\secInicio[^\n]*',s)
assert nav(old)==nav(new)

panels=list(re.finditer(r'\\begin\{PracticeProcedure\}.*?\\end\{PracticeProcedure\}',old,re.S))
maps=list(re.finditer(r'\\begin\{PracticeMap\}.*?\\end\{PracticeMap\}',new,re.S))
assert len(panels)==48 and len(maps)==24
for i,m in enumerate(maps):
    source=panels[2*i][0]+panels[2*i+1][0]
    data=[]
    for cm in re.finditer(r'\\PPCell',source):
        p=cm.end()
        for _ in range(3):v,p=curly(source,p)
        data.append(v)
    # Every original mathematical statement and semantic role/value remains;
    # repeated shared inputs can occur once instead of once per case.
    for expr in set(re.findall(r'\$([^$]+)\$','\n'.join(data))):
        assert '$'+expr+'$' in m[0],(i+1,expr)
    for expr in set(re.findall(r'\\HL\w+\{[^{}]*\}','\n'.join(data))):
        assert expr in m[0],(i+1,expr)

# Original forward grids, independent of the display calculations.
forward=[(410,80,[64,256],[1.96,2.576]),(74,12,[36,144],[1.96,2.576]),(120,27,[81,324],[1.645,1.96])]
answers=[]
for mean,sd,counts,zs in forward:
    for n in counts:
        for z in zs:
            se=sd/math.sqrt(n);e=z*se
            answers.append(dict(mean=mean,sd=sd,n=n,z=z,SE=se,E=e,L=mean-e,U=mean+e,W=2*e))
# Independent inverse reports: supplied limits, cutoff, known SD or count,
# expected center, expected recovered count/SD.
reports=[
 (390.4,429.6,1.96,'n',80,410,64),(404.392,445.608,2.576,'n',80,425,100),
 (416.84,443.16,1.645,'sd',100,430,80),(405.2,424.8,1.96,'sd',144,415,60),
 (68.848,79.152,2.576,'n',12,74,36),(75.5325,80.4675,1.645,'n',15,78,100),
 (69.06,74.94,1.96,'sd',64,72,12),(76.136,83.864,2.576,'sd',144,80,18),
 (115.065,124.935,1.645,'n',27,120,81),(121.1,130.9,1.96,'n',30,126,144),
 (117.065,126.935,1.645,'sd',64,122,24),(124.848,135.152,2.576,'sd',256,130,32),
 (56.08,63.92,1.96,'n',16,60,64),(57.06,62.94,1.96,'sd',64,60,12),
 (48.355,51.645,1.645,'sd',100,50,10),(48.355,51.645,1.645,'n',10,50,100)]
for lo,hi,z,kind,known,mean,expected in reports:
    e=(hi-lo)/2
    assert math.isclose((lo+hi)/2,mean,abs_tol=1e-10)
    recovered=(z*known/e)**2 if kind=='n' else e*math.sqrt(known)/z
    assert math.isclose(recovered,expected,abs_tol=1e-9)
    n=expected if kind=='n' else known; sd=known if kind=='n' else expected
    assert math.isclose(mean-z*sd/math.sqrt(n),lo,abs_tol=1e-10)
    assert math.isclose(mean+z*sd/math.sqrt(n),hi,abs_tol=1e-10)
rounding=[(50,10,100,1.645,[48,52]),(50,10,64,1.645,[48,52]),(50.05,10,100,1.645,[48,52]),(410,80,60,1.96,[390,430]),(410,80,64,1.96,[390,430]),(410.05,80,64,1.96,[390,430])]
for mean,sd,n,z,expected in rounding:
    e=z*sd/math.sqrt(n)
    assert [math.floor(mean-e+.5),math.floor(mean+e+.5)]==expected
assert math.isclose((1.645*10/2)**2,67.650625)
assert math.isclose((1.96*80/20)**2,61.4656)
assert math.isclose(2*2.576*12/8,7.728)
# Audit the new graphical representations against independently computed
# confidence bounds and the common response scale used by each context.
expected_plots=[(420,50,100,1.96,405,435)]
for mean,sd,counts,zs in forward:
    xmin,xmax=({410:(380,440),74:(68,80),120:(113,127)})[mean]
    for n in counts:
        for z in zs:expected_plots.append((mean,sd,n,z,xmin,xmax))
plots=re.findall(r'\\begin\{tikzpicture\}\[x=\\linewidth/11\.5,y=1mm\](.*?)\\end\{tikzpicture\}',new,re.S)
assert len(plots)==len(expected_plots)==13
for plot,(mean,sd,n,z,xmin,xmax) in zip(plots,expected_plots):
    segment=re.search(r'\\draw\[black!75,line width=\.65pt\] \(([^,]+),7\)--\(([^,]+),7\)',plot)
    e=z*sd/math.sqrt(n)
    actual=[float(segment[1]),float(segment[2])]
    expected=[9.2*(v-xmin)/(xmax-xmin) for v in [mean-e,mean+e]]
    assert all(math.isclose(a,b,abs_tol=1e-12) for a,b in zip(actual,expected))
support=root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_procedure_diagrams.tex'
canonical=root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex'
assert support.read_bytes()==canonical.read_bytes()
print('PASS: 24 maps preserve every original mathematical statement and highlight role/value; all task bodies, allocations, navigation and original labels unchanged.')
print('PASS: 12 forward cases, 16 inverse/reverse checks, six rounded candidates and advanced width comparison independently recomputed.')
print('PASS: all 13 interval-plot endpoint coordinates agree with the formulas and shared response scales.')
(base/'source-audit.json').write_text(json.dumps(dict(maps=24,question_blocks=len(questions(old)),old_labels=len(labels(old)),new_labels=len(labels(new)),forward=answers,inverse_reports=16,rounded_candidates=6,support_sha256=hashlib.sha256(support.read_bytes()).hexdigest()),indent=2))
