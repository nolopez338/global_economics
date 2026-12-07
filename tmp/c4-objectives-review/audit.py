"""Task-specific invariants, numerical values and five-stage dependency audit."""
from pathlib import Path
from decimal import Decimal as D, getcontext
import re,json
getcontext().prec=45
here=Path(__file__).resolve().parent
root=here.parents[1]
folder=root/'book/grade11/term_2/1-practice_activities'
s=(folder/'G11_T2_L1_C4_practice.tex').read_text(encoding='utf-8')
m=(folder/'G11_T2_L1_C4_decision_maps.tex').read_text(encoding='utf-8')
before=(here/'before-practice.tex').read_text(encoding='utf-8')
def check(v,expected,tol=D('.000051')):assert abs(D(v)-expected)<=tol,(v,str(expected))
def unwrap(t):
    old=None
    while old!=t:
        old=t;t=re.sub(r'\\(?:HL\w+|GTenHL\w+|C[NMPSCEZBAJKT])\{([^{}]*)\}',r'\1',t)
    return t.replace('$','').replace(r'\,','').replace(r'\%','%')
def tables(label):
    text=s[s.index('\\label{'+label+'}'):]
    return re.findall(r'\\midrule\n(.*?)\\bottomrule',text,re.S)
costspecs=[('sol:c4-1-a',[64,100,144,196,256],[410]*5,[(95,'1.96')],80,4000,400000,10,196),
('sol:c4-2-a',[36,64,100,144,196],[74]*5,[(95,'1.96')],12,2,250,2,144),
('sol:c4-3-a',[81,144,225,324,441],[120]*5,[(90,'1.645'),(95,'1.96')],27,2,350,4,144),
('sol:c4-advanced-1',[64,144,196,256],[72,74,75,73],[(95,'1.96'),(99,'2.576')],12,2,250,2,144),
('sol:c4-advanced-2',[60,64,100],[410]*3,None,80,4000,400000,10,64)]
costcount=0;winners=[]
for label,ns,means,levels,sigma,a,b,e0,bestn in costspecs:
    tab=tables(label)
    rows=lambda txt:[unwrap(x).split('&') for x in txt.split('\\\\') if '&' in x]
    intervals,costs=rows(tab[0]),rows(tab[1])
    offers=[(n,mean,conf,D(z)) for conf,z in levels for n,mean in zip(ns,means)] if levels else [(60,410,95,D('1.96')),(64,410,95,D('1.96')),(100,410,99,D('2.576'))]
    assert len(intervals)==len(costs)==len(offers)
    results=[]
    for ir,cr,(n,mean,conf,z) in zip(intervals,costs,offers):
        moe=z*D(sigma)/D(n).sqrt();penalty=D(b)*((moe/D(e0)).exp()-1);total=D(a*n)+penalty
        check(ir[3].strip(),moe)
        endpoints=re.findall(r'-?\d+(?:\.\d+)?',ir[4])
        check(endpoints[0],D(mean)-moe);check(endpoints[1],D(mean)+moe)
        assert int(ir[1])==n and ir[2].strip()==str(conf)+'%'
        for v,ex in zip(cr[1:],[D(a*n),penalty,total]):check(v.strip(),ex,D('.005001'))
        results.append((total,n,conf));costcount+=1
    result=min(results);assert result[1]==bestn
    winners.append({'label':label,'n':result[1],'confidence':result[2],'total':str(result[0])})
samples=[('sol:c4-1-c',[(100,'1.645','396.84','423.16'),(100,'1.96','396.28','423.72'),(400,'1.645','400.13','419.87'),(400,'1.96','401.18','418.82')],2,1),
('sol:c4-2-c',[(36,'1.645','70.71','77.29'),(36,'1.96','70.57','77.43'),(144,'1.645','71.12125','76.87875'),(144,'1.96','71.55','76.45')],2,1),
('sol:c4-3-c',[(81,'1.645','115.065','124.935'),(81,'1.96','114.61','125.39'),(324,'1.645','115.8875','124.1125'),(324,'1.96','116.08','123.92')],2,1),
('sol:c4-advanced-1-b',[(64,'1.96','69.06','74.94'),(144,'1.96','72.04','75.96'),(196,'1.645','73.32','76.68'),(256,'2.576','71.53','74.47')],2,0),
('sol:c4-advanced-2-b',[(60,'1.96','390','430'),(64,'1.96','392','428'),(400,'2.576','397','423')],2,0)]
samplecount=0
for label,data,si,mi in samples:
    rr=[x.split('&') for x in tables(label)[0].split('\\\\') if '&' in x]
    assert len(rr)==len(data)
    values=[]
    for row,(n,z,L,U) in zip(rr,data):
        moe=(D(U)-D(L))/2;sd=moe*D(n).sqrt()/D(z)
        check(unwrap(row[1]).strip(),moe)
        shown=re.findall(r'\\HLSampleSD\{([\d.]+)\}',row[2])[-1];check(shown,sd)
        values.append((moe,sd));samplecount+=1
    assert max(range(len(data)),key=lambda i:values[i][0])==mi
    assert max(range(len(data)),key=lambda i:values[i][1])==si
    if 'advanced-2' in label:
        bounds=[x.split('&') for x in tables(label)[1].split('\\\\') if '&' in x]
        for row,(n,z,L,U) in zip(bounds,data):
            moe=(D(U)-D(L))/2
            expected=[moe-D('.5'),moe+D('.5'),(moe-D('.5'))*D(n).sqrt()/D(z),(moe+D('.5'))*D(n).sqrt()/D(z)]
            actual=re.findall(r'-?\d+(?:\.\d+)?',unwrap('&'.join(row[1:])))
            assert len(actual)==len(expected)
            for v,ex in zip(actual,expected):check(v,ex)
        assert values[2][1]-D('.5')*D(400).sqrt()/D('2.576')>max(values[i][1]+D('.5')*D(data[i][0]).sqrt()/D(data[i][1]) for i in (0,1))
        assert values[0][0]-D('.5')>max(values[i][0]+D('.5') for i in (1,2))
# Stable navigation, unchanged criteria and all supplied prompt data.
labels=lambda text:set(re.findall(r'\\label\{([^}]+)\}',text))
assert labels(s)==labels(before)
criterion=lambda text:re.search(r'\\item\[\\textbf\{C4\}\] (.*)',text).group(1)
assert criterion(s)==criterion(before)
for name in ('CourierTaskA','CourierTaskC','WarehouseTaskA','WarehouseTaskC','FreightTaskA','FreightTaskC','AdvancedOneTaskA','AdvancedOneTaskB','AdvancedTwoTaskA','AdvancedTwoTaskB'):
    def givens(text):
        block=text.split('\\newcommand{\\'+name+'}')[1].split('\\newcommand')[0]
        return re.findall(r'\\(?:CN|CM|CP|CC|CZ|CK|CJ|CE|CB|CA)\{([0-9][^{}]*)\}',block)
    assert givens(s)==givens(before),(name,givens(s),givens(before))
assert not re.search(r'\\(?:CE|HLMarginOfError)\{E(?:_0)?\}',s+m)
assert not re.search(r'\\(?:CK|GTenHLSecond)\{A\}',s+m)
assert 'HLIntervalWidth' not in s+m
headings=[['Extract information on study and cost inputs','Collection cost','Standard error and margin','Uncertainty penalty','Combine costs and compare'],['Extract relevant information','Obtain the Margin of Error','Estimate the sample SD','Find largest SD','Find largest Margin of Error']]
for family,wanted in zip(('c4cost','c4sample'),headings):
    familybody=m.split('\\PPDeclareFamily{'+family+'}')[1].split('\\newcommand')[0].split('\\PPDeclareFamily')[0]
    assert re.findall(r'\\PPStage\{[^}]+\}\{([^}]+)\}',familybody)==wanted
for renderer,edges in [('Cost',[('inputs','collection'),('inputs','uncertainty'),('uncertainty','penalty'),('collection','total'),('penalty','total')]),('Sample',[('inputs','margin'),('inputs','sample'),('margin','sample'),('sample','smax'),('margin','moemax')])]:
    body=m.split('\\newcommand{\\Cfour'+renderer+'Map}')[1].split('\\newcommand')[0]
    assert len(re.findall(r'\\PPStageCard',body))==5
    found=re.findall(r'\\PP(?:Connect|Route)(?:\[[^]]*\])?\{([^}]+)\}\{([^}]+)\}',body)
    assert set(found)==set(edges) and len(found)==5,(renderer,found)
assert m.count('\\begin{itemize}')==7
for suffix in ('Cost','Sample'):
    names=re.findall(r'\\newcommand\{\\(Cfour\w+'+suffix+r')\}',m)
    assert len(names)==7
    for name in names:assert len(re.findall(r'\\'+name+r'\b',s))==1,name
report={'cost_rows':costcount,'sample_rows':samplecount,'maps':14,'stages_per_map':5,'endpoint_robustness':'passed','given_inputs':'unchanged','navigation_labels':'unchanged','cost_winners':winners}
(here/'numerical-source-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
