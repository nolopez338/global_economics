from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, os, json, sys
ROOT=Path.cwd();DEST=ROOT/'book/grade10/term_2/4-learning_evidences';WORK=ROOT/'.build/g10_t2_versions_1_5_1_7'
names=[f'G10_T2_L1_C1C2_exam_1_{v}' for v in range(1,8)]+[f'G10_T2_L1_C1C2_exam_solution_1_{v}' for v in (5,6,7)]
env=os.environ.copy();env['TEXINPUTS']=(ROOT/'book/preamble').as_posix()+'/;'
def build(name):
    out=WORK/name;out.mkdir(exist_ok=True)
    for n in (1,2):
        p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder',f'-output-directory={out.as_posix()}',name+'.tex'],cwd=DEST,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (out/f'pass{n}.txt').write_bytes(p.stdout)
        if p.returncode:return {'name':name,'error':p.stdout.decode(errors='replace')[-3500:]}
    log=(out/(name+'.log')).read_text(errors='replace')
    warnings=[line for line in log.splitlines() if any(t in line for t in ['Overfull','Underfull','Warning','undefined','multiply defined'])]
    return {'name':name,'warnings':warnings}
if __name__=='__main__':
    if '--new-only' in sys.argv:names=[name for name in names if name.endswith(('_5','_6','_7'))]
    with ThreadPoolExecutor(max_workers=3) as pool:
        results=list(pool.map(build,names))
    (WORK/'build_results.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
