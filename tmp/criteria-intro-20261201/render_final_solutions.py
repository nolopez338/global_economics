from pathlib import Path
import json,subprocess,concurrent.futures
root=Path.cwd();work=root/'tmp/criteria-intro-20261201'
python='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe'
renderer=root/'.agents/skills/update-latex-complete/scripts/render_pdf_review.py'
def render(build_id,stem):
    pdf=work/'build'/build_id/(stem+'.pdf');out=work/'review-final'/stem
    p=subprocess.run([python,str(renderer),str(pdf),str(out),'--dpi','110','--columns','2','--rows','3','--thumbnail-width','700'],capture_output=True,text=True)
    print(p.stdout or p.stderr,flush=True);assert p.returncode==0
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(lambda pair:render(*pair),[('s13','G10_T2_L1_C1C2_exam_solution_1_3'),('s14','G10_T2_L1_C1C2_exam_solution_1_4')]))
