from pathlib import Path
import subprocess, concurrent.futures, re, json, time
ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
SOURCE=ROOT/'book/grade10/term_2/1-practice_activities'

def build(path):
    out=WORK/'build'/path.stem
    out.mkdir(parents=True,exist_ok=True)
    previous=None
    for run in range(1,5):
        result=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',f'-output-directory={out}',path.name],cwd=SOURCE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (out/f'pass-{run}.txt').write_bytes(result.stdout)
        if result.returncode:
            return {'source':path.name,'ok':False,'pass':run,'tail':result.stdout.decode(errors='replace')[-3500:]}
        state=b''.join((out/(path.stem+suffix)).read_bytes() for suffix in ('.aux','.toc') if (out/(path.stem+suffix)).exists())
        if previous==state:
            break
        previous=state
    log=(out/(path.stem+'.log')).read_text(errors='replace')
    warnings=[x.strip() for x in log.splitlines() if any(k in x for k in ('Warning','Overfull','Underfull','Rerun','undefined','destination with'))]
    return {'source':path.name,'ok':True,'passes':run,'warnings':warnings,'pages':re.findall(r'Output written on[\s\S]*?\((\d+) pages?',log)[-1:]}

if __name__=='__main__':
    import sys
    paths=sorted(SOURCE.glob('G10_T2_L*_C*_practice_activity.tex'))
    if len(sys.argv)>1:
        paths=[p for p in paths if any(f'_C{x}_' in p.name for x in sys.argv[1:])]
    results=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for future in concurrent.futures.as_completed([pool.submit(build,p) for p in paths]):
            result=future.result();results.append(result);print(json.dumps(result),flush=True)
    (WORK/'build-results.json').write_text(json.dumps(results,indent=2))
