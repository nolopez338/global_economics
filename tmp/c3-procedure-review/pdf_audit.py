"""G11 T2 C3-specific link, source-variant and PDF content checks."""
from pathlib import Path
import re, json
from pypdf import PdfReader

base=Path(__file__).resolve().parent
source=base.parents[1]/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C3_practice.tex'
actual=source.read_text(encoding='utf-8')
off=(base/'c3-off.tex').read_text(encoding='utf-8-sig')
assert actual.replace('% \\GTenHighlightsfalse % Uncomment to disable instructional highlights.',
                      '\\GTenHighlightsfalse % Isolated validation variant.').strip()==off.strip()
print('Variant source: identical mathematics, labels, values, units, notes, and connections; only highlight switch differs')
records={}
for name,pdf,aux in [('off',base/'disabled/c3-off.pdf',base/'disabled/c3-off.aux'),
                     ('on',base/'enabled-final/G11_T2_L1_C3_practice.pdf',base/'enabled-final/G11_T2_L1_C3_practice.aux')]:
    if name=='on' and not (base/'enabled-final-output.txt').read_text(errors='replace').rstrip().endswith('= (437,65001)'): continue
    reader=PdfReader(pdf)
    dest=reader.named_destinations
    targets=0
    for page in reader.pages:
        for ref in page.get('/Annots',[]):
            annot=ref.get_object(); a=annot.get('/A',{})
            d=annot.get('/Dest')
            if a.get('/S')=='/GoTo': d=a.get('/D')
            if d is None: continue
            if isinstance(d,str): assert d in dest, (name,d)
            targets+=1
    labels={}
    for label in ['toc','sec:c3-introduction','sec:notation-and-procedure','sec:general-worked','sec:advanced',
                  'subsec:c3-transport-example','subsec:c3-quick-check',
                  'prob:c3-1','prob:c3-2','prob:c3-3','prob:c3-5',
                  'sol:c3-1-a','sol:c3-1-b','sol:c3-2-a','sol:c3-2-b','sol:c3-3','sol:c3-5',
                  'diag:c3-size-detail','diag:c3-confidence-detail','diag:c3-graph-detail',
                  'diag:c3-design-detail','diag:c3-budget-detail','diag:c3-symbolic',
                  'diag:c3-1-a','diag:c3-1-b','diag:c3-2-a','diag:c3-2-b','diag:c3-3','diag:c3-5']:
        line=next(l for l in aux.read_text(encoding='utf-8').splitlines() if l.startswith('\\newlabel{'+label+'}'))
        anchor=re.search(r'\{([^{}]+)\}\{\}\}$',line)[1]
        assert anchor in dest,(name,label,anchor)
        n=reader.get_destination_page_number(dest[anchor])+1
        assert 1<=n<=len(reader.pages)
        labels[label]=n
    text='\n'.join(p.extract_text() for p in reader.pages)
    for v in ['6.582','4.340','4.652','2.250','70.660','79.340','8.680','100.400','132.880','25.760']:
        assert v in text,(name,v)
    records[name]={'pages':len(reader.pages),'named_destinations':len(dest),'internal_link_annotations':targets,'anchor_pages':labels}
    print(name, json.dumps(records[name]))
(base/'pdf-audit.json').write_text(json.dumps(records,indent=2))
