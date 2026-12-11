from pathlib import Path
import subprocess,sys,os,re,json,hashlib
from concurrent.futures import ThreadPoolExecutor
WORK=Path(__file__).resolve().parent
ROOT=WORK.parents[1]
SRC=ROOT/'book/grade10/term_2/4-learning_evidences'
sys.path.insert(0,str(WORK/'python-packages'))
import pypdf
from PIL import Image,ImageDraw,ImageOps
def build(v,off=False):
    source=SRC/f'G10_T2_L1_C1C2_exam_solution_{v}.tex'
    out=WORK/('off-' if off else 'build-')/v
    out.mkdir(parents=True,exist_ok=True)
    if off:
        # Wrapper stays external; relative project inputs resolve from SRC.
        wrapper=out/source.name
        wrapper.write_text(source.read_text(encoding='utf-8').replace('% \\GTenHighlightsfalse','\\GTenHighlightsfalse'),encoding='utf-8')
        source=wrapper
    log=out/'build-console.txt'
    with log.open('w',encoding='utf-8') as f:
        result=subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error','-outdir='+str(out),str(source)],cwd=SRC,stdout=f,stderr=subprocess.STDOUT)
    print(v,'off' if off else 'on','exit',result.returncode,flush=True)
    return result.returncode
def diagnostics(v,off=False):
    out=WORK/('off-' if off else 'build-')/v
    job=f'G10_T2_L1_C1C2_exam_solution_{v}'
    log=(out/(job+'.log')).read_text(encoding='utf-8',errors='replace')
    matches=[]
    lines=log.splitlines()
    for i,l in enumerate(lines):
        if any(x in l for x in ['Overfull','Underfull','undefined','multiply defined','destination with','Rerun','! ']):matches.append('\n'.join(lines[i:i+5]))
    print('\nVERSION',v,'OFF' if off else 'ON','\n'+'\n'.join(matches))
    if (out/(job+'.pdf')).exists():print('Pages',len(pypdf.PdfReader(out/(job+'.pdf')).pages))
def render(v,off=False):
    import pypdfium2 as pdfium
    out=WORK/('off-' if off else 'build-')/v
    job=f'G10_T2_L1_C1C2_exam_solution_{v}'
    render=out/'render';render.mkdir(exist_ok=True)
    doc=pdfium.PdfDocument(out/(job+'.pdf'))
    tiles=[];sheet=0
    for i,page in enumerate(doc):
        bitmap=page.render(scale=1.5);im=bitmap.to_pil().convert('RGB');im.save(render/f'page-{i+1:03}.png')
        w=560;h=round(im.height*w/im.width)
        tile=Image.new('RGB',(w,h+28),'white');tile.paste(im.resize((w,h)),(0,28));ImageDraw.Draw(tile).text((8,6),f'{v} {"OFF" if off else "ON"} Page {i+1}',fill='black');tiles.append(tile)
        bitmap.close();page.close()
        if len(tiles)==6 or i==len(doc)-1:
            sheet+=1;sh=Image.new('RGB',(w*2,(h+28)*3),'#ddd')
            for j,tile in enumerate(tiles):sh.paste(tile,((j%2)*w,(j//2)*(h+28)))
            sh.save(render/f'sheet-{sheet:03}.png');tiles=[]
    print('Rendered',v,'off' if off else 'on',len(doc),'pages',sheet,'sheets',flush=True);doc.close()
if __name__=='__main__':
    mode=sys.argv[1];vs=[v for v in sys.argv[2:] if v!='off'];off='off' in sys.argv
    if mode=='build':
        with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(lambda v:build(v,off),vs))
    elif mode=='diag':
        for v in vs:diagnostics(v,off)
    elif mode=='render':
        with ThreadPoolExecutor(max_workers=1) as pool:list(pool.map(lambda v:render(v,off),vs))
