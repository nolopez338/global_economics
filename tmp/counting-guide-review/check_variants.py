from pathlib import Path
from pypdf import PdfReader
import re,json
base=Path('tmp/counting-guide-review')
a=PdfReader(base/'binomial_combinations.pdf'); b=PdfReader(base/'disabled/no-highlights.pdf')
assert len(a.pages)==len(b.pages)==43
changes=[]
for i,(p,q) in enumerate(zip(a.pages,b.pages),1):
    sa=re.sub(r'\s+','',p.extract_text()); sb=re.sub(r'\s+','',q.extract_text())
    if sa!=sb: changes.append(i)
assert not changes,changes
r=json.loads((base/'links.json').read_text()); assert not r['errors']
print('All 43 highlights-off pages retain identical text and mathematics after whitespace normalization.')
print('Navigation:',r['internal_links'],'internal links,',r['named_destinations'],'destinations; no errors.')
print('PDF title:',a.metadata.title)
