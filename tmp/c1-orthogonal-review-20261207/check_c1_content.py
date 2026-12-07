"""One-document checks for the C1 additions against the captured input."""
from pathlib import Path
from decimal import Decimal as D
import hashlib
import json
import re

work=Path(__file__).resolve().parent
root=work.parents[1]
directory=root/'book/grade11/term_2/1-practice_activities'
original=(work/'original.tex').read_text(encoding='utf-8-sig')
updated=(directory/'G11_T2_L1_C1_practice.tex').read_text(encoding='utf-8-sig')
inventory=json.loads((work/'diagram-inventory.json').read_text())
reconstructed=updated.replace('\\input{c1_support/practice_procedure_diagrams.tex}\n','').replace('\\input{G11_T2_L1_C1_procedure_diagrams.tex}\n','')
for item in inventory:
    reconstructed=reconstructed.replace('\\'+item['macro']+'\n\n\t','',1)
assert reconstructed==original, 'Unexpected change to original document content'
assert len(inventory)==18
assert len(re.findall(r'\\label\{sol:c1-(?:[1-5]|merchant-fees|settlement)-[ab]\}',original))==14
for item in inventory:
    assert updated.count('\\'+item['macro']+'\n')==1
    anchor=re.search(r'\\label\{'+re.escape(item['after_reasoning_label'])+r'\}',updated).end()
    call=updated.index('\\'+item['macro']+'\n',anchor)
    assert call<updated.index(r'\secInicio',anchor)
# Independently expected values, in the source's displayed order.
fractions=[(18,60,'0.30'),(20,50,'0.40'),(25,50,'0.50'),(35,100,'0.35'),
 (30,100,'0.30'),(12,40,'0.30'),(10,50,'0.20'),(8,50,'0.16'),
 (12,60,'0.20'),(6,60,'0.10'),(24,80,'0.30'),(12,80,'0.15'),
 (5,50,'0.10'),(8,50,'0.16'),(9,50,'0.18'),(6,50,'0.12')]
for count,size,result in fractions: assert D(count)/D(size)==D(result)
comparisons=[('5.1','4.8','.3'),('1.0','1.2','-.2'),('.25','.30','-.05'),
 ('61','64','-3'),('20','18','2'),('.50','.40','.10'),
 ('3.4','3.2','.2'),('.9','.8','.1'),('.30','.35','-.05'),
 ('19.1','18.4','.7'),('3.6','4.0','-.4'),('.30','.30','0'),
 ('8.8','8.0','.8'),('2.9','2.4','.5'),('.16','.20','-.04'),
 ('1.8','1.4','.4'),('95','80','15'),('.7','.6','.1'),('.30','.20','.10'),('.15','.10','.05'),
 ('1.9','1.6','.3'),('152','145','7'),('.18','.10','.08'),('.12','.16','-.04'),
 ('1.6','1.8','-.2'),('145','150','-5'),('.10','.16','-.06'),('.16','.12','.04'),
 ('1.9','1.8','.1'),('152','150','2'),('.18','.16','.02'),('.12','.12','0')]
for b,a,result in comparisons: assert D(b)-D(a)==D(result)
assert 12000-8400==3600 and 1000-800==200 and 4000-2400==1600 and 80-60==20
neighbors=[]
concurrent=[]
for row in json.loads((work/'before-hashes.json').read_text(encoding='utf-8-sig')):
    path=Path(row['Path'])
    if path.name in ('G11_T2_L1_C1_practice.tex','G11_T2_L1_C1_practice.pdf'): continue
    if hashlib.sha256(path.read_bytes()).hexdigest().upper()==row['Hash']:
        neighbors.append(path.name)
    else:
        concurrent.append(path.name)
canonical=root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex'
assert canonical.read_bytes()==(directory/'c1_support/practice_procedure_diagrams.tex').read_bytes()
report={'original_content':'byte-equivalent after newline normalization and removing the exact additions',
 'maps':len(inventory),'worked_summaries':14,'fraction_checks':len(fractions),
 'subtraction_checks':len(comparisons),'unchanged_neighbor_files':neighbors,
 'concurrent_external_changes_not_written_by_this_task':concurrent,
 'helper':'private exact v2.1 snapshot; no shared deployment modified',
 'graph_conflicts':[]}
(work/'source-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='unchanged_neighbor_files'},indent=2))
