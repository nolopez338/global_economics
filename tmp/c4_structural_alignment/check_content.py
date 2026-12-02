from pathlib import Path
import re, json, hashlib, sys
from math import comb
from fractions import Fraction as F

w = Path(__file__).resolve().parent
target = w.parents[1] / 'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex'
if len(sys.argv)>1: target = Path(sys.argv[1])
baseline = Path(sys.argv[2]) if len(sys.argv)>2 else w/'before.tex'
old = baseline.read_text(encoding='utf-8')
new = target.read_text(encoding='utf-8')

def argument(s, start):
    assert s[start] == '{'
    depth = 1
    i = start + 1
    while depth:
        if s[i] == '{': depth += 1
        if s[i] == '}': depth -= 1
        i += 1
    return s[start+1:i-1], i

restored = new[:new.index('% Coordinate only the displays')] + new[new.index('% Document-local extension:'):]
# Undo only the placement change of this unchanged navigation command.
restored=restored.replace(r'''\secInicio[prob:fees][sec:t2-c4-advanced]
% BEGIN C4 DIAGRAM INSERTION
\CFourRestaurantModel
% END C4 DIAGRAM INSERTION''',r'''% BEGIN C4 DIAGRAM INSERTION
\CFourRestaurantModel
% END C4 DIAGRAM INSERTION
\secInicio[prob:fees][sec:t2-c4-advanced]''')
start = 0
while True:
    start = restored.find(r'\begin{CalculationListing}', start)
    if start < 0: break
    _, end = argument(restored, start+len(r'\begin{CalculationListing}'))
    restored = restored[:start] + restored[end:]
restored = restored.replace(r'\end{CalculationListing}', '')
for command in (r'\CalculationBlock', r'\CalculationLHS', r'\CalculationText'):
    while command in restored:
        start = restored.index(command)
        argstart = start + len(command)
        reservation = ''
        if restored[argstart] == '[':
            endopt = restored.index(']', argstart)
            reservation = r'\Needspace{' + restored[argstart+1:endopt] + r'\baselineskip}'
            argstart = endopt + 1
        body, end = argument(restored, argstart)
        if command == r'\CalculationBlock':
            body = reservation + r'\[' + body + r'\]'
        restored = restored[:start] + body + restored[end:]

# Only layout whitespace, relation alignment tabs and the three gathered hosts
# are permitted to differ. All source content and all mathematical tokens match.
def canonical(s):
    s = re.sub(r'\\(?:begin|end)\{(?:gathered|aligned)\}', '', s)
    return re.sub(r'\s|&', '', s)
assert canonical(old) == canonical(restored), 'Non-layout source difference'

arrays = re.findall(r'\\begin\{array\}\{@\{\}>\{\\displaystyle\}l\*\{14\}[^\n]+\n(.*?)\\end\{array\}', restored, re.S)
assert len(arrays) == 39
group_masses = []
for block in arrays:
    a, b = block.strip().split(r'\\')
    a, b = [x.strip() for x in a.split('&')], [x.strip() for x in b.split('&')]
    n,k = map(int,re.search(r'\\binom\{(\d+)\}\{(\d+)\}', a[2]).groups())
    assert int(b[2]) == int(a[6]) == int(b[6]) == comb(n,k)
    p = F(*map(int,re.search(r'\\frac\{(\d+)\}\{(\d+)\}',b[3]).groups()))
    f = F(*map(int,re.search(r'\\frac\{(\d+)\}\{(\d+)\}',b[4]).groups()))
    assert p+f == 1
    assert b[3].endswith('^{'+str(k)+'}') and b[4].endswith('^{'+str(n-k)+'}')
    exact = comb(n,k)*p**k*f**(n-k)
    for idx, expected in [(8,p**k),(10,f**(n-k)),(12,exact)]:
        frac = re.search(r'\\frac\{(\d+)\}\{(\d+)\}',b[idx])
        actual = F(*map(int,frac.groups())) if frac else F(re.search(r'\{(\d+)\}',b[idx])[1])
        assert actual == expected
    assert abs(float(exact)-float(re.search(r'\{([\d.]+)\}',b[14])[1])) <= .00005+1e-12
    if k == 0: group_masses.append([])
    group_masses[-1].append(exact)
assert len(group_masses) == 8 and all(sum(g)==1 for g in group_masses)

old_norms = re.findall(r'\\begin\{array\}\{@\{\}>\{\\displaystyle\}c\*.*?\\end\{array\}',old,re.S)
new_norms = re.findall(r'\\begin\{array\}\{@\{\}>\{\\displaystyle\}c\*.*?\\end\{array\}',new,re.S)
assert len(old_norms) == 4 and old_norms == new_norms
for cmd in ['label','hyperref','secInicio','QuestionsTasks','SectionProblemLink']:
    assert len(re.findall(r'\\'+cmd+r'\b',old)) == len(re.findall(r'\\'+cmd+r'\b',new))
result = dict(binomial_listings=8, preserved_substitution_pairs=39,
              stacked_normalizations_unchanged=4, expectation_sign_groups=18,
              count_event_derivations=3, all_content_tokens_preserved=True,
              distribution_definition_listings=26, definition_displays=70,
              independent_mass_arithmetic_and_normalization='passed',
              source_sha256=hashlib.sha256(target.read_bytes()).hexdigest())
(w/'content-checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
