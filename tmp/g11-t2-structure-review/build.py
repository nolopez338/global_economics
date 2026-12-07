"""Isolated builds of this task's ten roots from their established source directory."""
from refactor import *
import subprocess, concurrent.futures, time

def build(p):
    d=WORK/'build'/p.stem; d.mkdir(parents=True,exist_ok=True)
    cmd=['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder', '-outdir='+str(d),p.name]
    t=time.time()
    r=subprocess.run(cmd,cwd=SRC,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (d/'console.txt').write_bytes(r.stdout)
    log=(d/(p.stem+'.log')).read_text(errors='replace') if (d/(p.stem+'.log')).exists() else ''
    diag=[line for line in log.splitlines() if re.search(r'Warning|Overfull|Underfull|^!|undefined|Rerun',line)]
    result=dict(file=p.name,exit=r.returncode,seconds=round(time.time()-t),diagnostics=diag)
    print(json.dumps(result),flush=True)
    return result

if __name__=='__main__':
    import sys
    files=[p for p in FILES if not sys.argv[1:] or any('_C'+x+'_' in p.name for x in sys.argv[1:])]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        results=list(pool.map(build,files))
    (WORK/'build-results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    assert all(r['exit']==0 for r in results)
