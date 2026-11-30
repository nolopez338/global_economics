"""Check this activity's settled PDF destinations and highlight content parity."""
from pathlib import Path
from pypdf import PdfReader
import pypdfium2 as pdfium
from collections import Counter
import re,json
base=Path(__file__).parent
variants=[('enabled',base/'final-enabled/G10_T2_L1_C4_practice_activity.pdf',base/'final-enabled/G10_T2_L1_C4_practice_activity.aux'),('disabled',base/'final-disabled/disabled.pdf',base/'final-disabled/disabled.aux')]
result={}; texts=[]
for name,pdf,aux in variants:
    r=PdfReader(pdf); nd=r.named_destinations
    count=0
    for p in r.pages:
        for ref in p.get('/Annots',[]):
            a=ref.get_object()
            if a.get('/Subtype')!='/Link': continue
            dest=a.get('/Dest')
            if dest is None and a.get('/A',{}).get('/S')=='/GoTo': dest=a['/A']['/D']
            if dest is not None:
                assert isinstance(dest,str) and dest in nd, (name,dest)
                assert 0<=r.get_destination_page_number(nd[dest])<len(r.pages)
                count+=1
    targets=[]
    for line in aux.read_text().splitlines():
        m=re.match(r'\\newlabel\{((?:sol|diag):c4-[^}]+)\}\{\{[^}]*\}\{(\d+)\}.*\}\{([^}]+)\}\{\}\}',line)
        if m:
            label,page,dest=m[1],int(m[2]),m[3]
            assert dest in nd and r.get_destination_page_number(nd[dest])+1==page
            targets.append(dict(label=label,page=page,destination=dest))
    assert len([t for t in targets if t['label'].startswith('sol:')])==16
    assert len([t for t in targets if t['label'].startswith('diag:')])==17
    d=pdfium.PdfDocument(pdf); content=[]
    for i in range(len(d)):
        page=d[i]; tp=page.get_textpage(); t=tp.get_text_range()
        t=re.sub(r'\s*'+str(i+1)+r'\s*$', '', t).replace('\ufffe','')
        content.append(re.sub(r'\s+','',t))
        tp.close(); page.close()
    d.close()
    texts.append(''.join(content))
    result[name]=dict(pages=len(r.pages),resolved_internal_links=count,targets=targets)
print('Enabled-only glyph counts:',Counter(texts[0])-Counter(texts[1])); print('Disabled-only glyph counts:',Counter(texts[1])-Counter(texts[0]))
assert Counter(texts[0])==Counter(texts[1]), 'Highlight variant glyph content differs; inspect extraction.'
result['highlight_glyph_content']='identical character multiset after removing whitespace, page footers and four enabled-only U+FFFE extraction markers'
(base/'pdf-validation.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:{a:b for a,b in v.items() if a!='targets'} for k,v in result.items() if isinstance(v,dict)},indent=2))
print('PASS: all internal links resolve, all 33 C4 solution/diagram targets match settled page destinations; highlight glyph content is retained.')
