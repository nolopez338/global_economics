from pathlib import Path
import json, shutil, re, hashlib, sys
ROOT=Path.cwd();WORK=ROOT/'.build/g10_t2_versions_1_5_1_7';DEST=ROOT/'book/grade10/term_2/4-learning_evidences'
baseline=json.loads((WORK/'baseline.json').read_text())
names=[f'G10_T2_L1_C1C2_exam_1_{v}' for v in range(1,8)]+[f'G10_T2_L1_C1C2_exam_solution_1_{v}' for v in (5,6,7)]
dependencies=set();logs=[]
for name in names:
    folder=WORK/name
    for line in (folder/(name+'.fls')).read_text(errors='replace').splitlines():
        if not line.startswith('INPUT '):continue
        p=Path(line[6:])
        if not p.is_absolute():p=DEST/p
        p=p.resolve()
        if p.is_file() and ROOT in p.parents and WORK not in p.parents:
            rel=str(p.relative_to(ROOT));dependencies.add(rel)
            assert rel in baseline or (p.parent==DEST and name in p.stem),(name,rel)
    log=(folder/(name+'.log')).read_text(errors='replace')
    assert not any(s in log for s in ('undefined references','multiply defined','Overfull \\vbox','! LaTeX Error'))
    warnings=re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)',log)
    assert not warnings if 'solution' in name else all(float(w)<.81 for w in warnings)
    logs.append(dict(name=name,overfull_horizontal_pt=warnings,undefined_references=False,duplicate_labels=False))
for name in names:
    pdf=DEST/(name+'.pdf');src=WORK/name/(name+'.pdf')
    if name in [f'G10_T2_L1_C1C2_exam_1_{v}' for v in range(1,5)]:
        assert hashlib.sha256(pdf.read_bytes()).hexdigest()==baseline[str(pdf.relative_to(ROOT))]
        shutil.copyfile(pdf,WORK/('previous_'+pdf.name));shutil.copyfile(src,pdf)
    else:
        with pdf.open('xb') as f:f.write(src.read_bytes())
    assert pdf.read_bytes()==src.read_bytes()
(WORK/'production.json').write_text(json.dumps(dict(documents=logs,repository_build_inputs=sorted(dependencies),all_repository_dependencies_covered=True),indent=2))
print('Delivered ten matching PDFs; repository input coverage verified:',len(dependencies))
