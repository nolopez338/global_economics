import pdfplumber,json,re
from pathlib import Path
from itertools import groupby
from lxml import etree as E
out=[]
with pdfplumber.open('tmp/az_form_rebuild/word-baseline.pdf') as f:
    for i,p in enumerate(f.pages):
        lines=[]
        for top,g in groupby(p.chars,key=lambda c:round(c['top'],2)):
            cs=list(g)
            if ''.join(c['text'] for c in cs).strip():
                lines.append({'text':''.join(c['text'] for c in cs),'x':cs[0]['x0'],'font':cs[0]['fontname'],'size':cs[0]['size'],'top':cs[0]['top'],'bottom':cs[0]['bottom']})
        data={'page':i+1,'textlines':lines,
              'rects':[{k:r[k] for k in ['x0','top','x1','bottom','width','height','non_stroking_color']} for r in p.rects],
              'images':[{k:r[k] for k in ['x0','top','x1','bottom','width','height']} for r in p.images]}
        out.append(data)
        print('PAGE',i+1,'IMAGES',data['images'],'TEXT',json.dumps(lines,ensure_ascii=False),'RECTS',data['rects'][:30])
Path('tmp/az_form_rebuild/measurements.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
x=E.parse('book/preamble/logo_wire.svg')
print('SVG tags',set(E.QName(e).localname for e in x.iter() if isinstance(e.tag,str)))
print('commands',set(re.findall('[a-zA-Z]', ''.join(x.getroot().xpath('//@d')))))
