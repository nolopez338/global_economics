from pathlib import Path
from PIL import Image,ImageDraw
p=Path(__file__).parent/'review-enabled'
items=list(p.glob('overlay-*.png'))
items.sort(key=lambda x:int(x.stem.rsplit('-',1)[1]))
for start in range(0,len(items),9):
 sheet=Image.new('RGB',(1500,909),'#ddd')
 for j,f in enumerate(items[start:start+9]):
  im=Image.open(f).resize((500,281));tile=Image.new('RGB',(500,303),'white');tile.paste(im,(0,22))
  ImageDraw.Draw(tile).text((8,4),f.stem,fill='black');sheet.paste(tile,((j%3)*500,(j//3)*303))
 sheet.save(p/f'overlays-{start//9+1}.png')
print(f'Prepared {len(items)} first/middle overlay views.')
