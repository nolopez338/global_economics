"""C4-specific final build, destination and diagram-anchor audit."""
from pathlib import Path
from pypdf import PdfReader
import re,json,hashlib
base=Path(__file__).resolve().parent
root=base.parents[1]
source=(root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex').read_text(encoding='utf-8')
disabled=(base/'disabled.tex').read_text(encoding='utf-8-sig')
assert disabled.strip()==source.replace('% \\GTenHighlightsfalse % Uncomment to disable instructional highlights.','\\GTenHighlightsfalse % Isolated review variant.').strip()
summary={}
for edition,stem in [('enabled','G11_T2_L1_C4_practice'),('disabled','disabled')]:
    folder=base/edition
    log=(folder/(stem+'.log')).read_text(encoding='utf-8',errors='replace')
    assert not re.search(r'Overfull|Underfull|Warning|^!|Missing character',log,re.M)
    reader=PdfReader(folder/(stem+'.pdf'))
    assert len(reader.pages)==53
    assert all(abs(float(p.mediabox.width)-612)<.01 and abs(float(p.mediabox.height)-792)<.01 for p in reader.pages)
    destinations=reader.named_destinations
    for name,d in destinations.items():
        assert 0<=reader.get_destination_page_number(d)<53,name
    links=0
    for p in reader.pages:
        for a in p.get('/Annots',[]):
            a=a.get_object();action=a.get('/A',{})
            if action.get('/S')=='/GoTo':
                assert action['/D'] in destinations,action
                links+=1
    aux=(folder/(stem+'.aux')).read_text(encoding='utf-8',errors='replace')
    maps={};checked=0
    for line in aux.splitlines():
        if not line.startswith('\\newlabel{'):continue
        label=re.match(r'\\newlabel\{([^}]+)\}',line)[1]
        fields=re.findall(r'\}\{([^{}]*)\}',line)
        # Page and hyperlink destination are reliably the second and fourth
        # outer fields; titles can contain nested math braces, so isolate the
        # numeric page and final destination directly.
        page=re.search(r'^\\newlabel\{[^}]+\}\{\{[^}]*\}\{(\d+)\}',line)
        target=re.search(r'\}\{([^{}]+)\}\{\}\}$',line)
        assert page and target,label
        assert reader.get_destination_page_number(destinations[target[1]])+1==int(page[1]),label
        checked+=1
        if label.startswith('diag:c4-map-'):maps[label]=int(page[1])
    assert checked==56 and len(maps)==24
    summary[edition]=dict(pages=53,labels=checked,named_destinations=len(destinations),internal_links=links,map_pages=maps,pdf_sha256=hashlib.sha256((folder/(stem+'.pdf')).read_bytes()).hexdigest())
(base/'delivery-audit.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
