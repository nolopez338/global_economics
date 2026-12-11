from pathlib import Path
import sys, subprocess, re
repo=Path(__file__).resolve().parents[2]; run=Path(__file__).resolve().parent
book=repo/'book/grade10/term_2/4-learning_evidences'
for name in sys.argv[1:]:
    output=run/name;output.mkdir(exist_ok=True)
    for n in range(1,4):
        p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',f'-output-directory={output}',str(run/(name+'.tex'))],cwd=book,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
        (output/f'pass-{n}.txt').write_text(p.stdout,encoding='utf-8')
        if p.returncode:
            print(name,'FAIL pass',n,p.stdout[-4500:]);sys.exit(1)
    log=(output/(name+'.log')).read_text(errors='replace')
    diagnostics=[l for l in log.splitlines() if re.search(r'Overfull|Underfull|undefined|multiply defined|Rerun|Warning|destination.*duplicate',l)]
    print(name, 'OK', re.findall(r'Output written.*',log), '\n'.join(diagnostics))
