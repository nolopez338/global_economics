from pathlib import Path
import subprocess,os,concurrent.futures,json,shutil
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'book/grade10/term_2/4-learning_evidences'
W=Path(__file__).resolve().parent
def build(name):
 out=W/'build'/name;out.mkdir(parents=True,exist_ok=True)
 env=os.environ.copy();env['TEXINPUTS']=(ROOT/'book/preamble').as_posix()+'/;'
 for i in range(2):
  result=subprocess.run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory='+str(out),name+'.tex'],cwd=D,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  (out/f'pass{i+1}.txt').write_bytes(result.stdout)
  if result.returncode:return dict(name=name,error=result.stdout.decode(errors='replace')[-4500:])
 log=(out/(name+'.log')).read_text(errors='replace')
 warnings=[line for line in log.splitlines() if any(s in line for s in ['Overfull','undefined','multiply defined','Warning'])]
 result=subprocess.run(['pdftoppm','-scale-to','1400','-png',str(out/(name+'.pdf')),str(out/'page')],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 assert result.returncode==0,result.stdout
 subprocess.run(['pdftotext','-layout',str(out/(name+'.pdf')),str(out/'text.txt')],check=True)
 return dict(name=name,warnings=warnings,pages=len(list(out.glob('page-*.png'))))
if __name__=='__main__':
 names=[f'G10_T2_L1_C1C2_{mid}_{idx}' for idx in ['1_3','1_4'] for mid in ['exam','exam_solution']]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  for result in pool.map(build,names):print(json.dumps(result),flush=True)
