"""Task-specific source transformation; original.tex is the workspace snapshot."""
from pathlib import Path
import re
import json
import textwrap

root = Path(__file__).parent
target = root.parents[1] / 'book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex'
source = (root / 'original.tex').read_text(encoding='utf-8')

def group(text, start, opening='{', closing='}'):
    assert text[start] == opening
    depth = 1
    pos = start + 1
    while depth:
        if text[pos] == '\\':
            pos += 2
            continue
        if text[pos] == '%':
            pos = text.index('\n', pos) + 1
            continue
        if text[pos] == opening:
            depth += 1
        elif text[pos] == closing:
            depth -= 1
        pos += 1
    return text[start + 1:pos - 1], pos

helpers = {}
spans = []
for match in re.finditer(r'\\newcommand\{\\(Q(?:One|Two|Three|Four|Five|Six)[A-Za-z]+|CreditDescription)\}', source):
    name = match[1]
    pos = match.end()
    argc = 0
    default = None
    if source[pos] == '[':
        arg, pos = group(source, pos, '[', ']')
        argc = int(arg)
        if source[pos] == '[':
            default, pos = group(source, pos, '[', ']')
    body, end = group(source, pos)
    helpers[name] = (argc, default, body)
    spans.append((match.start(), end))

for start, end in reversed(spans):
    source = source[:start] + source[end:]

counts = {}

def native_graph(body):
    """Lay out these eight source graphs without changing their TeX tokens."""
    start = body.index(r'\begin{axis}[') + len(r'\begin{axis}')
    options, end = group(body, start, '[', ']')
    parts = []
    begin = 0
    depth = 0
    pos = 0
    while pos < len(options):
        char = options[pos]
        if char == '\\':
            pos += 2
            continue
        depth += (char == '{') - (char == '}')
        if char == ',' and depth == 0:
            parts.append(options[begin:pos])
            begin = pos + 1
        pos += 1
    parts.append(options[begin:])
    body = body[:start] + '[%\n      ' + ',%\n      '.join(parts) + '%\n    ]' + body[end:]
    body = body.replace(r'\begin{center}\begin{tikzpicture}\begin{axis}', '\\begin{center}%\n  \\begin{tikzpicture}%\n    \\begin{axis}')
    body = body.replace(r'\end{axis}\end{tikzpicture}\end{center}', '    \\end{axis}%\n  \\end{tikzpicture}%\n\\end{center}')
    body = re.sub(r'^(\\(?:draw|addplot)\b)', r'      \1', body, flags=re.M)
    return body

for name, (argc, default, body) in helpers.items():
    pattern = re.compile(r'\\' + name + r'(?![A-Za-z])')
    counts[name] = len(pattern.findall(source))
    assert counts[name] <= 2 or name == 'CreditDescription', (name, counts[name])
    while match := pattern.search(source):
        end = match.end()
        # TeX discards source whitespace following a control word. The
        # optional-argument dispatcher also skips it while looking ahead.
        while end < len(source) and source[end].isspace():
            end += 1
        replacement = body
        if argc:
            if default is not None:
                if source[end] == '[':
                    arg, end = group(source, end, '[', ']')
                else:
                    arg = default
            else:
                arg, end = group(source, end)
            replacement = replacement.replace('#1', arg)
        if name != 'CreditDescription':
            if name.endswith('Graph'):
                replacement = native_graph(replacement)
            # Separate native environment boundaries without adding TeX spaces.
            replacement = replacement.replace(r'\begin{center}\begin{tabular}', '\\begin{center}%\n  \\begin{tabular}')
            replacement = replacement.replace(r'\begin{center}\begin{tikzpicture}\begin{axis}', '\\begin{center}%\n  \\begin{tikzpicture}%\n    \\begin{axis}')
            replacement = replacement.replace(r'\end{axis}\end{tikzpicture}\end{center}', '\\end{axis}%\n  \\end{tikzpicture}%\n\\end{center}')
            replacement = replacement.replace(r'\bottomrule\end{tabular}\end{center}', '\\bottomrule\n  \\end{tabular}%\n\\end{center}')
            # Break only at existing ordinary spaces; leave comments intact.
            replacement = '\n'.join(
                textwrap.fill(line, width=110, break_long_words=False,
                              break_on_hyphens=False, replace_whitespace=False)
                if not name.endswith('Graph') and '%' not in line and len(line) > 110 else line
                for line in replacement.split('\n'))
        source = source[:match.start()] + replacement + source[end:]

# This frame already receives the identical local KeyVariable definition
# from RequiredResultBox. Remove the redundant override, preserving its scope.
start = source.index('% This definition is scoped to the frame; other invocations keep their layout.')
definition = source.index('\\renewcommand{\\KeyVariable}[2]', start)
body_start = definition + len('\\renewcommand{\\KeyVariable}[2]')
_, end = group(source, body_start)
assert source[end:end + 2] == '%\n'
source = source[:start] + source[end + 2:]

# All twelve variable summaries are inside result frames. Give the retained
# summary helper their actual column specification once, instead of defining
# it afresh in every frame (the outer, non-ragged version was never used).
start = source.index('    \\renewcommand{\\KeyVariable}[2]')
body_start = start + len('    \\renewcommand{\\KeyVariable}[2]')
variable_body, end = group(source, body_start)
source = source[:start] + source[end + 2:]
start = source.index('\\newcommand{\\KeyVariable}[2]')
body_start = start + len('\\newcommand{\\KeyVariable}[2]')
_, end = group(source, body_start)
variable_body = re.sub(r'^    ', '', variable_body, flags=re.M).replace('##', '#')
source = source[:body_start + 1] + variable_body + source[end - 1:]

# The named frame style had only one written use. Keep its options at that
# use instead of retaining another presentation layer.
start = source.index('\\mdfdefinestyle{requiredResult}')
body_start = start + len('\\mdfdefinestyle{requiredResult}')
style, end = group(source, body_start)
source = source[:start] + source[end + 1:]
source = source.replace('style=requiredResult,', style + ',\n    ')

# Each comparison has a local support style used on just its two axes.
# Write the same options on those axes, leaving shared multi-use styles alone.
while match := re.search(r'\\pgfplotsset\{keySupport/\.style=\{', source):
    style, end = group(source, match.end() - 1)
    assert source[end] == '}'
    block_end = source.index('\\end{tikzpicture}', end)
    block = source[end + 1:block_end]
    assert block.count('keyCombined,keySupport,') == 2
    block = block.replace('keyCombined,keySupport,', 'keyCombined,' + style + ',')
    source = source[:match.start()] + block + source[block_end:]

source = source.replace('% Shared result-only content keeps detailed and summarized answers consistent.\n', '')
source = re.sub(r'^[ \t]*%\n', '', source, flags=re.M)
source = re.sub(r'\n{3,}', '\n\n', source)

target.write_text(source, encoding='utf-8', newline='\r\n')
(root / 'inlined-helper-counts.json').write_text(json.dumps(counts, indent=2), encoding='utf-8')
print(json.dumps(counts, indent=2))
