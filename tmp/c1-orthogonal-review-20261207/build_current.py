from pathlib import Path
import re, subprocess, sys
root=Path(__file__).resolve().parents[2]
folder=root/'book/grade10/term_2/1-practice_activities'
source=folder/'G10_T2_L1_C1_practice_activity.tex'
helper=folder/'G10_T2_L1_C1_procedure_diagrams.tex'
for path in (source,helper):
    s=path.read_text(encoding='utf-8')
    s=re.sub(r'(\\COne[A-Z][a-z]+)([123])',lambda m:m[1]+['One','Two','Three'][int(m[2])-1],s)
    path.write_text(s,encoding='utf-8')
mode=sys.argv[1] if len(sys.argv)>1 else 'enabled'
build=root/'tmp/c1-orthogonal-review-20261207'/('final-'+mode)
build.mkdir(exist_ok=True)
name=source.name
if mode=='disabled':
    variant=source.read_text(encoding='utf-8').replace('% \\GTenHighlightsfalse % Uncomment','\\GTenHighlightsfalse % Uncomment')
    name=str(build/'disabled.tex')
    Path(name).write_text(variant,encoding='utf-8')
with (build/'console.txt').open('w',encoding='utf-8') as log:
    result=subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error','-outdir='+build.as_posix(),name],cwd=folder,stdout=log,stderr=subprocess.STDOUT)
print((build/'console.txt').read_text(encoding='utf-8',errors='replace')[-4500:])
sys.exit(result.returncode)
