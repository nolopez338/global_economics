"""Task-specific four-poster evidence; no document modifications."""
from pathlib import Path
import json, sys
import numpy as np
import pdfplumber, pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image, ImageChops

root = Path(__file__).resolve().parent
name = sys.argv[1]
path = Path(sys.argv[2]) if len(sys.argv)>2 else root / (name+'.pdf')
out = root/name
out.mkdir(exist_ok=True)
doc = pdfium.PdfDocument(str(path))
reader = PdfReader(path)
report = []
with pdfplumber.open(path) as vector:
    for i, (p, vp) in enumerate(zip(doc, vector.pages)):
        im = p.render(scale=3).to_pil().convert('RGB')
        a=np.array(im)
        # All visible colors, including pale highlights and antialiased edges.
        mask=np.min(a,axis=2)<248
        yy,xx=np.where(mask)
        bounds=[int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)]
        mm=25.4/216
        edges=[e for e in vp.edges if e['x1']-e['x0']>580]
        right=max(e['x1'] for e in edges)
        sizes=[float(reader.pages[i].mediabox.width),float(reader.pages[i].mediabox.height)]
        identifier=['A-1','A-2','B-1','B-2'][i]
        assert sizes==[612,936],sizes
        assert identifier in reader.pages[i].extract_text()
        entry={'page':identifier,'size_pt':sizes,'ink_px':bounds,
               'top_mm':bounds[1]*mm,'bottom_mm':(im.height-bounds[3])*mm,
               'right_rule_mm':(612-right)*25.4/72,
               'right_ink_mm':(im.width-bounds[2])*mm,
               'left_ink_mm':bounds[0]*mm,
               'glyph_top_pt':min(c['top'] for c in vp.chars),
               'glyph_bottom_pt':max(c['bottom'] for c in vp.chars),
               'full_width_rules_pt':sorted(set(round(e['top'],3) for e in edges))}
        hi=p.render(scale=6).to_pil().convert('RGB')
        r,g,b=hi.split()
        ink=ImageChops.darker(ImageChops.darker(r,g),b).point(lambda x:255 if x<248 else 0)
        hb=ink.getbbox()
        entry['ink_432dpi_px']=list(hb)
        entry['top_432dpi_mm']=hb[1]*25.4/432
        entry['bottom_432dpi_mm']=(hi.height-hb[3])*25.4/432
        entry['right_432dpi_mm']=(hi.width-hb[2])*25.4/432
        entry['max_margin_error_mm']=max(abs(entry['top_432dpi_mm']-entry['right_rule_mm']),abs(entry['bottom_432dpi_mm']-entry['right_rule_mm']))
        hi.close()
        report.append(entry)
        im.save(out/f'page-{i+1}.png')
        im.resize((765,1170)).save(out/f'full-{i+1}.png')
        # Three readable full-width strips retain every visible element.
        for j,(lo,hi) in enumerate([(0,1000),(900,1900),(1800,2808)]):
            im.crop((0,lo,1836,hi)).save(out/f'detail-{i+1}-{j+1}.png')
assert len(doc)==4
(out/'measurements.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
