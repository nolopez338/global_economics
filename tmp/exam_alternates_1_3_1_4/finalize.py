from author import *
from hashlib import sha256
from pypdf import PdfReader
import json,shutil

audit=json.loads((W/'verification.json').read_text())
for row in audit['steps']:
 key=row['step'];parts=key.split('.');q=parts[0];kind=parts[1];i=parts[2] if len(parts)>2 else None
 deps=row.get('dependencies') or []
 if not deps:
  if kind=='complement':deps=['constant:probability normalization 1',f'given:q1.success_probability.{i}']
  elif q=='1' and kind=='outcome':
   bits=NEW[row['version']][1][1]['rows'][int(i)]['bits'];deps=[f'given:q1.success_probability.{j}' if bit else f'1.complement.{j}' for j,bit in enumerate(bits)]
  elif kind=='gross':deps=['given:q1.contribution',f'structural:success_count_in_outcome.{i}']
  elif q=='1' and kind=='money':deps=[f'1.gross.{i}','given:q1.fixed_cost']
  elif q=='2' and kind=='outcome':deps=[f'given:q2.first_probability_for_pair.{i}',f'given:q2.second_probability_for_pair.{i}']
  elif q=='2' and kind=='money':deps=[f'given:q2.first_value_for_pair.{i}',f'given:q2.second_value_for_pair.{i}']
  elif q in ['3','4'] and kind=='outcome':deps=[f'given:q{q}.category_probability.{i}']
  elif kind=='coeff':deps={'B':['given:q5.B_to_A_ratio','structural:coefficient_of_A=1'],'C':['given:q5.C_to_A_ratio','structural:coefficient_of_A=1'],'D':['given:q5.D_to_B_ratio','5.coeff.B'],'E':['5.coeff.B'],'F':['given:q5.F_to_E_ratio','5.coeff.E'],'G':['5.coeff.F'],'total':['structural:coefficient_of_A=1']+[f'5.coeff.{k}' for k in 'BCDEFG']}[i]
  elif kind=='baseline':deps=['constant:probability_normalization=1','5.coeff.total']
  elif q=='5' and kind=='outcome':deps=['structural:coefficient_of_A=1' if i=='0' else '5.coeff.'+chr(65+int(i)),'5.baseline']
  elif kind=='denominator':deps=['sum of three given inventories','structural:draw_size=3']
  elif kind=='choose':deps=[f'given:q6.inventory.{parts[3]}',f'structural:composition.{i}.{parts[3]}']
  elif kind=='count':deps=[f'6.choose.{i}.{j}' for j in range(3)]
  elif q=='6' and kind=='outcome':deps=[f'6.count.{i}','6.denominator']
  elif kind=='facepart':deps=[f'given:q6.face_value.{parts[3]}',f'structural:composition.{i}.{parts[3]}']
  elif kind=='face':deps=[f'6.facepart.{i}.{j}' for j in range(2)]
  elif kind=='adjusted':deps=[f'6.face.{i}','given:q6.bonus' if int(i) in [5,6,8] else 'structural:inactive_bonus=0']
  elif q=='6' and kind=='money':deps=[f'6.adjusted.{i}','given:q6.cap']
  elif kind=='jump':deps=[f'{q}.cdf.{i}',f'{q}.cdf.{int(i)-1}' if int(i)>0 else 'constant:lower_tail=0']
  elif kind=='event':deps=[f'{q}.mass.{j}' for j in ([2] if q=='1' else [4] if q=='2' else [0,1] if q=='3' and i=='0' else [3] if q=='3' else [0] if i=='0' else [2,3] if q=='4' else [2] if q=='5' else [5,6])]
 row['dependencies']=deps
 assert deps,(key,'missing dependencies')
 row['reasoning']={'complement':'Exhaustive binary outcomes sum to one.','outcome':'Independence, supplied probability, normalized likelihood, or uniform distinct-subset count, as appropriate.','gross':'Contribution per success times success count.','money':'Apply the stated sum, fixed deduction, or cap.','mass':'Add exactly the complete outcomes sharing this monetary value.','cdf':'Sum every mass through this cutoff in increasing monetary order.','jump':'Subtract adjacent cumulative heights to recover the mass.','coeff':'Translate the original likelihood dependency.','baseline':'Normalize seven exhaustive outcomes.','denominator':'Count uniformly chosen unordered subsets.','choose':'Choose the required items from this class.','count':'Multiply three independent class selection counts.','facepart':'Multiply a face value by its composition count.','face':'Add the same two nonzero face-value terms.','adjusted':'Add the conditional bonus once before the cap.','event':'Apply the same strict or inclusive boundary to the same number of grouped masses.'}[kind]
 if q in ['3','4','5'] and 'original' in row['comparisons']:
  row['comparisons']['original']['limitation']='Original Q3-Q5 has a different grouping/likelihood network: compare applicable supplied data and meaningful monetary roles, not procedural equivalence.'
audit['given_data']={k:serial(v[0]) for k,v in NEW.items()}
pdfchecks={}
before=json.loads((W/'before.json').read_text());before={k.replace('\\','/'):v for k,v in before.items()}
for d in sorted((W/'build').iterdir()):
 name=d.name;pdf=d/(name+'.pdf');reader=PdfReader(pdf);named=reader.named_destinations;broken=[];links=0
 for page in reader.pages:
  for annot in page.get('/Annots',[]):
   action=annot.get_object().get('/A')
   if action and action.get('/S')=='/GoTo':
    dest=action.get('/D');links+=1
    if isinstance(dest,str) and dest not in named:broken.append(dest)
 assert not broken,(name,broken)
 log=(d/(name+'.log')).read_text(errors='replace');assert not any(x in log for x in ['Overfull','undefined','multiply defined'])
 inputs=[]
 for line in (d/(name+'.fls')).read_text(errors='replace').splitlines():
  if not line.startswith('INPUT '):continue
  inp=Path(line[6:]);inp=inp if inp.is_absolute() else D/inp
  try:relative=inp.resolve().relative_to(ROOT).as_posix()
  except ValueError:continue
  if 'tmp/exam_alternates_1_3_1_4/' in relative or name+'.tex' in relative:continue
  inputs.append(relative)
 assert all(i in before for i in inputs),set(inputs)-set(before)
 assert all(abs(float(p.mediabox.width)-612)<.1 and abs(float(p.mediabox.height)-792)<.1 for p in reader.pages)
 pdfchecks[name]=dict(pages=len(reader.pages),links=links,broken_internal_links=broken,paper='Letter portrait',repository_dependencies=sorted(set(inputs)))
audit['pdf_checks']=pdfchecks
audit['visual_inspection']='All 62 rendered pages reviewed; final Q1 event page checked again after retaining direct PMF retrieval.'
changed=[p for p,h in before.items() if not (ROOT/p).is_file() or sha256((ROOT/p).read_bytes()).hexdigest()!=h]
assert not changed,changed
audit['preexisting_artifacts_verified']=len(before);audit['preexisting_changed']=changed
(W/'verification.json').write_text(json.dumps(audit,indent=2))
print(json.dumps({k:{a:b for a,b in v.items() if a!='repository_dependencies'} for k,v in pdfchecks.items()},indent=2))

# Publish only on an explicit invocation; every destination is rechecked and exclusively created.
if __name__=='__main__' and '--publish' in __import__('sys').argv:
 targets=[(d/(d.name+'.pdf'),D/(d.name+'.pdf')) for d in sorted((W/'build').iterdir())]
 targets.append((W/'verification.json',D/'G10_T2_L1_C1C2_versions_1_3_1_4_verification.json'))
 targets.append((W/'report.md',D/'G10_T2_L1_C1C2_versions_1_3_1_4_report.md'))
 assert all(not dst.exists() for src,dst in targets)
 for src,dst in targets:
  with src.open('rb') as inp,dst.open('xb') as out:shutil.copyfileobj(inp,out)
  assert sha256(src.read_bytes()).digest()==sha256(dst.read_bytes()).digest()
 print('Published',len(targets),'new artifacts; no pre-existing artifacts changed.')
