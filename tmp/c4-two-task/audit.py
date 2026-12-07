"""Task-specific C4 source and numerical audit; not a reusable validator."""
from pathlib import Path
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
import re, json, subprocess
getcontext().prec=45
root=Path(__file__).resolve().parents[2]
folder=root/'book/grade11/term_2/1-practice_activities'
s=(folder/'G11_T2_L1_C4_practice.tex').read_text(encoding='utf-8')
m=(folder/'G11_T2_L1_C4_decision_maps.tex').read_text(encoding='utf-8')
def unwrap(t):
    old=None
    while old!=t:
        old=t;t=re.sub(r'\\(?:HL\w+|GTenHL\w+|C[NMPSCEZBWAJK T])\{([^{}]*)\}',r'\1',t)
    return t.replace('$','').replace(r'\,','').replace(r'\%','%')
def check(actual,expected,tolerance=D('0.000051')):
    assert abs(D(actual)-expected)<=tolerance,(actual,str(expected))
def rows_after(label):
    chunk=s[s.index('\\label{'+label+'}'):]
    return re.findall(r'\\midrule\n(.*?)\\bottomrule',chunk,flags=re.S)
specs=[('sol:c4-1-a',[64,100,144,196,256],[410]*5,[('95',D('1.96'))],80,4000,400000,10),
       ('sol:c4-2-a',[36,64,100,144,196],[74]*5,[('95',D('1.96'))],12,2,250,2),
       ('sol:c4-3-a',[81,144,225,324,441],[120]*5,[('90',D('1.645')),('95',D('1.96'))],27,2,350,4),
       ('sol:c4-advanced-1',[64,144,196,256],[72,74,75,73],[('95',D('1.96')),('99',D('2.576'))],12,2,250,2),
       ('sol:c4-advanced-2',[60,64,100],[410]*3,None,80,4000,400000,10)]
summary=[];total=0
for label,ns,means,levels,sigma,a,b,e0 in specs:
    tables=rows_after(label)
    interval=[unwrap(x).split('&') for x in tables[0].split('\\\\') if '&' in x]
    cost=[unwrap(x).split('&') for x in tables[1].split('\\\\') if '&' in x]
    offers=[(n,mean,C,z) for C,z in levels for n,mean in zip(ns,means)] if levels else [(60,410,'95',D('1.96')),(64,410,'95',D('1.96')),(100,410,'99',D('2.576'))]
    assert len(interval)==len(cost)==len(offers),(label,len(interval),len(cost),len(offers))
    calculated=[]
    for row,cr,(n,mean,C,z) in zip(interval,cost,offers):
        E=z*D(sigma)/D(n).sqrt();L=D(mean)-E;U=D(mean)+E;P=D(b)*((E/D(e0)).exp()-1);T=D(a*n)+P
        assert int(row[1])==n and row[2].strip()==C+'%'
        check(row[3].strip(),E)
        bounds=re.findall(r'-?\d+(?:\.\d+)?',row[4]);check(bounds[0],L);check(bounds[1],U)
        for actual,expected in zip(cr[1:],[D(a*n),P,T]):check(actual.strip(),expected,D('.005001'))
        calculated.append((T,n,C));total+=1
    best=sorted(calculated)[0];summary.append({'label':label,'offers':len(offers),'cheapest_n':best[1],'confidence':best[2],'total':str(best[0].quantize(D('.01'),rounding=ROUND_HALF_UP))})

sample_data=[('sol:c4-1-c',[(100,'1.645','396.84','423.16'),(100,'1.96','396.28','423.72'),(400,'1.645','400.13','419.87'),(400,'1.96','401.18','418.82')]),
 ('sol:c4-2-c',[(36,'1.645','70.71','77.29'),(36,'1.96','70.57','77.43'),(144,'1.645','71.12125','76.87875'),(144,'1.96','71.55','76.45')]),
 ('sol:c4-3-c',[(81,'1.645','115.065','124.935'),(81,'1.96','114.61','125.39'),(324,'1.645','115.8875','124.1125'),(324,'1.96','116.08','123.92')]),
 ('sol:c4-advanced-1-b',[(64,'1.96','69.06','74.94'),(144,'1.96','72.04','75.96'),(196,'1.645','73.32','76.68'),(256,'2.576','71.53','74.47')]),
 ('sol:c4-advanced-2-b',[(60,'1.96','390','430'),(64,'1.96','392','428'),(400,'2.576','397','423')])]
sample_count=0
for label,data in sample_data:
    table=rows_after(label)[0];rows=[x.split('&') for x in table.split('\\\\') if '&' in x]
    assert len(rows)==len(data)
    for row,(n,z,L,U) in zip(rows,data):
        E=(D(U)-D(L))/2;sd=E*D(n).sqrt()/D(z);W=D(U)-D(L)
        check(unwrap(row[1]).strip(),E)
        shown=re.findall(r'\\HLSampleSD\{([\d.]+)\}',row[2])[-1];check(shown,sd)
        check(unwrap(row[3]).strip(),W);sample_count+=1
    if label.endswith('advanced-2-b'):
        bounds=rows_after(label)[1];rr=[x.split('&') for x in bounds.split('\\\\') if '&' in x]
        for row,(n,z,L,U) in zip(rr,data):
            E=(D(U)-D(L))/2
            expected=[E-D('.5'),E+D('.5'),(E-D('.5'))*D(n).sqrt()/D(z),(E+D('.5'))*D(n).sqrt()/D(z),2*E-1,2*E+1]
            actual=re.findall(r'-?\d+(?:\.\d+)?',unwrap('&'.join(row[1:])))
            for x,y in zip(actual,expected):check(x,y)

# Each problem's navigation contains exactly two C4 tasks and two solution targets.
entries=re.findall(r'\\QuestionsTasks\[([^]]+)\]\{(.*?)\n\\(?:Courier|Warehouse|Freight|Advanced)',s,flags=re.S)
assert len(entries)==5
for _,entry in entries:
    targets=re.findall(r'\{4\}/\{([^}]+)\}',entry)
    assert len(targets)==2,entry
    for label in targets:assert s.count('\\label{'+label+'}')==1,label
assert len(re.findall(r'\\subsubsection\*\{C4 -- Task [12]:',s))==10
assert len(re.findall(r'\\section\{',s))==4
for text in [s,m]:
    assert not re.search(r'(?i)screen|eligib|histor|inverse|ceil|stage [123]|required sample|minimum sample',text)
    assert not re.search(r'\\HLObservationCount\{n\}\s*=\s*\\(?:left|frac)',text)
assert len(re.findall(r'\\PPDeclareFamily',m))==2
mapnames=re.findall(r'\\newcommand\{\\(Cfour\w+)\}',m)
assert len(mapnames)==14
for name in mapnames:assert len(re.findall(r'\\'+name+r'\b',s))==1,name
original=(Path(__file__).parent/'original.tex').read_text(encoding='utf-8')
criterion=lambda t:re.search(r'\\item\[\\textbf\{C4\}\] (.*)',t).group(1)
assert criterion(s)==criterion(original)
report={'cost_rows_checked':total,'sample_rows_checked':sample_count,'problems':5,'tasks_per_problem':2,'worked_solutions':10,'diagram_families':2,'maps':len(mapnames),'cost_decisions':summary,'rounding_bounds':'passed'}
(Path(__file__).parent/'source-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
