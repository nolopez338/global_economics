from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
root=Path(__file__).parent
groups={
 "locators":([7,9,11,13,15,17,19,25,27,29,31,33,35,37,39,41,48,50],450,3),
 "opening-zooms":([8,10,12,14,16,18,20],1000,2),
 "closing-zooms":([26,28,30,32,34,36,38],1000,2),
 "small-and-area":([1,6,40,42,43,46,49,51],1000,2)
}
output=root/'inspection'
output.mkdir(exist_ok=True)
for variant,folder in [('enabled',root/'verified/enabled/render'),('disabled',root/'verified/disabled/render'),('grayscale',root/'verified/grayscale')]:
 for group,(pages,width,columns) in groups.items():
  images=[]
  for page in pages:
   path=folder/f'page-{page:02}.png'
   im=Image.open(path).convert('RGB')
   height=round(im.height*width/im.width)
   im=im.resize((width,height))
   tile=Image.new('RGB',(width,height+26),'white')
   tile.paste(im,(0,26))
   ImageDraw.Draw(tile).text((8,5),f'{variant} / page {page}',fill='black')
   images.append(tile)
  height=images[0].height
  sheet=Image.new('RGB',(columns*width,((len(images)+columns-1)//columns)*height),'#dddddd')
  for i,im in enumerate(images): sheet.paste(im,((i%columns)*width,(i//columns)*height))
  sheet.save(output/f'{variant}-{group}.png')
print('Created 12 inspection sheets from final native renders')

