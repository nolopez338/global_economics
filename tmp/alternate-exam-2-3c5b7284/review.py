from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
p=Path(__file__).resolve().parent
fs=sorted(p.glob('solution-*.png'))
for k in range(0,len(fs),4):
    batch=fs[k:k+4]
    out=Image.new('RGB',(1600,1100*((len(batch)+1)//2)),'#aaa')
    for j,f in enumerate(batch):
        im=ImageOps.pad(Image.open(f),(800,1060),color='white')
        x=(j%2)*800;y=(j//2)*1100
        out.paste(im,(x,y+30))
        ImageDraw.Draw(out).text((x+20,y+8),f.name,fill='black')
    out.save(p/f'review-{k//4+1}.png')
print('Prepared',len(fs),'pages for visual review')
