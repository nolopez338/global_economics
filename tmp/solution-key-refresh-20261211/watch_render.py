from build_review import *
import time
remaining=sys.argv[1:] or ['1','1_3','1_4','1_5','1_6','1_7']
while remaining:
    for v in remaining[:]:
        p=WORK/'build-'/v/'build-console.txt'
        txt=p.read_text(encoding='utf-8',errors='replace') if p.exists() else ''
        job=f'G10_T2_L1_C1C2_exam_solution_{v}'
        fdb=WORK/'build-'/v/(job+'.fdb_latexmk')
        current=hashlib.md5((SRC/(job+'.tex')).read_bytes()).hexdigest()
        if not fdb.exists() or current not in fdb.read_text(errors='replace'):continue
        # A final Latexmk completion, after the last pdflatex invocation.
        if 'Latexmk: All targets' in txt.split('Run number')[-1]:
            diagnostics(v)
            render(v)
            print('READY',v,flush=True)
            remaining.remove(v)
        elif 'Latexmk: Errors, so I did not complete' in txt.split('Run number')[-1]:
            print('FAILED',v,flush=True);remaining.remove(v)
    if remaining:time.sleep(8)
