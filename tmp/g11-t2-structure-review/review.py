"""This batch's PDF/source navigation expectations and existing review tools."""
from refactor import *
import subprocess, sys, importlib.util
from pypdf import PdfReader

lib=ROOT/'.agents/skills/update-latex-complete/scripts'
spec=importlib.util.spec_from_file_location('pdfnav',lib/'inspect_pdf_links.py')
pdfnav=importlib.util.module_from_spec(spec); spec.loader.exec_module(pdfnav)

def labels_from_aux(s):
    found={}
    for m in re.finditer(r'\\newlabel\{',s):
        label,pos=group(s,m.end()-1); data,pos=group(s,pos)
        fields=[]; pos=0
        while pos<len(data) and data[pos]=='{':
            v,pos=group(data,pos); fields.append(v)
        if len(fields)>=4: found[label]=fields
    return found

def flatten_outline(entries):
    out=[]
    for e in entries:
        if isinstance(e,list): out+=flatten_outline(e)
        else: out.append(e.title)
    return out

def check(p):
    s=p.read_text(encoding='utf-8'); d=WORK/'build'/p.stem
    pdf=d/(p.stem+'.pdf'); aux=d/(p.stem+'.aux')
    result=pdfnav.inspect(pdf,aux)
    assert not result['errors'],result['errors']
    labels=labels_from_aux(aux.read_text(encoding='utf-8'))
    reader=PdfReader(pdf)
    outline=flatten_outline(reader.outline)
    assert 'Evaluated criteria' not in outline
    assert 'Evaluated criteria' not in (d/(p.stem+'.toc')).read_text(encoding='utf-8')
    assert re.search(r'\\phantomsection\\label\{toc\}\s*\\tableofcontents',s)
    assert '\\setcounter{tocdepth}{1}' in s and '\\setcounter{secnumdepth}{2}' in s
    counts=collections.Counter()
    for page in reader.pages:
        for ar in page.get('/Annots',[]):
            an=ar.get_object(); action=an.get('/A',{})
            if action.get('/S')=='/GoTo': counts[str(action.get('/D'))]+=1
            elif an.get('/Dest') is not None: counts[str(an.get('/Dest'))]+=1
    task_results=[]
    for b in taskblocks(s):
        bases=collections.Counter(e['criterion'].split('-')[0] for e in b['entries'])
        seen=collections.Counter()
        for e in b['entries']:
            base=e['criterion'].split('-')[0]; seen[base]+=1
            expected=base+'-'+str(seen[base]) if bases[base]>1 else e['criterion']
            assert e['criterion']==expected
            assert not e['criterion'].startswith('C')
            pos=s.index('\\label{'+e['target']+'}')
            hs=list(re.finditer(r'\\subsubsection\*\{([^}]+)\}',s[:pos])); h=hs[-1]
            assert h[1].startswith('C'+expected+' ') or h[1].startswith('C'+expected+'-')
            assert counts[labels[e['target']][3]]>=1,(p.name,e['target'],'no PDF task link')
            # Numbered group and original numbered problem are the two most
            # recent owning headings before this question block.
            group_head=list(re.finditer(r'\\section\{[^}]+\}\s*\\label\{([^}]+)\}',s[:b['start']]))[-1]
            problem_head=list(re.finditer(r'\\subsection\{[^}]+\}\s*\\label\{([^}]+)\}',s[:b['start']]))[-1]
            grp,prob=group_head[1],problem_head[1]
            next_bound=re.search(r'\\(?:section|subsection)\{|\\end\{document\}',s[pos:])
            end=pos+next_bound.start()
            next_sol=re.search(r'\\subsubsection\*\{C\d',s[pos:end])
            if next_sol: end=pos+next_sol.start()
            body=s[pos:end]
            assert '\\secInicio['+prob+']['+grp+']' in body,(p.name,e['target'],prob,grp)
            for lab in (prob,grp,'toc'):
                assert counts[labels[lab][3]]>=1,(p.name,lab,'no PDF return link')
            task_results.append(dict(id='C'+expected,target=e['target'],page=labels[e['target']][1],
                                     destination=labels[e['target']][3],problem=prob,group=grp))
    # All listed problems have actual annotations to their numbered heading.
    for lab in re.findall(r'\\SectionProblemLink\{([^}]+)\}',s):
        assert lab in labels and counts[labels[lab][3]]>=1
    intro=labels['sec:introduction']
    assert int(intro[1])>int(labels['toc'][1])
    result.update(outline=outline,task_links=task_results)
    (d/'navigation.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    if '--render' in sys.argv:
        subprocess.run([sys.executable,str(lib/'render_pdf_review.py'),str(pdf),str(d/'render'),
                        '--dpi','110','--columns','2','--rows','2','--thumbnail-width','650'],check=True)
    print(p.name,'PASS',result['pages'],'pages',len(task_results),'task targets',result['internal_links'],'internal links',flush=True)
    return result

files=[p for p in FILES if not any(x.isdigit() for x in sys.argv[1:]) or any('_C'+x+'_' in p.name for x in sys.argv[1:] if x.isdigit())]
results={p.name:check(p) for p in files}
(WORK/'pdf-review-results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
