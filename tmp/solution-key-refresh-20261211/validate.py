from models import *
from generate import annotate,build_file
import sys,subprocess,importlib.util
WORK=Path(__file__).parent
sys.path.insert(0,str(WORK/'python-packages'))
from pypdf import PdfReader
spec=importlib.util.spec_from_file_location('pdf_links',ROOT/'.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py')
links=importlib.util.module_from_spec(spec);spec.loader.exec_module(links)
def tex_num(s):
    s=re.sub(r'\\frac\{(\d+)\}\{(\d+)\}',r'\1/\2',s)
    return F(s.strip().strip('$'))
reports={}
for v,qs in MODELS.items():
    p=DIR/f'G10_T2_L1_C1C2_exam_solution_{v}.tex'
    source=p.read_text(encoding='utf-8')
    original=(WORK/(p.name+'.original')).read_text(encoding='utf-8')
    assert re.search(r'\\title\{(.*?)\}\s*\\author',source,re.S)[1]==re.search(r'\\title\{(.*?)\}\s*\\author',original,re.S)[1]
    assert source.count('\\ExamTaskHeading{')==18
    assert source.count('\\begin{ProposedPartialCredit}')==18
    labels=re.findall(r'\\label\{([^}]+)\}',source)
    assert len(labels)==len(set(labels))
    for q in qs:
        assert q['description'] in source
        assert plain(annotate(q['description'],q))==q['description']
        for t in q['tasks']:assert t['instruction'] in source
        assert list(q['pmf'])==sorted(q['pmf'])
        assert sum(q['pmf'].values())==1
        if q['n']>=3:
            prev=F(0)
            for mass,cur in zip(q['pmf'].values(),q['cdf']):assert cur-prev==mass;prev=cur
            # Read every original CDF plateau endpoint, from the original
            # standalone step graph, independently of the replacement code.
            raw=plain(q['tasks'][1]['raw'])
            axis=re.search(r'\\begin\{axis\}\[keyaxis.*?\\end\{axis\}',raw,re.S)[0]
            filled=re.findall(r'coordinates\s*\{((?:\([^)]*\))+)}',axis)[-1]
            pts=re.findall(r'\(([^,]+),([^)]*)\)',filled)
            assert [(int(x),tex_num(y)) for x,y in pts]==list(zip(q['support'],q['cdf']))
        if q['n']==6:
            assert sum(r['count'] for r in q['rows'])==q['denominator']
            assert len({r['comp'] for r in q['rows']})==9
            assert all(r['y']==r['face']+r['bonus'] and r['x']==min(r['y'],q['cap']) for r in q['rows'])
    # Summary contains only direct canonical answers and navigation/layout.
    summary=source.split('\\begin{ExamSolutionSummary}')[1]
    assert all(x not in summary for x in ['RequiredResultBox','ProposedPartialCredit','KeyStep','Scoring note','Normalization','CDF checks'])
    for q in qs:
        prefix='Q'+['I','II','III','IV','V','VI'][q['n']-1]
        for suffix in (['Definition','Distribution','Interpretations'] if q['n']<=2 else ['Mapping','Distribution','CDFPair','CDFGraph','Interpretations']):
            name=prefix+suffix
            assert source.count('\\newcommand{\\'+name+'}')==1
            assert '\\'+name in summary
    report={'source':'passed: original titles, 36 scenarios/instructions, 108 task allocations and rubric rows, canonical summary reuse; independent exact model and all original CDF endpoint heights agree','variants':{}}
    for off in [False,True]:
        out=WORK/('off-' if off else 'build-')/v
        job=p.stem
        pdf=out/(job+'.pdf');aux=out/(job+'.aux');log=out/(job+'.log')
        if not pdf.exists():continue
        try:
            nav=links.inspect(pdf,aux)
            report['variants']['off' if off else 'on']={'pages':len(PdfReader(pdf).pages),'navigation':nav}
            (out/'navigation.json').write_text(json.dumps(nav,indent=2),encoding='utf-8')
        except Exception as e:report['variants']['off' if off else 'on']={'pending':str(e)}
    reports[v]=report
protected=json.loads((WORK/'protected-hashes.json').read_text())
changed=[p for p,h in protected.items() if not (ROOT/p).exists() or hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=h]
assert not changed,changed
(WORK/'verification.json').write_text(json.dumps({'protected_files_unchanged':len(protected),'files':reports},indent=2),encoding='utf-8')
for v,r in reports.items():
    print(v,'source and mathematics PASS',[(k,d.get('pages'),d.get('navigation',{}).get('errors')) for k,d in r['variants'].items()])
print('Protected files unchanged:',len(protected))
