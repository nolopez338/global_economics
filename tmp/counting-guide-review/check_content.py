"""Task-specific mathematical, structural and PDF checks for this counting guide."""
from pathlib import Path
from itertools import product, permutations, combinations, combinations_with_replacement
from collections import Counter
from math import factorial, comb, perm
import re, json
from pypdf import PdfReader
root = Path(__file__).resolve().parents[2]
s = (root/'book/fundamentals/binomial_combinations.tex').read_text(encoding='utf-8-sig')
parts = re.split(r'\\section\{([^}]+)\}', s)[1:]
headings = parts[::2]; bodies = parts[1::2]
assert len(headings)==7 and headings[0]=='Introduction' and headings[-1]=='Advanced Problems'
assert [len(re.findall(r'\\subsection\{', b)) for b in bodies]==[4,0,5,5,5,5,4]
assert len(re.findall(r'\\BCQuestion\{', s))==28
assert len(re.findall(r'\\BCSolution\{', s))==28
assert len(re.findall(r'\\BCSummary\{', s))==28
assert len(re.findall(r'\\BCMap\{detailed\}', s))==4
assert len(re.findall(r'\\BCMap\{symbolic\}', s))==4
for b in bodies[2:6]:
    assert b.count('\\SectionProblemLink')==5
    assert len(re.findall(r'\\BCQuestion\{', b))==5
for b in re.split(r'\\subsection\{[^}]+\}', bodies[-1])[1:]:
    assert len(re.findall(r'\\BCQuestion\{', b))==2
for b in re.split(r'\\BCSolution\{[^}]+\}', s)[1:]:
    assert b.index('\\BCSummary') < b.index('\\BCBack')
assert s.count('% \\GTenHighlightsfalse')==1
assert 'success count' not in s.lower() and 'trial positions' not in s.lower()
# Reconstruct ordered and unordered outcomes independently; include empty boundaries.
for n in range(1,6):
    for k in range(0,7):
        seq=list(product(range(n), repeat=k))
        assert len(seq)==n**k
        multisets=set(tuple(sorted(x)) for x in seq)
        assert len(multisets)==comb(k+n-1,k)
        encodings=set()
        for m in multisets:
            counts=tuple(m.count(i) for i in range(n))
            code='|'.join('*'*v for v in counts)
            assert code.count('*')==k and code.count('|')==n-1
            assert tuple(map(len,code.split('|')))==counts
            encodings.add(code)
        assert len(encodings)==len(multisets)
    for k in range(n+1):
        ordered=list(permutations(range(n), k))
        groups=Counter(tuple(sorted(x)) for x in ordered)
        assert len(ordered)==perm(n,k)
        assert len(groups)==comb(n,k)
        assert set(groups.values())=={factorial(k)}
    assert perm(n,n-1)==perm(n,n)==factorial(n)
assert comb(0,0)==perm(0,0)==1
expected_tree={''.join(x) for x in product('RGB',repeat=3)}
assert len(expected_tree)==27
# Counts used in all introductory tables and the twenty general solutions.
assert [5**k for k in range(1,8)]==[5,25,125,625,3125,15625,78125]
assert [perm(5,k) for k in range(6)]==[1,5,20,60,120,120]
checks={
'WR1':(2**3,8),'WR2':(4**2,16),'WR3-base':(4**4,256),
'WR3-position':(4**5,1024),'WR3-symbol':(5**4,625),'WR3-difference':(4**5-5**4,399),
'WR4':(3**8,6561),'WR5':(6**4,1296),'WR5-distinct':(perm(6,4),360),
'WR5-repeated':(6**4-perm(6,4),936),'WO1':(perm(2,2),2),'WO2':(perm(4,4),24),
'WO3-full':(perm(4,4),24),'WO3-three':(perm(4,3),24),'WO3-two':(perm(4,2),12),
'WO4':(perm(7,4),840),'WO5-five':(perm(6,5),720),'WO5-six':(perm(6,6),720),
'CW1':(comb(4,2),6),'CW2':(comb(6,3),20),'CW3-pair':(comb(7,2),21),
'CW3-triple':(comb(7,3),35),'CW4':(comb(12,10),66),'CW5':(comb(8,3),56),
'CR1':(comb(4,3),4),'CR2':(comb(6,3),20),'CR3-base':(comb(6,4),15),
'CR3-scoop':(comb(7,5),21),'CR3-flavor':(comb(7,4),35),'CR4':(comb(12,8),495),
'CR5':(comb(6,4),15),
'AR1':(sum(x.count(0)==1 for x in product(range(3),repeat=4)),32),
'AR2-atleast':(sum(0 in x for x in product(range(4),repeat=5)),781),
'AR2-exactly':(sum(x.count(0)==1 for x in product(range(4),repeat=5)),405),
'AD1':(sum(0 in x for x in permutations(range(6),3)),60),
'AD2-together':(sum(abs(x.index(0)-x.index(1))==1 for x in permutations(range(6))),240),
'AD2-apart':(sum(abs(x.index(0)-x.index(1))!=1 for x in permutations(range(6))),480),
'AS1':(sum(sum(i<4 for i in x)==2 for x in combinations(range(9),3)),30),
'AS2':(sum(any(i<2 for i in x) for x in combinations(range(8),4)),55),
'AM1':(sum(all(x.count(i)>=1 for i in range(3)) for x in combinations_with_replacement(range(3),7)),15),
'AM2':(sum(x.count(1)>=1 and x.count(0)<=2 for x in combinations_with_replacement(range(3),7)),18),
}
for name,(actual,expected) in checks.items(): assert actual==expected,(name,actual,expected)
groups=Counter(tuple(sorted(x)) for x in product(range(3),repeat=4))
assert Counter(groups.values())=={1:3,4:6,6:3,12:3}
pdf=PdfReader(root/'tmp/counting-guide-review/binomial_combinations.pdf')
text=[p.extract_text() for p in pdf.pages]
assert set(re.findall(r'\b[RGB]{3}\b',text[2]))==expected_tree
assert len(re.findall(r'\b[RGB]{3}\b',text[2]))==27
assert set(re.findall(r'\b[RGB]{3}\b',text[5]))=={''.join(x) for x in permutations('RGB')}
def outline_titles(entries):
    return [t for e in entries for t in (outline_titles(e) if isinstance(e,list) else [str(e.title)])]
titles=outline_titles(pdf.outline)
assert not any('criteria' in t.lower() or 'How to practise' in t for t in titles)
assert len(titles)==35,(len(titles),titles)
assert len(re.findall(r'\\contentsline \{section\}',(root/'tmp/counting-guide-review/binomial_combinations.toc').read_text()))==7
report={'pages':len(pdf.pages),'section_count':7,'intro_families':4,'general_problems':20,
 'advanced_topics':4,'advanced_problems':8,'maps':{'detailed':4,'symbolic':4,'compact':28},
 'numerical_checks':len(checks),'complete_tree_leaves':27,'outline_entries':len(titles),
 'small_case_enumeration':'passed for n=1..5, k=0..6; ordered, subset, multiset, reversible encodings',
 'checks':{n:v[0] for n,v in checks.items()}}
(root/'tmp/counting-guide-review/content-checks.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
