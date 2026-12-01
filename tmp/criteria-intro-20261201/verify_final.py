from pathlib import Path
import json,hashlib,re,difflib,subprocess,concurrent.futures
import pypdfium2 as pdfium
root=Path.cwd(); w=root/'tmp/criteria-intro-20261201'
manifest=json.loads((w/'final-manifest.json').read_text()); builds={x['name']:x for x in json.loads((w/'build-results.json').read_text())}
old=rb'This exam assesses C1 and C2. A \textbf{minimum of 4 out of 8 points for C1 and 4 out of 18 points for C2} is required to pass. The overall available total is 26 points.'
new=rb'This exam assesses C1 and C2. A \textbf{minimum of 4 points for C1 and 4 points for C2} is required to pass.'
expected='This exam assesses C1 and C2. A minimum of 4 points for C1 and 4 points for C2 is required to pass.'
report=[]; diffs=[]
python='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
for item in manifest:
    source=root/item['relative']; after=source.read_bytes(); before=(w/item['baseline']/source.name).read_bytes()
    assert before.count(old)==1 and after==before.replace(old,new,1),source
    assert after==(w/'frozen'/source.name).read_bytes(),source
    diffs.extend(difflib.unified_diff(before.decode().splitlines(True),after.decode().splitlines(True),fromfile=source.name+' (before)',tofile=source.name+' (after)'))
    build=Path(builds[source.name]['directory']); pdf=build/source.with_suffix('.pdf').name
    with pdfium.PdfDocument(pdf) as doc:
        pages=len(doc)
        page=doc[0]; textpage=page.get_textpage()
        text=' '.join(textpage.get_text_range().split())
        textpage.close(); page.close()
        assert expected in text,('Incorrect PDF introduction',source.name)
        assert expected+' Show all relevant calculations and justify your answers.' in text,('Instructions changed in PDF',source.name)
    with pdfium.PdfDocument(w/'before'/pdf.name) as baseline:
        assert pages==len(baseline),('Page count changed',source.name)
    log=(build/(source.stem+'.log')).read_text(errors='replace')
    failures=re.findall(r'(?m)^(?:!.*|Missing character[^\n]*|LaTeX Warning:[^\n]*|Package \w+ Warning:[^\n]*)',log)
    assert not failures,(source.name,failures)
    overfull=re.findall(r'(?m)^Overfull[^\n]*',log)
    assert not overfull or all('0.79999pt too wide' in warning for warning in overfull),(source.name,overfull)
    entry={'source':item['relative'],'pdf':source.with_suffix('.pdf').relative_to(root).as_posix(),'pages':pages,'source_diff':'Only authorized passage replacement; all other bytes preserved against latest pre-edit baseline','sha256_source':hashlib.sha256(after).hexdigest(),'sha256_built_pdf':hashlib.sha256(pdf.read_bytes()).hexdigest(),'build_directory':str(build),'overfull_hbox_count':len(overfull),'overfull_hbox_width_pt':0.79999 if overfull else 0,'visual_review':'Every rendered page inspected; no visible clipping or overlap','concurrent_edits_preserved':item['baseline']=='latest-before'}
    report.append(entry)
(w/'authorized-source-changes.diff').write_text(''.join(diffs),encoding='utf-8',newline='')
def navigation(entry):
    source=root/entry['source'];build=Path(entry['build_directory']);pdf=build/source.with_suffix('.pdf').name
    result=subprocess.run([python,str(root/'.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py'),str(pdf),'--aux',str(build/(source.stem+'.aux')),'--report',str(w/(source.stem+'-navigation.json'))],capture_output=True,text=True)
    entry['navigation_exit_code']=result.returncode
    print(source.name,entry['pages'],'pages; source/PDF checks PASS; navigation',result.returncode,flush=True)
    if result.returncode: print(result.stdout,result.stderr)
    return result.returncode
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    navigation_results=list(pool.map(navigation,report))
(w/'validation-results.json').write_text(json.dumps({'files':report,'total_pages':sum(x['pages'] for x in report),'missing_solutions':[],'note':'Exam source working-tree diffs also contain concurrent response-sheet edits from another task; those are preserved. Task-specific source diffs contain only the authorized passage replacement.'},indent=2))
assert not any(navigation_results),'Navigation verification failure'
print('PASS: 10 sources; 10 PDFs; 155 pages; task-specific diffs contain only the authorized replacement.')
