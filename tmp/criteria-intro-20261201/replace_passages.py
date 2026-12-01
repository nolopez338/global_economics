from pathlib import Path
import re, json, hashlib, difflib, subprocess
root=Path.cwd()
work=root/'tmp/criteria-intro-20261201'
sources=root/'book/grade10/term_2/4-learning_evidences'
old=rb'This exam assesses C1 and C2. A \textbf{minimum of 4 out of 8 points for C1 and 4 out of 18 points for C2} is required to pass. The overall available total is 26 points.'
new=rb'This exam assesses C1 and C2. A \textbf{minimum of 4 points for C1 and 4 points for C2} is required to pass.'
manifest=[]
for suffix in ['1','1_1','1_2','1_3','1_4']:
    exam=sources/f'G10_T2_L1_C1C2_exam_{suffix}.tex'
    solution=sources/f'G10_T2_L1_C1C2_exam_solution_{suffix}.tex'
    assert exam.is_file() and solution.is_file(), (exam,solution)
    e=exam.read_text(encoding='utf-8')
    s=solution.read_text(encoding='utf-8')
    questions=re.findall(r'\\QuestionLabel\{q:(\d)\}\s*\n(.+?)\n\s*\n',e,re.S)
    descriptions=re.findall(r'\\sectionScored\{([^\n]+)\}\{[^\n]+\}\{sec:q(\d)\}\s*\n(.+?)\n\s*\n',s,re.S)
    assert len(questions)==len(descriptions)==6, (suffix,len(questions),len(descriptions))
    for (q,statement),(title,sq,description) in zip(questions,descriptions):
        assert q==sq and ' '.join(statement.split())==' '.join(description.split()), (suffix,q,title)
    print(f'VERIFIED PAIR {suffix}: all six question narratives match exactly')
    for path in [exam,solution]:
        before=path.read_bytes()
        assert before.count(old)==1, path
        after=before.replace(old,new,1)
        assert after.replace(new,old,1)==before
        snap=work/'before'/path.name
        snap.parent.mkdir(parents=True,exist_ok=True)
        snap.write_bytes(before)
        if path.with_suffix('.pdf').exists():
            (snap.with_suffix('.pdf')).write_bytes(path.with_suffix('.pdf').read_bytes())
        manifest.append({'name':path.name,'relative':path.relative_to(root).as_posix(),'sha256_before':hashlib.sha256(before).hexdigest(),'sha256_after':hashlib.sha256(after).hexdigest()})
(work/'manifest.json').write_text(json.dumps(manifest,indent=2))
(work/'git-status-before.txt').write_bytes(subprocess.check_output(['git','status','--short']))
for item in manifest:
    path=root/item['relative']
    before=(work/'before'/item['name']).read_bytes()
    after=before.replace(old,new,1)
    path.write_bytes(after)
    diff=''.join(difflib.unified_diff(before.decode('utf-8').splitlines(True),after.decode('utf-8').splitlines(True),fromfile=item['name']+' (before)',tofile=item['name']+' (after)'))
    (work/(item['name']+'.diff')).write_text(diff,encoding='utf-8',newline='')
    print('REPLACED',item['name'],'; all other bytes preserved')
