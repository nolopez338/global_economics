"""Task-specific C1 review collages; consumes existing full-page review renders."""
from pathlib import Path
import importlib.util, re, json
from PIL import Image, ImageDraw
from pypdf import PdfReader

root=Path(__file__).resolve().parents[2]
review=Path(__file__).parent
spec=importlib.util.spec_from_file_location('links',root/'.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py')
links=importlib.util.module_from_spec(spec);spec.loader.exec_module(links)
ids=['intro-given','intro-independent','symbolic-given','symbolic-independent','symbolic-normalization','symbolic-waiting']
ids += [f'{name}-{i}' for name in ['grouping','payment','claims','investment','sale','notebooks','finite','infinite','calls','delivery'] for i in (1,2,3)]
regions={}
for mode,job in [('enabled','G10_T2_L1_C1_practice_activity'),('disabled','disabled')]:
    build=review/('final-'+mode)
    reader=PdfReader(build/(job+'.pdf'))
    labels={}
    for line in (build/(job+'.aux')).read_text(encoding='utf-8').splitlines():
        if not line.startswith(r'\newlabel{map'):continue
        name,pos=links.tex_group(line,len(r'\newlabel'))
        data,_=links.tex_group(line,pos)
        fields=[];pos=0
        while pos<len(data) and data[pos]=='{':
            v,pos=links.tex_group(data,pos);fields.append(v)
        labels[name]=reader.named_destinations[fields[3]]
    regions[mode]={}
    for mapid in ids:
        top=labels['map:c1-'+mapid];bottom=labels['mapend:c1-'+mapid]
        page=reader.get_destination_page_number(top)+1
        assert page==reader.get_destination_page_number(bottom)+1,(mode,mapid,'split map')
        h=float(reader.pages[page-1].mediabox.height)
        regions[mode][mapid]={'page':page,'top':max(0,h-float(top.top)-10),'bottom':min(h,h-float(bottom.top)+8)}
        variants=[mode]+(['grayscale'] if mode=='enabled' else [])
        for variant in variants:
            img=Image.open(review/(variant+'-render')/f'page-{page:03}.png').convert('RGB')
            factor=img.height/h
            box=regions[mode][mapid]
            crop=img.crop((20,int(box['top']*factor),img.width-20,int(box['bottom']*factor)))
            tile=Image.new('RGB',(crop.width,crop.height+24),'white');tile.paste(crop,(0,24))
            ImageDraw.Draw(tile).text((5,5),f'{mapid} | {variant} | PDF page {page}',fill='black')
            out=review/'diagram-crops';out.mkdir(exist_ok=True)
            tile.save(out/f'{mapid}-{variant}.png')
(review/'diagram-regions.json').write_text(json.dumps(regions,indent=2),encoding='utf-8')
out=review/'diagram-collages';out.mkdir(exist_ok=True)
for start in range(0,30,3):
    chunks=[]
    for mapid in ids[6+start:6+start+3]:
        for mode in ('enabled','disabled','grayscale'):
            chunks.append(Image.open(review/'diagram-crops'/f'{mapid}-{mode}.png').convert('RGB'))
    collage=Image.new('RGB',(max(im.width for im in chunks),sum(im.height for im in chunks)+12*(len(chunks)-1)),'#dddddd')
    y=0
    for im in chunks:collage.paste(im,(0,y));y+=im.height+12
    collage.save(out/f'worked-{start//3+1:02}.png')
print('Prepared 108 labeled diagram crops and 10 worked-problem collages.')
