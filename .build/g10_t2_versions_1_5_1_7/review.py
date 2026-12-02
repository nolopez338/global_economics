from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, json, sys, importlib.util
from PIL import Image, ImageDraw
import pypdfium2 as pdfium
from pypdf import PdfReader
ROOT=Path.cwd();WORK=ROOT/'.build/g10_t2_versions_1_5_1_7';DEST=ROOT/'book/grade10/term_2/4-learning_evidences'
names=[f'G10_T2_L1_C1C2_exam_1_{v}' for v in range(1,8)]+[f'G10_T2_L1_C1C2_exam_solution_1_{v}' for v in (5,6,7)]
def render(name):
    path=WORK/name/(name+'.pdf');out=WORK/'review'/name;out.mkdir(parents=True,exist_ok=True)
    # Poppler is the primary renderer; PDFium independently extracts text/bounds.
    subprocess.run(['pdftoppm','-r','90','-png',str(path),str(out/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    images=sorted(out.glob('page-*.png'));doc=pdfium.PdfDocument(path);reader=PdfReader(path)
    errors=[];texts=[];rects=[]
    for i,page in enumerate(doc):
        textpage=page.get_textpage();text=textpage.get_text_range();texts.append(text)
        for j in range(textpage.count_rects()):
            x0,y0,x1,y1=textpage.get_rect(j)
            if x0<-1 or x1>page.get_width()+1 or y0<-1 or y1>page.get_height()+1:errors.append((i+1,j,[x0,y0,x1,y1]))
        textpage.close();page.close()
    assert not errors,(name,errors)
    if 'solution' not in name:
        v=name[-1];assert f'VERSION 1.{v}' in texts[0]
        assert len(doc)==4 and 'Response sheet 1 of 2' in texts[2] and 'Response sheet 2 of 2' in texts[3]
    else:
        assert len(doc)==27 and f'VERSION 1.{name[-1]}' in texts[0]
    for start in range(0,len(images),6):
        sheet=Image.new('RGB',(1500,1350),'#dedede');draw=ImageDraw.Draw(sheet)
        for j,f in enumerate(images[start:start+6]):
            with Image.open(f) as im:im=im.convert('RGB');im.thumbnail((500,645));sheet.paste(im,((j%3)*500,(j//3)*675+26))
            draw.text(((j%3)*500+8,(j//3)*675+7),f'{name.replace("G10_T2_L1_C1C2_","")} / page {start+j+1}',fill='black')
        sheet.save(out/f'sheet-{start//6+1:02}.png')
    boxes=[list(map(float,p.mediabox)) for p in reader.pages]
    assert all(b==[0.,0.,612.,792.] for b in boxes)
    return dict(name=name,pages=len(doc),page_bounds_ok=True,letter_portrait=True,rendered_pages=len(images),contact_sheets=(len(images)+5)//6)
if __name__=='__main__':
    if '--old-only' in sys.argv:names=names[:4]
    results=[render(name) for name in names]
    (WORK/'render_results.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
