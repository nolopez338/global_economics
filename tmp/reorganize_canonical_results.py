from pathlib import Path
import re, json, difflib

ROOT = Path(__file__).resolve().parents[1]
TASK = Path((ROOT / 'tmp/canonical-results-current.txt').read_text().strip())
SOURCE = ROOT / 'book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex'
original = (TASK / 'before' / SOURCE.name).read_text(encoding='utf-8')

def group_end(s, start):
    depth = 0
    i = start
    while i < len(s):
        if s[i] == '\\':
            i += 2
            continue
        if s[i] == '%':
            i = s.find('\n', i)
            if i < 0: raise ValueError('Unterminated comment')
            continue
        if s[i] == '{': depth += 1
        elif s[i] == '}':
            depth -= 1
            if depth == 0: return i + 1
        i += 1
    raise ValueError('Unbalanced argument')

def boxes(s):
    result = []
    for m in re.finditer(r'\\(RequiredResultBox|InterpretationBox)\{', s):
        end = group_end(s, m.end()-1)
        result.append((m.start(), end, m.group(1), s[m.end():end-1]))
    return result

def extract(s, environment):
    return re.findall(r'\\begin\{' + environment + r'\}.*?\\end\{' + environment + r'\}', s, re.S)

def pair(left, right, fraction):
    # linewidth here is already the frame's inner width. Budget one 12pt gap.
    return (r'% mdframed has already deducted its rules and padding.' + '\n'
            + r'\edef\ResultPairLeftWidth{\the\dimexpr ' + fraction[0] + r'\linewidth-6pt\relax}%' + '\n'
            + r'\edef\ResultPairRightWidth{\the\dimexpr ' + fraction[1] + r'\linewidth-6pt\relax}%' + '\n'
            + r'\begin{center}%' + '\n'
            + r'\begin{minipage}[c]{\ResultPairLeftWidth}%' + '\n'
            + r'\centering' + '\n' + left.strip() + '\n'
            + r'\end{minipage}%' + '\n' + r'\hspace{12pt}%' + '\n'
            + r'\begin{minipage}[c]{\ResultPairRightWidth}%' + '\n'
            + r'\centering' + '\n' + right.strip() + '\n'
            + r'\end{minipage}%' + '\n' + r'\end{center}' + '\n')

def pmf(body):
    tables, graphs = extract(body, 'tabular'), extract(body, 'tikzpicture')
    assert len(tables) == len(graphs) == 1
    zero = re.search(r'\$\\GTenHLProbability\{p_X\(.*?for all other\s*\$\\GTenHLValue\{x\}\$\.', body, re.S)
    assert zero
    return pair(tables[0] + '\n\\medskip\n' + zero.group(), graphs[0], ('.34', '.66'))

def cdf_function(body):
    m = re.search(r'(?<!\\)\\\[.*?\\begin\{cases\}.*?\\end\{cases\}.*?\\\]', body, re.S)
    assert m
    return m.group()

def cdf_pair(body, function=None):
    table = extract(body, 'tabular')[0]
    function = function or cdf_function(body)
    # Put the function name above its cases so ordinary-size notation fits.
    equation = function[2:-2].strip()
    lhs, cases = equation.split(r'\begin{cases}', 1)
    function = '\\[\\begin{gathered}\n' + lhs.strip() + '\\\\[3pt]\n\\begin{cases}' + cases + '\n\\end{gathered}\\]'
    intro = body.lstrip('%\n\t ').split(r'\begin{center}', 1)[0].strip()
    return intro + '\n' + pair(table, function, ('.44', '.56'))

def canonical(body):
    return '\\RequiredResultBox{%\n' + body.strip() + '\n}'

main_start = original.index(r'\sectionScored{Museum audio guide charges}')
summary_start = original.index(r'\section*{Summarized solutions}')
main = original[main_start:summary_start]
main_sections = list(re.finditer(r'\\sectionScored\{', main))
summary = original[summary_start:]
summary_sections = list(re.finditer(r'\\subsection\*\{Question ([1-6]) ---', summary))
changes, inventory, functions = [], [], {}
for idx, m in enumerate(main_sections):
    number = idx + 3
    start = main_start + m.start()
    end = main_start + (main_sections[idx+1].start() if idx+1 < len(main_sections) else len(main))
    section = original[start:end]
    found = boxes(section)
    assert len(found) == 5, (number, len(found))
    inventory.append({'section': 'detailed', 'problem': number, 'before': [b[2] for b in found], 'after': 5})
    functions[number] = cdf_function(found[2][3])
    replacements = [None, pmf(found[1][3]), cdf_pair(found[2][3]), None, None]
    if number == 4:
        # The repeated table/function are semantically identical to box 3.
        compact = lambda s: re.sub(r'\s+', '', s)
        assert compact(extract(found[2][3], 'tabular')[0]) == compact(extract(found[3][3], 'tabular')[0])
        # A line break in the highlighted function name does not change TeX.
        assert compact(functions[number]) == compact(cdf_function(found[3][3])), (functions[number], cdf_function(found[3][3]))
        replacements[3] = '\\begin{center}%\n' + extract(found[3][3], 'tikzpicture')[0] + '\n\\end{center}\n'
    for b, replacement in zip(found, replacements):
        if replacement is not None:
            changes.append((start+b[0], start+b[1], canonical(replacement)))

for idx, m in enumerate(summary_sections):
    number = int(m.group(1))
    if number < 3: continue
    start = summary_start + m.start()
    end = summary_start + (summary_sections[idx+1].start() if idx+1 < len(summary_sections) else len(summary))
    section = original[start:end]
    found = boxes(section)
    assert len(found) == 4
    inventory.append({'section': 'summary', 'problem': number, 'before': [b[2] for b in found], 'after': 5})
    b = found[1]
    changes.append((start+b[0], start+b[1], canonical(pmf(b[3]))))
    b = found[2]
    graph = extract(b[3], 'tikzpicture')
    assert len(graph) == 1
    replacement = canonical(cdf_pair(b[3], functions[number])) + '\n\n' + canonical('\\begin{center}%\n' + graph[0] + '\n\\end{center}\n')
    changes.append((start+b[0], start+b[1], replacement))

revised = original
for start, end, value in sorted(changes, reverse=True):
    revised = revised[:start] + value + revised[end:]

definition = (r'\newcommand{\InterpretationBox}[1]{%' + '\n'
              + r'  \RequiredResultBox{%' + '\n'
              + r'    \textbf{Interpretation}\par\smallskip' + '\n'
              + r'    #1}%' + '\n' + '}' + '\n')
assert revised.count(definition) == 1
revised = revised.replace(definition, '')
revised = revised.replace(r'\InterpretationBox{', r'\RequiredResultBox{\textbf{Interpretation}\par\smallskip' + '\n')
assert r'\InterpretationBox' not in revised

# All edits are replacements of inventoried boxes, plus exact normalization.
expected_outside = original
for start, end, _ in sorted(changes, reverse=True):
    expected_outside = expected_outside[:start] + '<AFFECTED BOX>' + expected_outside[end:]
expected_outside = expected_outside.replace(definition, '').replace(r'\InterpretationBox{', r'\RequiredResultBox{\textbf{Interpretation}\par\smallskip' + '\n')
actual_outside = revised
for start, end, value in sorted(changes, reverse=True):
    # Each generated value occurs once in its scoped position; replace in order below.
    pass
# Apply markers to the generated string in original forward order.
cursor = 0
parts = []
for start, end, value in sorted(changes):
    unchanged = original[cursor:start]
    parts.append(unchanged)
    parts.append('<AFFECTED BOX>')
    cursor = end
parts.append(original[cursor:])
assert ''.join(parts).replace(definition, '').replace(r'\InterpretationBox{', r'\RequiredResultBox{\textbf{Interpretation}\par\smallskip' + '\n') == expected_outside

(TASK / 'inventory.json').write_text(json.dumps(inventory, indent=2))
(TASK / 'source.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True), revised.splitlines(True), fromfile='workspace-before', tofile='revised')), encoding='utf-8')
SOURCE.write_bytes(revised.replace('\n', '\r\n').encode('utf-8'))
print(json.dumps(inventory, indent=2))
print('Replaced only inventoried boxes and normalized all interpretation calls; preserved outer definition.')
