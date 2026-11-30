from workflow import *
from concurrent.futures import ThreadPoolExecutor
import subprocess,os

def build(stem):
    out=WORK/'build'/stem;out.mkdir(parents=True,exist_ok=True)
    env=dict(os.environ,TEXINPUTS=str(ROOT/'book/preamble').replace('\\','/')+'/;')
    for run in (1,2):
        cp=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory='+str(out),stem+'.tex'],cwd=DEST,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
        (out/f'pass-{run}.txt').write_text(cp.stdout+'\n'+cp.stderr,encoding='utf-8')
        if cp.returncode:
            return dict(stem=stem,status='failed',tail=cp.stdout[-5000:])
    log=(out/(stem+'.log')).read_text(encoding='utf-8',errors='replace')
    warnings=[l for l in log.splitlines() if any(t in l for t in ('Warning','Overfull','Underfull','Output written'))]
    return dict(stem=stem,status='built',warnings=warnings)

if __name__=='__main__':
    stems=[STEM+suffix+f'_{i}' for i in (3,4) for suffix in ('_solution','')]
    with ThreadPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(build,stems))
    (WORK/'build-results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    for r in results:print(json.dumps(r))
