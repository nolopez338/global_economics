from pathlib import Path
from decimal import Decimal
import re

base = Path('book/grade11/term_2/1-practice_activities')
root = base / 'G11_T2_L1_C1_practice.tex'
diagram = base / 'G11_T2_L1_C1_procedure_diagrams.tex'
before = Path('tmp/c1-concepts-20261207/original/G11_T2_L1_C1_practice.tex').read_text(encoding='utf-8')
after = root.read_text(encoding='utf-8')
anchor = r'\section{Notation Reference'
unchanged = after[after.index(anchor):].replace(r'\HLPopulationSD{Population} \HLPopulationSD{standard deviation}', r'\HLPopulationSD{Population standard deviation}')
unchanged = unchanged.replace('\t'+r'\Needspace{7\baselineskip}'+'\n', '').replace('\t'+r'\Needspace{6\baselineskip}'+'\n','')
assert before[before.index(anchor):] == unchanged
assert re.findall(r'\\label\{([^}]+)\}', before) == re.findall(r'\\label\{([^}]+)\}', after)
source = diagram.read_text(encoding='utf-8')
assert source.count('Task 1 summary:') == source.count('Task 2 summary:') == 7
lines = source.splitlines()
quantities = []
for i, line in enumerate(lines):
    if line == r'\COneMatchMap[compact]':
        parameters = lines[i+3].split(r'\\')
        statistics = lines[i+4].split(r'\\')
        assert len(parameters) == len(statistics)
        assert '$; $' not in lines[i+4]
        roles_a = re.findall(r'\\HLPopulation(Mean|SD|Proportion)\{', lines[i+3])
        roles_b = [re.search(r'\\HLSample(Mean|SD|Proportion)\{', item)[1] for item in statistics]
        assert roles_a == roles_b, (roles_a, roles_b)
        quantities.append(len(parameters))
    if line == r'\COneCompareMap[compact]':
        assert r'\HLSampleMean{' in lines[i+4]
        assert r'\HLSampleProportion{' in lines[i+4]

numeric = re.sub(r'\\HL[A-Za-z]+\{(\d+(?:\.\d+)?)\}', r'\1', source).replace('{,}', '')
fractions = re.findall(r'(\d+)/(\d+)=(\d+\.\d+)', numeric)
differences = re.findall(r'(?<![\w.])(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)=([+-]?\d+(?:\.\d+)?)', numeric)
for a,b,c in fractions:
    assert Decimal(a)/Decimal(b) == Decimal(c), (a,b,c)
for a,b,c in differences:
    assert Decimal(a)-Decimal(b) == Decimal(c), (a,b,c)
assert len(fractions) >= 16 and len(differences) >= 32
print(f'PASS: original assessed content and labels preserved; 7 paired Task 1 lists ({quantities} quantities); all 7 Task 2 cards highlighted; {len(fractions)} fraction occurrences and {len(differences)} arithmetic differences agree exactly.')
