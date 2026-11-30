"""This task's fixed C4 PDF inventory and image review artifacts (not a general validator)."""
from pathlib import Path
import json,re
from collections import Counter
import pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image,ImageDraw,ImageOps
here=Path(__file__).parent
paths={'on':here/'final-build/G11_T2_L1_C4_practice.pdf','off':here/'off/c4-off.pdf'}
docs={k:pdfium.PdfDocument(p) for k,p in paths.items()}
out=here/'panels'; out.mkdir(exist_ok=True)
inventories={}
for mode,doc in docs.items():
    inventory=[]
    for pageidx in range(len(doc)):
        page=doc[pageidx]
        frames=[]
        for obj in page.get_objects():
            if obj.type!=2: continue
            l,b,r,t=obj.get_bounds()
            if 130<r-l<270 and 110<t-b<450:
                frames.append((l,b,r,t))
        groups={}
        for frame in frames:
            key=(round(frame[1],1),round(frame[3],1))
            groups.setdefault(key,[]).append(frame)
        for key,items in sorted(groups.items(),key=lambda kv:-kv[0][1]):
            if len(items)<2: continue
            l=min(v[0] for v in items); b=min(v[1] for v in items)
            r=max(v[2] for v in items); t=max(v[3] for v in items)
            assert 40<l<50 and 560<r<570,(pageidx,l,r)
            # Render at 110 dpi; retain title and clearance surrounding the rectangle.
            scale=110/72
            bitmap=page.render(scale=scale)
            im=bitmap.to_pil().convert('RGB')
            crop=im.crop((int((l-4)*scale),int((page.get_height()-t-20)*scale),int((r+4)*scale),int((page.get_height()-b+12)*scale)))
            ordinal=len(inventory)+1
            crop.save(out/f'{mode}-{ordinal:02}.png')
            inventory.append(dict(panel=ordinal,page=pageidx+1,bounds=[l,b,r,t],stages=len(items)))
            bitmap.close()
        page.close()
    assert len(inventory)==48,(mode,len(inventory))
    inventories[mode]=inventory
for i,(a,b) in enumerate(zip(inventories['on'],inventories['off']),1):
    assert a['stages']==b['stages']
    aimg=Image.open(out/f'on-{i:02}.png').convert('RGB')
    bimg=Image.open(out/f'off-{i:02}.png').convert('RGB')
    gimg=ImageOps.grayscale(aimg).convert('RGB')
    imgs=[aimg,bimg,gimg]
    # Side-by-side at the original render size: no whole-diagram shrinking.
    w=max(im.width for im in imgs); h=max(im.height for im in imgs)
    triptych=Image.new('RGB',(3*w,h+28),'white')
    draw=ImageDraw.Draw(triptych)
    for j,(im,caption) in enumerate(zip(imgs,['Highlights on','Highlights off','Grayscale'])):
        triptych.paste(im,(j*w,28))
        draw.text((j*w+5,7),f'{i:02}: {caption}; page {a["page"] if j!=1 else b["page"]}',fill='black')
    triptych.save(out/f'review-{i:02}.png')

# C4-specific link expectations, derived from its unchanged labels and final aux.
reader=PdfReader(paths['on']); names=reader.named_destinations
aux=(here/'final-build/G11_T2_L1_C4_practice.aux').read_text(encoding='utf-8')
labels={m[1]:(int(m[2]),m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{[^}]*\}\{(\d+)\}\{[^\n]*?\}\{([^}]+)\}\{\}\}',aux)}
src=(here/'original.tex').read_text(encoding='utf-8')
expected=re.findall(r'\\label\{([^}]+)\}',src)+['diag:intro-forward','diag:intro-n','diag:intro-sd','diag:intro-rounded','diag:symbolic-families','diag:symbolic-rounded']
for label in expected:
    assert label in labels,label
    page,target=labels[label]
    assert target in names,(label,target)
    assert reader.get_destination_page_number(names[target])==page-1,(label,page,target)
links=[]
for i,page in enumerate(reader.pages):
    for ref in page.get('/Annots',[]):
        annot=ref.get_object()
        if annot.get('/Subtype')!='/Link': continue
        target=annot.get('/Dest')
        action=annot.get('/A')
        if action and action.get('/S')=='/GoTo': target=action.get('/D')
        if isinstance(target,str):
            assert target in names,(i+1,target)
            destpage=reader.get_destination_page_number(names[target])+1
            links.append(dict(page=i+1,target=target,destination_page=destpage))
final_source=(here.parents[1]/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex').read_text(encoding='utf-8')
referenced=set(re.findall(r'\\hyperref\[([^]]+)\]',final_source))
referenced.update(label for label in expected if label.startswith(('sol:','prob:')))
referenced.update(['toc','sec:general-worked','sec:advanced','sec:notation-and-procedure'])
for label in referenced:
    assert any(v['target']==labels[label][1] for v in links),label
outline=[]
def walk(entries):
    for item in entries:
        if isinstance(item,list): walk(item)
        else: outline.append(item.title)
walk(reader.outline)
assert not any('Evaluated criteria' in name for name in outline)
text={}
for k,doc in docs.items():
    parts=[]
    for i in range(len(doc)):
        page=doc[i]; tp=page.get_textpage()
        # Exclude running folios: highlight layout may change physical pagination.
        parts.append(tp.get_text_bounded(left=0,bottom=45,right=page.get_width(),top=page.get_height()))
        tp.close(); page.close()
    # The contents page has legitimate page-number differences between modes.
    text[k]='\n'.join(parts[1:])
normalized={k:re.sub(r'\s+','',re.sub(r'-\s*\n\s*(?=[a-z])','',v)) for k,v in text.items()}
text_equal=normalized['on']==normalized['off']
characters_equal=Counter(normalized['on'])==Counter(normalized['off'])
differences={
    'enabled_only':dict(Counter(normalized['on'])-Counter(normalized['off'])),
    'disabled_only':dict(Counter(normalized['off'])-Counter(normalized['on']))}
# TeX's large radicals and delimiters have different PDF extraction mappings
# between math styles in the two modes. Do not pretend this is text identity.
# Compare numerical digits independently, and inspect every rendered panel.
digits={k:Counter(c for c in v if c.isdecimal()) for k,v in normalized.items()}
assert digits['on']==digits['off'],'A numerical digit was lost or changed between modes'
report=dict(pages={k:len(d) for k,d in docs.items()},panels=inventories,verified_labels=labels,links=links,outline=outline,normalized_text_equal=text_equal,extracted_character_inventory_equal=characters_equal,extraction_differences=differences,numerical_digit_inventory_equal=True)
(here/'pdf-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(f'PASS: 48 panels in each mode; {len(expected)} expected label targets; {len(links)} internal links; numerical digit inventory identical. Full text extraction equality={text_equal}; radical/delimiter encodings require visual inspection.')
