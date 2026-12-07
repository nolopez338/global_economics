"""C2-specific 43-map/12-comparison reading-size review panels."""
from pathlib import Path
import json, sys
import pypdfium2 as pdfium
from PIL import Image, ImageOps, ImageDraw

base=Path(__file__).resolve().parent
mode=sys.argv[1]
build=base/('enabled-clean' if mode in ('enabled','grayscale') else mode)
images=base/mode/'render-verified'
out=base/mode/'panels'; out.mkdir(exist_ok=True)
doc=pdfium.PdfDocument(build/'G10_T2_L1_C2_practice_activity.pdf')
panels=[]; inventory=[]
for page_number in range(len(doc)):
    page=doc[page_number]; text=page.get_textpage(); width,height=page.get_size()
    starts=[]
    for marker in ['Detailed map:', 'Symbolic map:', 'Task 1 summary:', 'Task 2 summary:',
                   'Task 1 intermediate summary:', 'Representation summary:', 'Correspondence summary:',
                   'Connecting the PMF and CDF']:
        search=text.search(marker)
        while (hit:=search.get_next()) is not None:
            box=text.get_charbox(hit[0]); starts.append((height-box[3],marker))
    starts.sort()
    image=Image.open(images/f'page-{page_number+1:03}.png').convert('RGB')
    for index,(top,marker) in enumerate(starts):
        bottom=height-30
        if index+1<len(starts):bottom=min(bottom,starts[index+1][0]-5)
        # End the graph panel before the reading prose, while retaining legend.
        for boundary in (['How to read the stacked graphs.'] if marker=='Connecting the PMF and CDF' else
                         ['1.2 Introductory example 2:', 'C2-2 Task 2']):
            search=text.search(boundary)
            while (hit:=search.get_next()) is not None:
                y=height-text.get_charbox(hit[0])[3]
                if y>top+8:bottom=min(bottom,y-5)
        scale=image.height/height
        clip=image.crop((15,max(0,int((top-6)*scale)),image.width-15,int(bottom*scale)))
        # Trim only trailing white space; do not scale any mathematics or lines.
        content=ImageOps.invert(clip.convert('L')).point(lambda p:255 if p>35 else 0).getbbox()
        if content:clip=clip.crop((0,0,clip.width,min(clip.height,content[3]+8)))
        tile=Image.new('RGB',(clip.width,clip.height+24),'white');tile.paste(clip,(0,24))
        ImageDraw.Draw(tile).text((4,4),f'{mode}, page {page_number+1}: {marker}',fill='black')
        tile.save(out/f'panel-{len(panels)+1:03}.png')
        inventory.append({'panel':len(panels)+1,'page':page_number+1,'marker':marker})
        panels.append(tile)
    text.close();page.close()
assert len(panels)==55,(mode,len(panels))
for offset in range(0,len(panels),4):
    selected=panels[offset:offset+4]
    cell_w=max(p.width for p in selected)+10
    heights=[max(p.height for p in selected[row:row+2])+12 for row in range(0,len(selected),2)]
    sheet=Image.new('RGB',(2*cell_w,sum(heights)),'white')
    for i,panel in enumerate(selected):
        sheet.paste(panel,((i%2)*cell_w,sum(heights[:i//2])))
    sheet.save(out/f'sheet-{offset//4+1:03}.png')
(out/'inventory.json').write_text(json.dumps(inventory,indent=2))
print(mode,': 55 diagram panels at original render scale; 14 reading sheets.')
