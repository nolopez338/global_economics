"""Renderiza todas las páginas PDF con Poppler y crea láminas de revisión de 2 páginas."""
from pathlib import Path
from PIL import Image, ImageDraw
import subprocess, tempfile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/verificacion'
OUT.mkdir(exist_ok=True)
for pdf in sorted((ROOT/'evidencias').rglob('*.pdf')):
 with tempfile.TemporaryDirectory(prefix='asistencia-pdf-') as temp:
  prefix=Path(temp)/'p'
  subprocess.run(['pdftoppm','-r','85','-png',str(pdf),str(prefix)],check=True,capture_output=True)
  pages=sorted(Path(temp).glob('p-*.png'),key=lambda p:int(p.stem.split('-')[-1]))
  for start in range(0,len(pages),2):
   ims=[Image.open(p).convert('RGB') for p in pages[start:start+2]]
   sheet=Image.new('RGB',(sum(im.width for im in ims)+30*(len(ims)+1),max(im.height for im in ims)+70),'#dce4ed')
   d=ImageDraw.Draw(sheet); x=30
   for k,im in enumerate(ims):
    d.text((x,10),f'{pdf.stem} / página {start+k+1}',fill='black');sheet.paste(im,(x,40));x+=im.width+30
   sheet.save(OUT/f'{pdf.stem}-revision-{start//2+1:02}.png')
  print(pdf.name,':',len(pages),'páginas renderizadas')
