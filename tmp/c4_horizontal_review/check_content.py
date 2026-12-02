"""C4-specific preservation and independent binomial/CDF/graph checks."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import re,json

work=Path(__file__).resolve().parent
root=work.parents[1]
old=(work/'original.tex').read_text(encoding='utf-8')
new=(root/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex').read_text(encoding='utf-8')
def canonical(s):
    s=re.sub(r'\\(?:begin|end)\{(?:aligned|gathered)\}','',s)
    s=re.sub(r'\\Needspace\{\d+\\baselineskip\}|\\clearpage','',s)
    s=re.sub(r'\\\\(?:\[[^]]*\])?|\\\[|\\\]|&|\\qquad|\\quad','',s)
    return re.sub(r'\s+','',s)
a,b=canonical(old),canonical(new)
if a!=b:
    import difflib
    d=list(difflib.unified_diff([a[i:i+100] for i in range(0,len(a),100)],[b[i:i+100] for i in range(0,len(b),100)]))
    (work/'preservation-diff.txt').write_text('\n'.join(d))
    raise AssertionError('Non-layout token change; inspect preservation-diff.txt')
results={'canonical_math_and_prose_preserved':True,'models':0,'masses':0,'cdf_branches':0,'graphs':0}
sections=old.split(r'\textbf{Develop the masses before constructing the distributions.}')[1:]
for section in sections:
    n=int(re.search(r'\\binom\{(\d+)\}\{k\}',section)[1])
    pstr=re.search(r'The initial setting is .*?\\frac\{(\d+)\}\{(\d+)\}',section)
    p=F(int(pstr[1]),int(pstr[2])); q=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    assert sum(q)==1
    development=section.split(r'\textbf{Exact normalization')[0]
    for k,block in enumerate(re.findall(r'\\begin\{aligned\}(.*?)\\end\{aligned\}',development,re.S)):
        values=re.findall(r'\\HLProbability\{\\frac\{(\d+)\}\{(\d+)\}\}\\approx\s*\\HLProbability\{([\d.]+)\}',block)
        assert len(values)==1,(n,k,values)
        numerator,denominator,decimal=values[0]
        assert F(int(numerator),int(denominator))==q[k]
        assert abs(float(q[k])-float(decimal))<=.00005+1e-12
        results['masses']+=1
    for branch in re.findall(r'\\begin\{gathered\}(.*?)\\end\{gathered\}',section,re.S):
        indices=[int(v) for v in re.findall(r'\\HLProbability\{q_\{(\d+)\}',branch)]
        if not indices:continue
        exact=re.search(r'\\HLCumulativeProbability\{\\frac\{(\d+)\}\{(\d+)\}\}',branch)
        total=sum(q[k] for k in indices)
        assert total==(F(int(exact[1]),int(exact[2])) if exact else 1)
        decimal=re.search(r'\\approx\s*\\HLCumulativeProbability\{([\d.]+)\}',branch)[1]
        assert abs(float(total)-float(decimal))<=.00005+1e-12
        results['cdf_branches']+=1
    results['models']+=1
for i,a,b,r in re.findall(r'\\BreakEvenGraph\{([123])\}\{(-?\d+)\}\{(-?\d+)\}\{([^}]+)\}',old):
    a,b=F(a),F(b);r=F(r)
    assert a+(b-a)*r==0 and 0<r<1
    results['graphs']+=1
for pattern in [r'\\label\{[^}]+\}',r'\\secInicio[^\n]*',r'\\QuestionsTasks[^\n]*',r'\\SectionProblemLink[^\n]*',r'\\(?:sub)*section\*?\{[^\n]*']:
    assert re.findall(pattern,old)==re.findall(pattern,new),pattern
(work/'content-checks.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
