from pathlib import Path
import json,re
import pdfplumber,pypdfium2 as pdfium
from PIL import Image,ImageDraw

p=Path(__file__).resolve().parent
pdf=p/'build/G10_T2_L1_C1C2_exam_solution_1_1.pdf'
out=p/'table-review'; out.mkdir(exist_ok=True)
patterns=[r'^N Calculation X$',r'^Registration Keep probability',r'^Ordered outcome ',r'^Complete outcomes ',r'^Category Given probability',r'^Cutoff interval',r'Jump = point mass',r'^Outcome Supplied relationship',r'^Named outcome Outcome probability',r'^Relationship Numerical check',r'Subset count Probability',r'^Outcomes x ',r'^Outcome Probability product',r'^U.*U.*0 3 8$']
records=[]; images=[]
doc=pdfium.PdfDocument(pdf)
with pdfplumber.open(pdf) as layout:
    for i,page in enumerate(layout.pages):
        rules=[l for l in page.lines if abs(l['y0']-l['y1'])<.01 and l['linewidth']>.8]
        for line in page.extract_text_lines():
            if not any(re.search(pattern,line['text']) for pattern in patterns): continue
            above=[l for l in rules if l['top']<line['top'] and line['top']-l['top']<12]
            if not above: continue
            top=max(above,key=lambda l:l['top'])
            below=[l for l in rules if l['top']>line['bottom'] and abs(l['x0']-top['x0'])<1 and abs(l['x1']-top['x1'])<1]
            if not below: continue
            bottom=min(below,key=lambda l:l['top'])
            box=(max(0,top['x0']-8),max(0,top['top']-5),min(page.width,top['x1']+8),bottom['top']+7)
            bitmap=doc[i].render(scale=2)
            crop=bitmap.to_pil().convert('RGB').crop(tuple(round(v*2) for v in box)); bitmap.close()
            name=f'table-{len(records)+1:02}-page-{i+1:02}.png'; crop.save(out/name)
            label=Image.new('RGB',(max(1000,crop.width),crop.height+30),'white')
            ImageDraw.Draw(label).text((6,6),f'Table {len(records)+1} / page {i+1}: {line["text"]}',fill='black')
            label.paste(crop,(0,30)); images.append(label)
            chars=[c for c in page.chars if c['top']>line['bottom'] and c['bottom']<bottom['top'] and top['x0']<=c['x0']<=top['x1']]
            anchors={}
            for c in chars:
                if c['text'] in ['=','≈','+','−','<','≤','≥']:
                    anchors.setdefault(c['text'],{}).setdefault(str(round(c['x0'],2)),[]).append(round(c['top'],2))
            records.append({'page':i+1,'header':line['text'],'box':box,'image':name,'anchors':anchors})
doc.close()
board=[]; height=0; boardno=0
def flush():
    global board,height,boardno
    if not board:return
    boardno+=1; w=max(im.width for im in board)
    output=Image.new('RGB',(w,height),'#dddddd'); y=0
    for im in board: output.paste(im,(0,y)); y+=im.height+15
    output.save(out/f'board-{boardno:02}.png'); board=[];height=0
for im in images:
    if height+im.height+15>1300:flush()
    board.append(im);height+=im.height+15
flush()
(out/'tables.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print(f'{len(records)} table crops on {boardno} review boards')
for n,r in enumerate(records,1):
    counts={key:{x:len(ys) for x,ys in xs.items()} for key,xs in r['anchors'].items()}
    print(n,r['page'],r['header'],json.dumps(counts))
