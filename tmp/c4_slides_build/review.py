from pathlib import Path
import re,json,sys
import pypdfium2 as pdfium
from PIL import Image,ImageDraw,ImageOps
base=Path(__file__).parent
variant=sys.argv[1] if len(sys.argv)>1 else 'enabled'
pdf=base/({'enabled':'final-enabled','gray':'final-gray','disabled':'final-disabled'}[variant]+'/build/lesson.pdf')
nav=pdf.with_suffix('.nav').read_text()
ranges=[tuple(map(int,m)) for m in re.findall(r'\\beamer@framepages\s*\{(\d+)\}\{(\d+)\}',nav)]
inv=json.loads((base/'inventory.json').read_text())
assert len(ranges)==len(inv['frames'])==41
out=base/('review-'+variant);out.mkdir(exist_ok=True)
doc=pdfium.PdfDocument(pdf)
tiles=[]
for i,((first,last),f) in enumerate(zip(ranges,inv['frames']),1):
 page=doc[last-1]; bm=page.render(scale=2.7);im=bm.to_pil().convert('RGB')
 if variant=='gray':im=ImageOps.grayscale(im).convert('RGB')
 im.save(out/f'frame-{i:02d}-{f["id"]}.png');bm.close();page.close()
 thumb=im.resize((800,450));tile=Image.new('RGB',(800,478),'white');tile.paste(thumb,(0,28))
 ImageDraw.Draw(tile).text((8,6),f'Frame {i}: {f["id"]}, PDF {first}-{last}',fill='black');tiles.append(tile)
 if len(tiles)==6 or i==len(ranges):
  sheet=Image.new('RGB',(1600,1434),'#ddd')
  for j,t in enumerate(tiles):sheet.paste(t,((j%2)*800,(j//2)*478))
  sheet.save(out/f'sheet-{(i-1)//6+1:02d}.png');tiles=[]
# Every early/middle overlay is available for risk review, full size.
for i,((first,last),f) in enumerate(zip(ranges,inv['frames']),1):
 if last==first:continue
 for p in sorted({first,(first+last)//2}):
  page=doc[p-1];bm=page.render(scale=2.7);im=bm.to_pil().convert('RGB')
  if variant=='gray':im=ImageOps.grayscale(im).convert('RGB')
  im.save(out/f'overlay-{f["id"]}-{p}.png');bm.close();page.close()
(base/f'pages-{variant}.json').write_text(json.dumps([dict(frame=i+1,id=f['id'],first=a,last=b) for i,((a,b),f) in enumerate(zip(ranges,inv['frames']))],indent=2))
print(f'{variant}: {len(ranges)} logical frames, {len(doc)} PDF pages; rendered all final frames and early/middle overlays.')
