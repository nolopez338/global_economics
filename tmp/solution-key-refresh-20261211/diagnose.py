from build_review import *
import difflib
def run(v):
    job=f'G10_T2_L1_C1C2_exam_solution_{v}'
    out=WORK/'build-'/v
    raw=(SRC/(job+'.tex')).read_text(encoding='utf-8')
    before=(out/(job+'.aux')).read_text(encoding='utf-8')
    (out/'before.aux').write_text(before,encoding='utf-8')
    hook=r'''\makeatletter
\def\@testdef #1#2#3{%
  \def\reserved@a{#3}%
  \expandafter\ifx\csname #1@#2\endcsname\reserved@a\else
    \typeout{LABEL-DIFFERENCE: #1:#2}%
    \global\@tempswatrue
  \fi}
\makeatother
'''
    wrapper=out/(job+'-diagnostic.tex')
    wrapper.write_text(raw.replace('\\begin{document}',hook+'\\begin{document}'),encoding='utf-8')
    with (out/'diagnostic-console.txt').open('w') as f:
        result=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-jobname='+job,'-output-directory='+str(out),str(wrapper)],cwd=SRC,stdout=f,stderr=subprocess.STDOUT)
    after=(out/(job+'.aux')).read_text(encoding='utf-8')
    diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True)))
    (out/'aux-difference.txt').write_text(diff,encoding='utf-8')
    print(v,'diagnostic pass exit',result.returncode,'aux identical',before==after,flush=True)
    print('\n'.join(x for x in (out/'diagnostic-console.txt').read_text(errors='replace').splitlines() if 'LABEL-DIFFERENCE' in x),flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,sys.argv[1:]))
