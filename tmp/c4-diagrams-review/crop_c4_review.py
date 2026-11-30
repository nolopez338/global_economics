"""Make normal-size review crops for the 64 C4 panels' neutral frame fill.

Activity-specific review preparation, not an overlap detector. Input is a directory
of pages rendered by the skill's renderer. It does not alter the PDF or source.
"""
from pathlib import Path
from PIL import Image
import numpy as np
import sys,json
folder=Path(sys.argv[1]); dest=folder/'diagrams'; dest.mkdir(exist_ok=True)
inventory=[]
for p in sorted(folder.glob('page-*.png')):
    im=Image.open(p).convert('RGB'); a=np.asarray(im)
    rows=np.flatnonzero(np.sum(np.all(a==250,axis=2),axis=1)>im.width*.55)
    if not len(rows): continue
    groups=np.split(rows,np.where(np.diff(rows)>20)[0]+1)
    for g in groups:
        if g[-1]-g[0]<80: continue
        box=(10,max(0,int(g[0])-28),im.width-10,min(im.height,int(g[-1])+18))
        filename=f'diagram-{len(inventory)+1:02}.png'
        im.crop(box).save(dest/filename)
        inventory.append(dict(file=filename,page=int(p.stem[-3:]),box=box))
(dest/'inventory.json').write_text(json.dumps(inventory,indent=2))
assert len(inventory)==64, f'Expected 64 C4 panel crops, found {len(inventory)}; inspect grouping manually.'
print('Prepared 64 normal-size panel crops in',dest)
