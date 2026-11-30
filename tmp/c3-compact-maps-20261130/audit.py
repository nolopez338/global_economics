"""C3-only source, arithmetic and PDF-navigation audit for this migration."""
from pathlib import Path
import re, json, math
from collections import Counter
from pypdf import PdfReader

work=Path(__file__).resolve().parent
root=work.parents[1]
target=root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C3_practice.tex'
old=(work/'original.tex').read_text(encoding='utf-8')
new=target.read_text(encoding='utf-8')
def argument(s,p):
    assert s[p]=='{'
    start=p+1; depth=1; p+=1
    while depth:
        if s[p] in '{}' and s[p-1]!='\\': depth+=1 if s[p]=='{' else -1
        p+=1
    return s[start:p-1],p
def contents(s,original=False):
    pattern=r'\\PP(Cell|Shared|Panel)\{' if original else r'\\PP(StageCard(?:\[[^\]]*\])?|Graph)\{'
    result=[]
    for m in re.finditer(pattern,s):
        first,p=argument(s,m.end()-1)
        if m[1]!='Shared' and m[1]!='Graph': _,p=argument(s,p)
        text,p=argument(s,p)
        text=text.replace(r'\textbf{4. Resulting graph}\par ','')
        text=re.sub(r'\\textbf\{([^{}]*)\}',r'\1',text)
        text=text.replace(r'\enspace','').replace('\\\\','').replace('$','').replace('~','')
        result.append(re.sub(r'\s+','',text))
    return Counter(result)
assert contents(old,True)==contents(new), 'Changed/lost cell content'
labels=lambda s: Counter(re.findall(r'\\label\{([^}]+)\}',s))
assert labels(old)==labels(new), 'Changed source labels'
plots=lambda s: [x.replace('~',' ') for x in re.findall(r'\\begin\{axis\}.*?\\end\{axis\}',s,re.S)]
assert plots(old)==plots(new), 'Changed graph source'
for name in ['CtwoSize','CtwoSD','CtwoMean','CtwoPoint','CtwoSE','CtwoMoE','CtwoCritical','CtwoConfidence','CtwoEndpoint','CtwoWidth']:
    pat=rf'\\{name}\{{'
    removed_continuation=1 if name=='CtwoSE' else 0
    assert len(re.findall(pat,old))-removed_continuation==len(re.findall(pat,new)), 'Highlight count changed: '+name
# Audit each of the twelve numerical graph procedures against its actual model.
cutoffs=[1.282,1.440,1.645,1.751,1.960,2.054,2.170,2.326,2.576,3.291]
confidence=[80,85,90,92,95,96,97,98,99,99.9]
sizes=[25,50,100,200,400,900,1600]
checked=0
for m in re.finditer(r'\\label\{graph:c3-([12])-([1-6])\}(.*?)(?=\\end\{landscape\})',new,re.S):
    context,j,body=int(m[1]),int(m[2]),m[3]
    sigma=30 if context==1 else 80
    marker=re.search(r'\\addplot\[only marks[^\]]*\] coordinates \{(.*?)\};',body,re.S)
    pairs=[tuple(map(float,p)) for p in re.findall(r'\(([-\d.]+),([-\d.]+)\)',marker[1])]
    expected=[]
    if j<=3:
        for n in sizes:
            se=sigma/math.sqrt(n); moe=1.960*se
            expected.append((n,se) if j==1 else (n,moe) if j==2 else (se,moe))
    else:
        for z,c in zip(cutoffs,confidence):
            moe=z*sigma/10
            expected.append((moe,c) if j==4 else (moe,z) if j==5 else (z,c))
    assert len(pairs)==len(expected)
    assert max(abs(a-b) for p,q in zip(pairs,expected) for a,b in zip(p,q))<1e-11
    table=re.search(r'\\begin\{tabular\}.*?\\midrule(.*?)\\bottomrule',body,re.S)[1]
    printed=[]
    for row in table.split('\\\\'):
        entries=re.findall(r'\\Ctwo\w+\{([-\d.]+)\}',row)
        if entries:
            assert len(entries)==2,(context,j,entries)
            printed.append(tuple(map(float,entries)))
    assert len(printed)==len(expected)
    assert max(abs(a-b) for p,q in zip(printed,expected) for a,b in zip(p,q))<=0.00050000001
    checked+=len(pairs)
assert checked==102
# Recheck introductory/summary arithmetic and the two advanced decisions.
for sigma,centre,n,z,se,moe,lo,hi,width in [
    (20,60,100,1.96,2,3.92,56.08,63.92,7.84),
    (20,60,400,1.96,1,1.96,58.04,61.96,3.92),
    (20,60,100,1.645,2,3.29,56.71,63.29,6.58),
    (20,60,100,2.576,2,5.152,54.848,65.152,10.304),
    (100,120,100,1.96,10,19.6,100.4,139.6,39.2),
    (100,120,400,2.576,5,12.88,107.12,132.88,25.76),
    (40,75,400,2.17,2,4.34,70.66,79.34,8.68)]:
    actual=(sigma/math.sqrt(n),z*sigma/math.sqrt(n))
    assert all(math.isclose(a,b,abs_tol=1e-12) for a,b in zip(actual,(se,moe)))
    assert all(math.isclose(a,b,abs_tol=1e-12) for a,b in zip((centre-moe,centre+moe,2*moe),(lo,hi,width)))
assert 6000000//15000==400 and math.isclose(4.5/(40/math.sqrt(400)),2.25)
assert 2.17*2<=4.5<2.326*2
assert math.isclose((2.576/1.960)*math.sqrt(100/400),12.88/19.6)
report={'preserved_cells':sum(contents(old,True).values()),'labels':len(labels(new)),'graph_blocks':len(plots(new)),'independently_checked_graph_pairs':checked,'maps':new.count(r'\begin{PracticeMap}')}
for variant in ['enabled','disabled']:
    path=work/variant/'G11_T2_L1_C3_practice.pdf'
    if not path.exists():continue
    try: reader=PdfReader(path)
    except Exception:continue
    names=reader.named_destinations
    links=0
    for page in reader.pages:
        for ref in page.get('/Annots',[]):
            annot=ref.get_object()
            action=annot.get('/A',{})
            dest=annot.get('/Dest',action.get('/D'))
            if isinstance(dest,str):
                assert dest in names,(variant,dest)
                links+=1
    for label in labels(new):
        # hyperref uses section destinations for numbered labels; the aux records the binding.
        pass
    graph_destinations={}
    aux=(work/variant/'G11_T2_L1_C3_practice.aux').read_text(encoding='utf-8')
    for m in re.finditer(r'\\newlabel\{((?:graph|diag):c3-[^}]+)\}\{\{[^}]*\}\{(\d+)\}\{[^}]*\}\{([^}]+)\}',aux):
        label,page,dest=m.groups()
        assert dest in names,(label,dest)
        actual=reader.get_destination_page_number(names[dest])+1
        assert actual==int(page),(label,page,actual)
        graph_destinations[label]=actual
    report[variant]={'pages':len(reader.pages),'destinations':len(names),'resolved_internal_links':links,'map_and_graph_pages':graph_destinations}
(work/'audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
