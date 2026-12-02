"""Task-specific independent arithmetic and enumeration checks for this companion."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[2]
review = Path(__file__).resolve().parent
source = (root / 'book/fundamentals/binomial_combinations.tex').read_text(encoding='utf-8')
customers = list(combinations(range(1, 5), 2))
assert customers == [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
customer_patterns = [''.join('S' if i in pair else 'F' for i in range(1, 5)) for pair in customers]
assert customer_patterns == ['SSFF', 'SFSF', 'SFFS', 'FSSF', 'FSFS', 'FFSS']
sessions = list(combinations(range(1, 4), 2))
session_patterns = [''.join('S' if i in pair else 'F' for i in range(1, 4)) for pair in sessions]
assert session_patterns == ['SSF', 'SFS', 'FSS']
assert [comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1]
assert factorial(0) == 1
for n in range(9):
    for k in range(n + 1):
        assert factorial(n) // (factorial(k) * factorial(n-k)) == comb(n, k)
        assert comb(n, k) == comb(n, n-k)
        if k:
            ordered = list(permutations(range(n), k))
            assert len(ordered) == comb(n, k) * factorial(k)
    assert comb(n, 0) == comb(n, n) == 1
    if n:
        assert comb(n, 1) == n
assert [comb(4, 2), comb(4, 4), comb(4, 0), comb(3, 2), comb(3, 1), comb(4, 3)] == [6, 1, 1, 3, 3, 4]
one = Fraction(2, 5)**2 * Fraction(3, 5)**2
aggregate = 6 * one
assert one == Fraction(36, 625) and float(one) == 0.0576
assert aggregate == Fraction(216, 625) and float(aggregate) == 0.3456
assert re.findall(r'\\label\{bc:q([1-6])\}', source) == list('123456')
assert re.findall(r'\\label\{bc:a([1-6])\}', source) == list('123456')
assert source.index('\\label{bc:q6}') < source.index('\\label{bc:answers}') < source.index('\\label{bc:a1}')
assert source.count('% \\GTenHighlightsfalse % Uncomment') == 1
assert not re.search(r'^\\GTenHighlightsfalse', source, re.M)
assert not re.search(r'\\(?:BCN|BCK|BCP|BCF|BCMass|BCComb)\{[^{}]*\\(?:BCN|BCK|BCP|BCF|BCMass|BCComb)\{', source)
assert 'G10_T2_L1_C4_practice_activity' not in source
protected = json.loads((review/'protected-before.json').read_text(encoding='utf-8-sig'))
concurrent = []
for item in protected:
    path = Path(item['Path'])
    current_hash = hashlib.sha256(path.read_bytes()).hexdigest().upper()
    if current_hash != item['Hash']:
        assert path.name == 'G10_T2_L1_C4_practice_activity.tex', path
        concurrent.append({'path': str(path), 'before': item['Hash'], 'current': current_hash})
reference = (root/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex').read_text(encoding='utf-8')
assert 'A student serves four customers over one weekend. Each independently buys a premium print with probability 2/5; otherwise, they buy nothing.' in reference
assert 'A freelancer has three paid livestream sessions booked for one day. Each independently has a home-internet disruption with probability 1/10; otherwise, it runs without disruption.' in reference
for expected in [r'\newcommand{\TrialCount}[1]{\HLObservationCount{#1}}',
                 r'\newcommand{\Count}[1]{\GTenHLValue{#1}}',
                 r'\newcommand{\SuccessProb}[1]{\HLSuccessProbability{#1}}',
                 r'\newcommand{\FailureProb}[1]{\HLComplementProbability{#1}}',
                 r'\HLProbability{P_p(}\Count{X}=\Count{k}']:
    assert expected in reference, expected
report = {
    'customer_subsets': customers, 'customer_patterns': customer_patterns,
    'session_subsets': sessions, 'session_patterns': session_patterns,
    'row_n4': [1, 4, 6, 4, 1],
    'factorial_formula_boundaries_symmetry_ordered_multiplicity': 'passed for n=0..8',
    'worked_coefficients_and_answers': [6, 1, 1, 3, 3, 4],
    'one_pattern_probability': str(one), 'one_pattern_decimal': float(one),
    'aggregate_probability': str(aggregate), 'aggregate_decimal': float(aggregate),
    'six_questions_then_separate_answers': True,
    'default_highlights_preserved': True,
    'protected_files_unchanged': len(protected)-len(concurrent),
    'concurrent_reference_edits_not_made_by_this_task': concurrent,
    'current_reference_contexts_notation_and_semantic_roles_rechecked': True
}
(review/'content-checks.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
