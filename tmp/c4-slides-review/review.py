from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import re,sys
base=Path(sys.argv[1])
nav=(base/'build/lesson.nav').read_text()
frames=[tuple(map(int,m)) for m in re.findall(r'\\beamer@framepages\s*\{(\d+)\}\{(\d+)\}',nav)]
pages=[b for a,b in frames]
if len(sys.argv)>2: pages=list(range(1,55))
for start in range(0,len(pages),9):
    chosen=pages[start:start+9]
    canvas=Image.new('RGB',(1500,3*310),'#cccccc');draw=ImageDraw.Draw(canvas)
    for i,n in enumerate(chosen):
        im=Image.open(base/f'page-{n:02d}.png').convert('RGB'); im.thumbnail((495,280))
        x=(i%3)*500;y=(i//3)*310
        canvas.paste(im,(x,y+22));draw.text((x+5,y+3),f'PDF page {n}',fill='black')
    canvas.save(base/f'contact-{start//9}.png')
print(frames)
