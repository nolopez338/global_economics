"""Task-specific invariants and independent enumerations for the counting guide."""
from pathlib import Path
from itertools import product, permutations, combinations, combinations_with_replacement
from collections import Counter
from math import comb,perm,factorial
import re,json
W=Path(__file__).resolve().parent
root=W.parents[1]
s=(root/'book/fundamentals/binomial_combinations.tex').read_text(encoding='utf-8')
before=(W/'before.tex').read_text(encoding='utf-8')
assert re.findall(r'\\section\{([^}]+)',s)==re.findall(r'\\section\{([^}]+)',before)
assert re.findall(r'\\subsection\{([^}]+)',s)==re.findall(r'\\subsection\{([^}]+)',before)
assert re.findall(r'\\label\{([^}]+)',s)==re.findall(r'\\label\{([^}]+)',before)
assert re.findall(r'\\BCQuestion\{.*?(?=\\BCSolution)',s,re.S)==re.findall(r'\\BCQuestion\{.*?(?=\\BCSolution)',before,re.S)
assert s.count('% \\GTenHighlightsfalse')==1
assert len(re.findall(r'\\BCSolution\{',s))==28
assert len(re.findall(r'\\BCSummary\{',s))==28
assert len(re.findall(r'\\BCMap\{detailed\}',s))==4
assert len(re.findall(r'\\BCMap\{symbolic\}',s))==4
for p in re.split(r'\\BCSolution\{[^}]+\}',s)[1:]:
    assert p.index('Counting tree:')<p.index(r'\BCSummary')<p.index(r'\BCBack')

# Reuse the earlier task's arithmetic inventory without its old-PDF/report side effects.
old=(root/'tmp/counting-guide-review/check_content.py').read_text(encoding='utf-8')
arithmetic=old[old.index('# Reconstruct ordered'):old.index('pdf=PdfReader')]
namespace=globals()
exec(arithmetic,namespace)

# Independent leaf partitions for the three generated tree representations.
tested=0
for n in range(1,7):
    for k in range(1,7):
        for repetition in (True,False):
            if not repetition and k>n: continue
            paths=list(product(range(n),repeat=k)) if repetition else list(permutations(range(n),k))
            main=(0,)*k if repetition else tuple(range(k))
            bins=Counter(next((d for d in range(k) if p[d]!=main[d]),k) for p in paths)
            for d in range(k):
                expected=(n-1)*n**(k-d-1) if repetition else (n-d-1)*perm(n-d-1,k-d-1)
                assert bins[d]==expected,(n,k,d,bins[d],expected)
            assert bins[k]==1 and sum(bins.values())==len(paths)
            tested+=1
        for repetition in (True,False):
            if not repetition and k>n: continue
            paths=list(combinations_with_replacement(range(n),k)) if repetition else list(combinations(range(n),k))
            main=(0,)*k if repetition else tuple(range(k))
            bins=Counter(next((d for d in range(k) if p[d]!=main[d]),k) for p in paths)
            for d in range(k):
                states=comb(n+k-d-1,k-d) if repetition else comb(n-d,k-d)
                child=comb(n+k-d-2,k-d-1) if repetition else comb(n-d-1,k-d-1)
                assert bins[d]==states-child
            assert bins[k]==1
            tested+=1
        count_lists=[tuple(m.count(i) for i in range(n)) for m in combinations_with_replacement(range(n),k)]
        bins=Counter(x[0] for x in count_lists)
        if n>=2:
            assert [bins[j] for j in range(k+1)]==[comb(k-j+n-2,n-2) for j in range(k+1)]

# Exact equality groups, reversible star-position encodings and restricted cases.
for n,k in [(3,2),(4,2),(6,3),(8,3)]:
    groups=Counter(tuple(sorted(x)) for x in permutations(range(n),k))
    assert set(groups.values())=={factorial(k)}
groups=Counter(tuple(sorted(x)) for x in product('RGB',repeat=4))
assert Counter(groups.values())=={1:3,4:6,6:3,12:3}
assert [sum(x.count('R')==r for x in product('RGBY',repeat=5)) for r in range(6)]==[243,405,270,90,15,1]
original=[x for x in product(range(8),repeat=3) if sum(x)==7]
assert len(original)==36
positive=[x for x in original if min(x)>=1]
assert len(positive)==15
assert {(a-1,b-1,c-1) for a,b,c in positive}=={x for x in product(range(5),repeat=3) if sum(x)==4}
with_b=[x for x in original if x[1]>=1]
forbidden=[x for x in with_b if x[0]>=3]
assert len(with_b)==28 and len(forbidden)==10
assert {(a-3,b-1,c) for a,b,c in forbidden}=={x for x in product(range(4),repeat=3) if sum(x)==3}
assert [sum(a==j and b>=1 for a,b,c in original) for j in range(3)]==[7,6,5]
for n,k,expected in [(5,7,[62500,12500,2500,500,100,20,4,1]),(3,8,[4374,1458,486,162,54,18,6,2,1])]:
    partitions=Counter(next((i for i,v in enumerate(p) if v!=0),k) for p in product(range(n),repeat=k))
    assert [partitions[i] for i in range(k+1)]==expected
for n,k,expected in [(12,4,[330,120,36,8,1]),(12,2,[55,10,1]),(8,3,[35,15,5,1]),(7,3,[20,10,4,1])]:
    partitions=Counter(next((i for i,v in enumerate(p) if v!=i),k) for p in combinations(range(n),k))
    assert [partitions[i] for i in range(k+1)]==expected
orders=list(combinations_with_replacement(range(5),8))
assert len(orders)==495
assert len({'|'.join('*'*m.count(i) for i in range(5)) for m in orders})==495
report={'numerical_results':{name:v[0] for name,v in checks.items()},'tree_partition_enumerations':tested,
        'structure':'7 sections; 4 conceptual subsections; 28 unchanged solution IDs and original labels',
        'maps':'4 detailed, 4 symbolic, 28 compact; every compact before return navigation',
        'small_case_enumeration':'ordered, canonical subset, canonical multiset, category counts; all disjoint/exhaustive',
        'reversible_encodings':'stars/bars and both reservation shifts verified',
        'larger_actual_trees':'5^7 and 3^8 first-departure sets; C(12,4), C(12,2), C(8,3), C(7,3); all 495 snack encodings enumerated',
        'repeated_order_groups':'1,4,6,12; no uniform factorial division'}
(W/'mathematics.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
