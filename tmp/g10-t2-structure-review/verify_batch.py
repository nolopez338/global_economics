from pathlib import Path
import re, json, sys, importlib.util, subprocess
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[2];WORK=Path(__file__).resolve().parent
SOURCE=ROOT/'book/grade10/term_2/1-practice_activities'
LIB=ROOT/'.agents/skills/update-latex-complete/scripts'
spec=importlib.util.spec_from_file_location('links',LIB/'inspect_pdf_links.py');links=importlib.util.module_from_spec(spec);spec.loader.exec_module(links)
spec=importlib.util.spec_from_file_location('preserve',WORK/'preservation.py');preserve=importlib.util.module_from_spec(spec)
# Load only definitions: the bottom part is this batch's CLI.
exec((WORK/'preservation.py').read_text().split('\nresults=[]')[0],preserve.__dict__)

def aux_labels(path):
    data=path.read_text();labels={}
    for m in re.finditer(r'\\newlabel\{',data):
        name,pos=links.tex_group(data,m.end()-1);value,pos=links.tex_group(data,pos)
        fields=[];pos=0
        while pos<len(value) and value[pos]=='{':
            f,pos=links.tex_group(value,pos);fields.append(f)
        if len(fields)>=4:labels[name]=fields
    return labels

def task_pairs(s,c):
    body=s[s.index(r'\begin{document}'):];pairs=[]
    if c in (1,2):
        def capture(a,o):
            if c==1:
                for i in (1,2,3):pairs.append((f'1-{i}',f'{a[1]}-{i}',a[0]))
            else:
                for i in (1,2):pairs.append((f'2-{i}',f'sol:{a[1]}-{i}',a[0]))
            return ''
        preserve.rewrite_command(body,'problemTasks',5 if c==1 else 2,capture)
    else:
        # The group optional argument is validated along with each task block.
        def capture(a,o):
            for entry in preserve.split_top(a[0],','):
                f=preserve.split_top(entry,'/');criterion,label,text=[x[1:-1] for x in f]
                assert not criterion.startswith('C')
                pairs.append((criterion,label,o[0]))
            return ''
        preserve.rewrite_command(body,'QuestionsTasks',1,capture,True)
    return pairs

def verify(path,render=True):
    c=int(re.search(r'_C(\d)_',path.name)[1]);out=WORK/'build'/path.stem
    pdf=out/(path.stem+'.pdf');aux=out/(path.stem+'.aux')
    result=links.inspect(pdf,aux);reader=PdfReader(pdf);labels=aux_labels(aux)
    s=path.read_text();pairs=task_pairs(s,c)
    destinations=set()
    for page in reader.pages:
        for ref in page.get('/Annots',[]):
            a=ref.get_object();action=a.get('/A',{});action=action.get_object() if hasattr(action,'get_object') else action
            d=a.get('/Dest',action.get('/D'))
            if isinstance(d,str):destinations.add(d)
    semantic=[]
    for criterion,label,group in pairs:
        if label not in labels:semantic.append('No solution label: '+label);continue
        destination=labels[label][3]
        if destination not in destinations:semantic.append('No PDF link to solution: '+label)
        page=int(labels[label][1]);text=reader.pages[page-1].extract_text()
        if ('C'+criterion) not in text:semantic.append(f'Missing visible identifier C{criterion} at {label}, page {page}')
        if group not in labels:semantic.append('Missing group '+group)
    def flatten(items):
        titles=[]
        for item in items:
            if isinstance(item,list):titles+=flatten(item)
            else:titles.append(item.title)
        return titles
    outline=flatten(reader.outline)
    if any('Evaluated criteri' in x for x in outline):semantic.append('Criteria present in outline')
    toc=(out/(path.stem+'.toc')).read_text()
    if 'Evaluated criteri' in toc:semantic.append('Criteria present in contents')
    front=reader.pages[0].extract_text()
    if 'Evaluated criteria' not in front:semantic.append('Criteria absent from front page')
    if int(labels['sec:introduction'][1])<=int(labels['toc'][1]):semantic.append('Introduction has no new page')
    # Preserve highlight inputs, toggles, legend identity and every highlighted
    # mathematical fragment: exact source equivalence, independent of pagination.
    baseline=(WORK/'baseline'/path.name).read_text()
    pattern=r'\\(?:input\{[^}]+\}|GTenHighlightsfalse|PracticeHighlightLegend\{[^}]+\}|CoordinatedTermTwoPalette)'
    from collections import Counter
    assert Counter(re.findall(pattern,baseline))==Counter(re.findall(pattern,s))
    result.update({'task_solution_pairs':len(pairs),'task_pairs':pairs,'outline':outline,'semantic_errors':semantic,'highlights_and_dependencies_preserved':True})
    (out/'navigation.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:result[k] for k in ['pdf','pages','internal_links','task_solution_pairs','errors','semantic_errors']}),flush=True)
    if render:
        subprocess.run([sys.executable,str(LIB/'render_pdf_review.py'),str(pdf),str(out/'render'),'--dpi','100','--columns','2','--rows','3','--thumbnail-width','850'],check=True)
    return result

if __name__=='__main__':
    paths=sorted(SOURCE.glob('G10_T2_L*_C*_practice_activity.tex'))
    if len(sys.argv)>1:paths=[p for p in paths if any(f'_C{n}_' in p.name for n in sys.argv[1:])]
    results=[verify(p) for p in paths]
    (WORK/'navigation-results.json').write_text(json.dumps(results,indent=2))
    if any(r['errors'] or r['semantic_errors'] for r in results):sys.exit(1)
