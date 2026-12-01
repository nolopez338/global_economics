from pathlib import Path
import json,subprocess,concurrent.futures
root=Path.cwd(); work=root/'tmp/criteria-intro-20261201'
python='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
renderer=root/'.agents/skills/update-latex-complete/scripts/render_pdf_review.py'
manifest=json.loads((work/'final-manifest.json').read_text())
def render(item):
    if 'solution' in item['name']: return
    stem=Path(item['name']).stem
    pdf=work/'build'/item['build_id']/(stem+'.pdf')
    out=work/'review-final'/stem
    result=subprocess.run([python,str(renderer),str(pdf),str(out),'--dpi','110','--columns','2','--rows','2','--thumbnail-width','800'],capture_output=True,text=True)
    print(result.stdout or result.stderr,flush=True)
    assert result.returncode==0,stem
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(render,manifest))
