from fractions import Fraction as Q
from itertools import product,accumulate
from collections import Counter
from math import comb,floor,factorial
import json
from pathlib import Path

# Independent enumeration, rather than using the formula to produce masses.
seqs=[''.join(s) for s in product('SF',repeat=4)]
counts=Counter(s.count('S') for s in seqs)
pmf=[sum((Q(2,5)**s.count('S')*Q(3,5)**s.count('F') for s in seqs if s.count('S')==k),Q()) for k in range(5)]
cdf=list(accumulate(pmf))
assert counts=={0:1,1:4,2:6,3:4,4:1}
assert {s for s in seqs if s.count('S')==2}=={'SSFF','SFSF','SFFS','FSSF','FSFS','FFSS'}
assert pmf==[Q(a,625) for a in [81,216,216,96,16]]
assert cdf==[Q(a,625) for a in [81,297,513,609,625]]
assert sum(pmf)==1
assert [format(float(x),'.4f') for x in pmf]==['0.1296','0.3456','0.3456','0.1536','0.0256']
assert [format(float(x),'.4f') for x in cdf]==['0.1296','0.4752','0.8208','0.9744','1.0000']
for n in range(1,8):
 for k in range(n+1):
  assert comb(n,k)==factorial(n)//(factorial(k)*factorial(n-k))
def direct_cdf(t):return sum((v for k,v in enumerate(pmf) if k<=t),Q())
for t in [-5,-.01,0,.5,1,1.999,2,2.5,3,3.999,4,10]:
 expected=Q(0) if t<0 else Q(1) if t>=4 else cdf[floor(t)]
 assert direct_cdf(t)==expected
# Open upper endpoints use previous height, closed lower endpoints new height.
open_y=[Q(0)]+cdf[:-1]
closed_y=cdf
assert [b-a for a,b in zip(open_y,closed_y)]==pmf
assert direct_cdf(2)==direct_cdf(2.5)==Q(513,625)
assert direct_cdf(2)!=pmf[2]
report={'sequences':seqs,'group_counts':dict(counts),'pmf':[str(x) for x in pmf],
 'cdf':[str(x) for x in cdf],'normalization':str(sum(pmf)),
 'open_endpoints':[float(x) for x in open_y],'closed_endpoints':[float(x) for x in closed_y],
 'final_answer':'513/625 = 0.8208','result':'all independent mathematical checks passed'}
Path(__file__).with_name('math_validation.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
