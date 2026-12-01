from pathlib import Path
import json, subprocess, concurrent.futures
root=Path.cwd()
work=root/'tmp/criteria-intro-20261201'
manifest=json.loads((work/'manifest.json').read_text())
renderer=root/'.agents/skills/update-latex-complete/scripts/render_pdf_review.py'
python=Path('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe')
def render(item):
    stem=Path(item['name']).stem
    pdf=work/'build'/stem/(stem+'.pdf')
    out=work/'review'/stem
    result=subprocess.run([str(python),str(renderer),str(pdf),str(out),'--dpi','100','--columns','2','--rows','3','--thumbnail-width','650'],capture_output=True,text=True)
    print(result.stdout or result.stderr,flush=True)
    assert result.returncode==0,stem
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(render,manifest))
