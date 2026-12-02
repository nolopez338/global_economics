from pathlib import Path
import os,subprocess,sys
base=Path(__file__).resolve().parent
source=base.parents[1]/'book/grade10/term_2/3-slides/G10_T2_L1_C4_slides_basic_example.tex'
text=source.read_text(encoding='utf-8')
variant=sys.argv[1]
folder=base/variant
folder.mkdir(exist_ok=True)
if variant.startswith('disabled'):text=text.replace('% \\GTenHighlightsfalse % Uncomment','\\GTenHighlightsfalse % Uncomment')
if variant.startswith('grayscale'):text='\\PassOptionsToPackage{gray}{xcolor}\n'+text
(folder/'lesson.tex').write_text(text,encoding='utf-8')
env=os.environ.copy()
env.pop('TEXINPUTS',None);env.pop('BIBINPUTS',None)
for n in [1,2]:
 with (folder/f'pass-{n}.txt').open('w',encoding='utf-8') as log:
  result=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','lesson.tex'],cwd=folder,env=env,stdout=log,stderr=subprocess.STDOUT)
 if result.returncode:
  print((folder/f'pass-{n}.txt').read_text()[-4000:]);raise SystemExit(result.returncode)
 print(f'{variant}: pass {n} completed',flush=True)
print(f'{variant}: two isolated passes completed',flush=True)
