from pathlib import Path
from fractions import Fraction
import re
import json

root = Path(__file__).resolve().parents[2]
task = Path(__file__).resolve().parent
target = root / 'book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex'
original = (task / 'original.tex').read_text(encoding='utf-8')

# This audit is specific to the current document and its existing table rows.
tables = list(re.finditer(r'\\begin\{(tabularx?|longtable)\}.*?\\end\{\1\}', original, re.S))
inventory = []
updates = []
for match in tables:
    table = match.group()
    heading = table.split(r'\toprule', 1)[-1].split(r'\midrule', 1)[0]
    plain = re.sub(r'\\[A-Za-z@]+\*?(?:\[[^\]]*\])?', ' ', heading)
    plain = re.sub(r'[^A-Za-z0-9 ]+', ' ', plain)
    plain = ' '.join(plain.split())
    qualifies = all(x in plain for x in ['outcome', 'Probability calculation', 'Exact probability', 'X'])
    inventory.append({'line': original.count('\n', 0, match.start()) + 1,
                      'header': plain, 'qualifies': qualifies})
    if not qualifies:
        continue
    n = int(re.search(r'\\multicolumn\{(\d+)\}\{c\}\{Probability calculation\}', table)[1])
    assert n in (3, 5)
    old_spec = (r'@{}c r@{}c@{}r@{}c@{}l r@{}c@{}l@{}c@{}l r@{}' if n == 5 else
                r'@{}c r@{}c@{}l r@{}c@{}l@{}c@{}l r@{}')
    factors_spec = r'r@{}c@{}r@{}c@{}l' if n == 5 else r'r@{}c@{}l'
    new_spec = '@{}c ' + factors_spec + ' ' + factors_spec + r' r@{}c@{}l@{}c@{}l r@{}'
    assert old_spec in table
    revised = table.replace(old_spec, new_spec, 1)
    old_header = next(line for line in table.splitlines() if 'Probability calculation' in line)
    new_header = (
        r'  \multirow{2}{*}{Ordered outcome}' + '\n'
        + f'    & \\multicolumn{{{2*n}}}{{c}}{{Probability calculation}}' + '\n'
        + r'    & \multicolumn{5}{c}{\multirow{2}{*}{Exact probability}}' + '\n'
        + r'    & \multirow{2}{*}{$\GTenHLValue{X}$ (USD)}\\' + '\n'
        + f'  \\cmidrule(lr){{2-{1+2*n}}}' + '\n'
        + f'    & \\multicolumn{{{n}}}{{c}}{{Decimal factors}}' + '\n'
        + f'    & \\multicolumn{{{n}}}{{c}}{{Rational factors}}' + '\n'
        + r'    & \multicolumn{5}{c}{} & \\\midrule'
    )
    revised = revised.replace(old_header, new_header, 1)
    rows = []
    for row in table.splitlines():
        if not row.startswith(r'$\GTenHLOutcome'):
            continue
        cells = row.split(' & ')
        decimal_cells = cells[1:n+1]
        rational_cells = []
        factors = []
        for cell in decimal_cells:
            value_match = re.fullmatch(r'\$\\GTenHLProbability\{([0-9.]+)\}\$', cell)
            if value_match:
                factor = Fraction(value_match[1])
                factors.append(factor)
                rational_cells.append(r'$\GTenHLProbability{\frac{' + str(factor.numerator)
                                      + '}{' + str(factor.denominator) + '}}$')
            else:
                assert cell == r'${}\cdot{}$'
                rational_cells.append(cell)
        product = Fraction(1)
        for factor in factors:
            product *= factor
        exact_values = [re.fullmatch(r'\$\\GTenHLProbability\{([^}]+)\}\$', cell)[1]
                        for cell in cells[n+1:n+6:2]]
        expected = [Fraction(exact_values[0]), Fraction(exact_values[1]),
                    Fraction(exact_values[2].replace(r'\%', '')) / 100]
        assert all(product == value for value in expected), (row, product, expected)
        new_row = ('  ' + cells[0] + '\n'
                   + '    & ' + ' & '.join(decimal_cells) + '\n'
                   + '    & ' + ' & '.join(rational_cells) + '\n'
                   + '    & ' + ' & '.join(cells[n+1:]))
        revised = revised.replace(row, new_row, 1)
        # Remove exactly the new cells to prove all existing row content survives.
        recovered = [c.strip() for c in new_row.split(' & ')]
        assert recovered[:n+1] + recovered[2*n+1:] == cells
        rows.append({'outcome': cells[0], 'factors': list(map(str, factors)),
                     'product': str(product), 'existing_values': exact_values})
    updates.append((match.start(), match.end(), revised, rows))

assert len(updates) == 2
result = original
for start, end, revised, rows in reversed(updates):
    result = result[:start] + revised + result[end:]
# All nonqualifying tables and all content outside the two table blocks are unchanged.
old_outside = original
new_outside = result
for start, end, revised, rows in reversed(updates):
    old_outside = old_outside[:start] + '<TABLE>' + old_outside[end:]
    new_outside = new_outside.replace(revised, '<TABLE>', 1)
assert old_outside == new_outside
assert target.read_text(encoding='utf-8') == original, 'Current source changed since backup.'
with target.open('w', encoding='utf-8', newline='\n') as stream:
    stream.write(result)
(task / 'inventory-and-math.json').write_text(json.dumps({
    'tables': inventory, 'updated_tables': len(updates),
    'verified_rows': [row for *_, rows in updates for row in rows],
    'preexisting_inconsistencies': [], 'outside_tables_unchanged': True
}, indent=2), encoding='utf-8')
print(f'Inventoried {len(tables)} tables; updated {len(updates)}; verified {sum(len(x[3]) for x in updates)} rows.')
