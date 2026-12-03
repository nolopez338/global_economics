from pathlib import Path
import math,re,json,hashlib
base=Path(__file__).parent
source=Path('book/grade11/term_2/3-slides/G11_T2_L1_C4_slides.tex')
s=source.read_text(encoding='utf-8')
assert r'\input{' not in s and r'\includegraphics' not in s
assert r'\exp' not in s
assert '{E}' not in s and '{E_0}' not in s
assert len(re.findall(r'\\newcommand\{\\LegendRow[A-P]\}',s))==16
assert s.count('label=Recap')==1
assert r'\GTenHighlightstrue' in s
assert 'fill opacity=0.20' in s
offers=[]
for n in (36,100,144,196):
    m=1.96*24/math.sqrt(n)
    offers.append(dict(n=n,margin=m,interval=[96-m,96+m],collection=3*n,penalty=400*(math.e**(m/4)-1),total=3*n+400*(math.e**(m/4)-1)))
assert min(offers,key=lambda x:x['total'])['n']==144
studies=[]
for id,l,u,n,z in [('A',89.42,102.58,36,1.645),('B',91.14,104.86,36,1.96),('C',88.2425,99.7575,144,1.645),('D',92.1,101.9,144,1.96)]:
    studies.append(dict(id=id,margin=(u-l)/2,sd=(u-l)/2*math.sqrt(n)/z,width=u-l))
assert max(studies,key=lambda x:x['sd'])['id']=='C'
assert max(studies,key=lambda x:x['width'])['id']=='B'
checks={}
for v in ['portable','disabled','grayscale']:
    p=base/v/'build'
    log=(p/'lesson.log').read_text(errors='replace')
    errors=re.findall(r'Overfull[^\n]*|Missing character[^\n]*|Undefined control sequence[^\n]*|LaTeX Warning:[^\n]*|Package rerunfilecheck Warning:[^\n]*',log)
    assert not errors,(v,errors)
    nav=(p/'lesson.nav').read_text()
    ranges=re.findall(r'\\beamer@framepages\s*\{(\d+)\}\{(\d+)\}',nav)
    assert len(ranges)==28 and ranges[-1]==('54','54'),(v,ranges)
    assert re.search(r'\\inserttotalframenumber\s*\{28\}',nav)
    checks[v]={'frames':28,'pages':54,'warnings':errors}
report=dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),offers=offers,studies=studies,checks=checks,
processes={'Task1':['Model','Interval','AllIntervals','CostStep','AllCosts','Choose'],'Task2':['Recover','StudyA','AllStudies','Compare']},
legend={'rows':16,'teaching_frames':4,'recap_frames':1})
(base/'validation.json').write_text(json.dumps(report,indent=2))
print('Validated standalone source, complete legend, mathematics, clean logs, and settled 28-frame / 54-page totals for all variants.')
