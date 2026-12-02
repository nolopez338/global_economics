from pathlib import Path
from fractions import Fraction as Q
from math import comb
import re,json,hashlib
base=Path(__file__).parent;root=base.parents[1]
inv=json.loads((base/'inventory.json').read_text())
deck=(root/'book/grade10/term_2/3-slides/G10_T2_L1_C4_slides.tex').read_text()
checks={}
checks['source_activities_unchanged'] = all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in inv['source_hashes'].items())
p=Q(1,3); masses=[comb(3,k)*p**k*(1-p)**(3-k) for k in range(4)]
assert masses==[Q(8,27),Q(12,27),Q(6,27),Q(1,27)] and sum(masses)==1
y1=[-24+24*k for k in range(4)];y2=[54-27*k for k in range(4)]
assert y1==[-24,0,24,48] and y2==[54,27,0,-27]
assert sum(y*q for y,q in zip(y1,masses))==0
assert sum(y*q for y,q in zip(y2,masses))==27
assert sum(q for y,q in zip(y1,masses) if y<0)==Q(8,27)
assert sum(q for y,q in zip(y2,masses) if y<0)==Q(1,27)
assert sum(masses[1:3])==Q(2,3)
checks['exact_math']=True
checks['masses_four_decimals']=[f'{float(m):.4f}' for m in masses]
checks['indoor_cdf_four_decimals']=[f'{float(sum(masses[3-j:])):.4f}' for j in range(4)]
ids=[f['id'] for f in inv['frames']]
assert ids[:6]==['title','legend1','legend2','legend3','ge-opening-legend-recap','context']
assert len(ids)==41 and len(inv['steps'])==18
assert len(inv['legend_rows'])==9
checks['sequence_and_recap']=True
checks['standalone_no_external_inputs']=not bool(re.search(r'\\(?:input|include|includegraphics)\s*\{',deck))
checks['single_padding_parameter']=deck.count(r'\newlength{\GEHighlightVerticalPadding}')==1 and deck.count(r'inner ysep=\GEHighlightVerticalPadding')==1
checks['delivered_highlights_enabled']=r'\GTenHighlightstrue' in deck and '\n\\GTenHighlightsfalse' not in deck
checks['native_map_fragments_shared']=all(('\\csname Content'+s['id']+'\\endcsname') in deck for s in inv['steps'])
checks['map_group_fill_opacity_020']='fill=GETeal,fill opacity=0.20,draw opacity=1,text opacity=1' in deck.replace('\n','').replace('  ','')
# Native map pairs use a single named geometry command, both states explicit.
pairs=[('example-open','example-close'),('task1-open','task1-close'),('task2-open','task2-close'),('masses-open','masses-close'),('count-open','count-close'),('money-open','money-close'),('task3-open','task3-close'),('task4-open','task4-close')]
checks['map_pair_count']=len(pairs)
for a,b in pairs:
 fa=inv['frames'][ids.index(a)];fb=inv['frames'][ids.index(b)]
 assert re.search(r'\\Map(\w+)',fa['body'])[1]==re.search(r'\\Map(\w+)',fb['body'])[1]
checks['map_pairs_share_geometry']=True
for v in ['final-enabled','final-disabled','final-gray']:
 d=base/v
 if not (d/'build/lesson.pdf').exists():continue
 log=(d/'build/lesson.log').read_text(errors='replace')
 checks[v]={
 'nav_stable':(d/'build/lesson.nav').read_bytes()==(base/'final-disabled/nav-pass2.txt').read_bytes(),
 'overfull':len(re.findall('Overfull',log)),
 'undefined':len(re.findall('Undefined control|undefined references|Missing character',log)),
 'rerun_needed':bool(re.search('Rerun to|has changed',log)),
 'logical_frames':int(re.search(r'\\inserttotalframenumber \{(\d+)\}',(d/'build/lesson.nav').read_text())[1])}
(base/'checks.json').write_text(json.dumps(checks,indent=2))
print(json.dumps(checks,indent=2))
