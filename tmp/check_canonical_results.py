from pathlib import Path
import re, json
from fractions import Fraction as Q
from math import comb

ROOT = Path(__file__).resolve().parents[1]
TASK = Path((ROOT/'tmp/canonical-results-current.txt').read_text().strip())
SOURCE = ROOT/'book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex'
before = (TASK/'before'/SOURCE.name).read_text(encoding='utf-8')
after = SOURCE.read_text(encoding='utf-8')
# Reuse only the task's parser definitions; do not rerun its edit.
namespace = {}
script = (ROOT/'tmp/reorganize_canonical_results.py').read_text()
exec('import re\n' + script[script.index('def group_end'):script.index('def pair')], namespace)
boxes, extract = namespace['boxes'], namespace['extract']
compact = lambda s: re.sub(r'\s+', '', s)
def sections(s):
    main, summary = s.split(r'\section*{Summarized solutions}', 1)
    mm = list(re.finditer(r'\\sectionScored\{', main))
    sm = list(re.finditer(r'\\subsection\*\{Question ([1-6]) ---', summary))
    result = {}
    for i, m in enumerate(mm):
        result['detailed', i+1] = main[m.start():mm[i+1].start() if i+1 < len(mm) else len(main)]
    for i, m in enumerate(sm):
        result['summary', int(m.group(1))] = summary[m.start():sm[i+1].start() if i+1 < len(sm) else len(summary)]
    return result
def normalize(s):
    return s.replace(r'\InterpretationBox{', r'\RequiredResultBox{\textbf{Interpretation}\par\smallskip'+'\n')
def outside(s):
    for start, end, _, _ in reversed(boxes(s)):
        s = s[:start] + s[end:]
    return compact(s)
def cases(s):
    return [compact(t) for t in extract(s, 'cases')]
def body_graph(s):
    return [compact(t) for t in extract(s, 'tikzpicture')]

bs, fs = sections(before), sections(after)
assert r'\InterpretationBox' not in after
assert before[before.index(r'\newcommand{\RequiredResultBox}'):before.index(r'\newcommand{\InterpretationBox}')].rstrip() == after[after.index(r'\newcommand{\RequiredResultBox}'):after.index(r'\NewDocumentEnvironment{ProposedPartialCredit}')].rstrip()
report = []
for key in bs:
    old, new = bs[key], fs[key]
    if key[1] < 3:
        assert normalize(old) == new, key
        report.append(f'{key}: exact source preservation except canonical interpretation expansion')
        continue
    ob, nb = boxes(old), boxes(new)
    assert len(nb) == 5 and all(b[2] == 'RequiredResultBox' for b in nb), key
    assert outside(old) == outside(new), key
    assert ob[0][3] == nb[0][3], key
    assert normalize(old[ob[-1][0]:ob[-1][1]]) == new[nb[-1][0]:nb[-1][1]], key
    # Outcome mappings, grouped tables, graph values and endpoint syntax survive.
    assert compact(extract(ob[1][3], 'tabular')[0]) == compact(extract(nb[1][3], 'tabular')[0]), key
    assert body_graph(ob[1][3]) == body_graph(nb[1][3]), key
    assert compact(extract(ob[2][3], 'tabular')[0]) == compact(extract(nb[2][3], 'tabular')[0]), key
    if key[0] == 'detailed':
        assert cases(ob[2][3]) == cases(nb[2][3]), key
        assert body_graph(ob[3][3]) == body_graph(nb[3][3]), key
    else:
        assert cases(nb[2][3]) == cases(boxes(bs['detailed', key[1]])[2][3]), key
        assert body_graph(ob[2][3]) == body_graph(nb[3][3]), key
    assert not body_graph(nb[2][3]) and not extract(nb[3][3], 'tabular') and not cases(nb[3][3]), key
    assert extract(nb[1][3], 'tabular') and body_graph(nb[1][3]), key
    report.append(f'{key}: exactly five canonical boxes in order; mappings, tables, cases, graphs, interpretations and outside content retained')

# Independently check all probabilities and voucher compositions against the givens.
pmfs = {
    3: ([0,4,9,18], [Q(1,4)]*4),
    4: ([0,8,19,29], list(map(Q,['1/10','1/5','1/2','1/5']))),
    5: ([0,9,16], list(map(Q,['1/9','11/36','7/12']))),
}
assert sum([1,3,2,9,3,9,9]) == 36
counts = {}
compositions = []
for c in range(3):
    for b in range(4-c):
        a = 3-b-c
        n = comb(4,a)*comb(7,b)*comb(2,c)
        face = 4*b+10*c
        bonus = 6 if b and c else 0
        payout = min(face+bonus,22)
        compositions.append((a,b,c,n,face,bonus,face+bonus,payout))
        counts[payout] = counts.get(payout,0)+n
assert len(compositions)==9 and sum(counts.values())==comb(13,3)==286
assert counts == {0:4,4:42,8:84,12:35,10:12,20:60,22:49}
pmfs[6] = (sorted(counts), [Q(counts[x],286) for x in sorted(counts)])
expect_cdf = {3:['1/4','1/2','3/4','1'],4:['1/10','3/10','4/5','1'],5:['1/9','5/12','1'],6:['2/143','23/143','5/11','71/143','177/286','237/286','1']}
thresholds = {3:(9,18,Q(1,2),Q(1,4)),4:(8,19,Q(1,10),Q(7,10)),5:(9,16,Q(1,9),Q(7,12)),6:(10,20,Q(5,11),Q(109,286))}
for n,(support,mass) in pmfs.items():
    assert sum(mass)==1 and all(p>0 for p in mass)
    assert [sum(mass[:i+1]) for i in range(len(mass))] == list(map(Q,expect_cdf[n]))
    low,high,p1,p2=thresholds[n]
    assert sum(p for x,p in zip(support,mass) if x<low)==p1
    assert sum(p for x,p in zip(support,mass) if x>=high)==p2
report.append('Independent PMF normalization, cumulative heights, interpretations, seven likelihood weights and nine voucher compositions passed.')
(TASK/'source-validation.txt').write_text('\n'.join(report),encoding='utf-8')
print('\n'.join(report))
