from pathlib import Path
from fractions import Fraction as F
from math import comb
import re,json
w=Path('tmp/c4_substitution_alignment')
old=(w/'before.tex').read_text(encoding='utf-8'); new=Path('book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex').read_text(encoding='utf-8')
# Only these 43 original displays may change. Everything around them is byte-equivalent after newline normalization.
old_displays=re.findall(r'\\\[.*?\\\]',old,re.S); new_displays=re.findall(r'\\\[.*?\\\]',new,re.S)
assert len(old_displays)==len(new_displays)
changes=0
for a,b in zip(old_displays,new_displays):
 if a==b: continue
 changes+=1
 assert r'\begin{array}' in b
 a=re.sub(r'\\(?:begin|end)\{(?:aligned|gathered)\}','',a)
 b=re.sub(r'\\begin\{array\}\{[^\n]+\}\n|\\end\{array\}','',b)
 assert re.sub(r'\s|&','',a)==re.sub(r'\s|&','',b),(a[:100],b[:100])
assert changes==43
assert re.sub(r'\\\[.*?\\\]','DISPLAY',old,flags=re.S)==re.sub(r'\\\[.*?\\\]','DISPLAY',new,flags=re.S)
# Independently check the existing symbolic powers, substituted powers, arithmetic factors, exact mass and decimal.
pairs=json.loads((w/'pairs.json').read_text())
for pair in pairs:
 a,b=pair['rows']; n,k=map(int,re.search(r'\\binom\{(\d+)\}\{(\d+)\}',a[2]).groups())
 assert int(b[2])==comb(n,k)==int(a[6])==int(b[6])
 fracs=re.search(r'\\frac\{(\d+)\}\{(\d+)\}',b[3]); p=F(*map(int,fracs.groups()))
 fracs=re.search(r'\\frac\{(\d+)\}\{(\d+)\}',b[4]); f=F(*map(int,fracs.groups())); assert p+f==1
 assert b[3].endswith('^{'+str(k)+'}') and b[4].endswith('^{'+str(n-k)+'}')
 for idx,expected in [(8,p**k),(10,f**(n-k)),(12,comb(n,k)*p**k*f**(n-k))]:
  frac=re.search(r'\\frac\{(\d+)\}\{(\d+)\}',b[idx])
  actual=F(*map(int,frac.groups())) if frac else F(re.search(r'\{(\d+)\}',b[idx])[1])
  assert actual==expected,(n,k,idx)
 assert abs(float(comb(n,k)*p**k*f**(n-k))-float(re.search(r'\{([\d.]+)\}',b[14])[1]))<=.00005+1e-12
for rows in json.loads((w/'normals.json').read_text()):
 vals=[F(*map(int,m)) for m in re.findall(r'\\frac\{(\d+)\}\{(\d+)\}',''.join(rows[1]))]; assert sum(vals)==1
result={'changed_displays':43,'binomial_pairs':39,'stacked_normalizations':4,'all_other_source_preserved':True,'math_tokens_preserved':True,'independent_mass_and_normalization_checks':'passed'}
(w/'content-checks.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2))
