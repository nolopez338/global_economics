"""C4-specific checks, intentionally outside the reusable skill library."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import comb
import re, json

work=Path(__file__).resolve().parent
root=work.parents[1]
old=(work/'original.tex').read_text(encoding='utf-8')
new=(root/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex').read_text(encoding='utf-8')
def arg(s,p):
    while s[p].isspace(): p+=1
    assert s[p]=='{'
    p+=1; start=p; depth=1
    while depth:
        if s[p]=='{' and s[p-1]!='\\': depth+=1
        if s[p]=='}' and s[p-1]!='\\': depth-=1
        p+=1
    return s[start:p-1],p
def contents(source,pattern,count):
    out=[]
    for m in re.finditer(pattern,source):
        args=[]; p=m.end()
        for _ in range(count):
            a,p=arg(source,p); args.append(a)
        out.append(args)
    return out
old_cells=[a[-1] for a in contents(old,r'\\PPCell\b',3)+contents(old,r'\\PPShared\b',2)]
new_cells=[a[-1] for a in contents(new,r'\\PPStageCard(?:\[[^\]]+\])?',3)]
def normalize(s):
    # Only paragraph/manual line breaks and adjacent math delimiters may change.
    s=re.sub(r'(\d)\$\\\\\$(?=\d)',r'\1,',s)
    return re.sub(r'\s+','',s.replace('\\\\','').replace('$',''))
before=Counter(map(normalize,old_cells)); after=Counter(map(normalize,new_cells))
assert before==after, {'removed':list((before-after).elements()),'added':list((after-before).elements())}
for macro in ('label','secInicio','QuestionsTasks','SectionProblemLink'):
    pattern=r'\\'+macro+r'(?:\[[^\]]*\])*(?:\{[^{}]*\})?'
    assert Counter(re.findall(pattern,old))==Counter(re.findall(pattern,new)),macro

def frac(s):
    m=re.fullmatch(r'\\frac\{(-?\d+)\}\{(\d+)\}',s)
    return F(int(m[1]),int(m[2])) if m else F(s)
models=[(4,F(2,5),[(-20,20),(-40,40)],[2]),
        (3,F(1,10),[(100,-40),(60,-25)],[1,2,3]),
        (4,F(2,5),[(-40,30),(-20,50)],[0,1,2]),
        (4,F(1,2),[(-40,35),(100,-30)],[1,2,3]),
        (4,F(1,4),[(-30,30),(-60,30)],[1]),
        (3,F(3,5),[(-100,100),(-100,200)],[2,3]),
        (5,F(9,25),[(-80,36),(-20,48),(-100,100)],[2,3,4]),
        (4,F(1,2),[(-70,40),(-30,55),(-150,75)],[0,1])]
numeric_cells=[s for s in old_cells if r'\approx\HLProbability' in s]
numeric_initials=[s for s in old_cells if 'Expected net ' in s or 'Expected break-even.' in s]
prob_index=mean_index=0; results=[]
for n,p,alternatives,requested in models:
    q=[F(comb(n,k))*p**k*(1-p)**(n-k) for k in range(n+1)]
    assert sum(q)==1
    probs=[sum(q[k] for k in requested)]+[sum(q[k] for k in range(n+1) if a+b*k<0) for a,b in alternatives]
    for value in probs:
        s=numeric_cells[prob_index]; prob_index+=1
        p0=s.index(r'\HLProbability')+len(r'\HLProbability'); exact,_=arg(s,p0)
        decimal=re.search(r'\\approx\\HLProbability\{([\d.]+)\}',s)[1]
        assert frac(exact)==value,(value,exact)
        assert f'{float(value):.4f}'==decimal,(value,decimal)
    values=[]
    for a,b in alternatives:
        mean=a+b*n*p; root=-F(a,b*n)
        assert 0<root<1
        assert a+b*n*root==0
        assert sum((a+b*k)*q[k] for k in range(n+1))==mean
        s=numeric_initials[mean_index]; mean_index+=1
        p0=s.index(r'\ExpectedValue')+len(r'\ExpectedValue'); exact,_=arg(s,p0)
        assert frac(exact)==mean,(mean,exact)
        # Piecewise CDF identity, including jumps, tails and degenerate p.
        for trialp in (F(0),p,F(1)):
            mass=[F(comb(n,k))*trialp**k*(1-trialp)**(n-k) for k in range(n+1)]
            for t in sorted(set([F(a+b*k) for k in range(n+1)]+[F(a+b*k)+F(1,2) for k in range(n+1)]+[F(min(a,a+b*n)-1),F(max(a,a+b*n)+1)])):
                direct=sum(mass[k] for k in range(n+1) if a+b*k<=t)
                cutoff=(t-a)/b
                via=sum(mass[k] for k in range(n+1) if (k<=cutoff if b>0 else k>=cutoff))
                assert direct==via
        values.append({'a':a,'b':b,'mean':str(mean),'root':str(root),'payoffs':[a+b*k for k in range(n+1)]})
    results.append({'n':n,'p0':str(p),'probabilities':list(map(str,probs)),'alternatives':values})
(work/'content-audit.json').write_text(json.dumps({'preserved_cells':len(old_cells),'preserved_navigation':True,'models':results},indent=2),encoding='utf-8')
print(f'Preserved {len(old_cells)} complete card contents and all labels/navigation; checked {len(models)} models, {prob_index} exact/rounded probabilities and {mean_index} expectations/roots.')

import sys
if '--pdf' in sys.argv:
    from pypdf import PdfReader
    reports=[]
    for folder,name in [('enabled','G10_T2_L1_C4_practice_activity'),('disabled','disabled')]:
        pdf=PdfReader(work/folder/(name+'.pdf'))
        aux=(work/folder/(name+'.aux')).read_text(encoding='utf-8')
        expected={}
        for label in re.findall(r'\\label\{([^}]+)\}',new):
            marker='\\newlabel{'+label+'}'
            fields,_=arg(aux,aux.index(marker)+len(marker))
            parts=[]; p=0
            while p<len(fields):
                part,p=arg(fields,p); parts.append(part)
            expected[label]=(int(parts[1]),parts[3])
        destinations=pdf.named_destinations
        for label,(page,destination) in expected.items():
            assert destination in destinations,(label,destination)
            assert pdf.get_destination_page_number(destinations[destination])+1==page,(label,page)
        checked=0
        for page in pdf.pages:
            for ref in page.get('/Annots',[]):
                annotation=ref.get_object()
                target=annotation.get('/Dest')
                action=annotation.get('/A')
                if action and action.get('/S')=='/GoTo': target=action.get('/D')
                if target is not None:
                    assert str(target) in destinations,str(target)
                    checked+=1
        reports.append({'variant':folder,'pages':len(pdf.pages),'source_labels_checked':len(expected),'internal_links_checked':checked,
                        'diagram_destinations':{label:page for label,(page,_) in expected.items() if label.startswith('diag:')}})
    (work/'navigation-audit.json').write_text(json.dumps(reports,indent=2),encoding='utf-8')
    print(json.dumps(reports,ensure_ascii=True))
