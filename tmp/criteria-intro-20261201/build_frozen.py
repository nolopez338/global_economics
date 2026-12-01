from pathlib import Path
import concurrent.futures, subprocess, os, json, time
root=Path.cwd(); work=root/'tmp/criteria-intro-20261201'
manifest=json.loads((work/'final-manifest.json').read_text())
env=os.environ.copy(); env['TEXINPUTS']=(root/'book/preamble').as_posix()+'//;'+env.get('TEXINPUTS','')
def build(item):
    source=root/item['relative']; out=work/'build'/item['build_id']
    if item['build_id'] in ['s11','s12']:
        out=work/'build'/source.stem
        return {'name':source.name,'returncode':0,'directory':str(out),'reused':True}
    out.mkdir(parents=True,exist_ok=True)
    frozen=work/'frozen'/source.name
    cmd=['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error','-file-line-error',f'-outdir={out.as_posix()}',frozen.as_posix()]
    start=time.monotonic()
    with (out/'build-console.txt').open('w',encoding='utf-8') as console:
        p=subprocess.run(cmd,cwd=source.parent,env=env,stdout=console,stderr=subprocess.STDOUT)
    result={'name':source.name,'returncode':p.returncode,'seconds':round(time.monotonic()-start,1),'directory':str(out)}
    print(json.dumps(result),flush=True)
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    results=list(pool.map(build,manifest))
(work/'build-results.json').write_text(json.dumps(results,indent=2))
assert all(r['returncode']==0 for r in results),'Build failure'
