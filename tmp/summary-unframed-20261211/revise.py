from pathlib import Path
import re, json

root = Path(__file__).resolve().parent
name = 'G10_T2_L1_C1C2_exam_solution_1_1'
target = root.parents[1] / 'book/grade10/term_2/4-learning_evidences' / (name + '.tex')
raw = (root / 'before' / (name + '.tex')).read_bytes()
text = raw.decode('utf-8')
marker = r'\section*{Summarized solutions}'
prefix, summary = text.split(marker, 1)
summary = summary.replace('\r\n', '\n')

def argument(s, start):
    assert s[start] == '{'
    depth = 1
    i = start + 1
    while depth:
        if s[i] == '\\':
            i += 2
            continue
        depth += (s[i] == '{') - (s[i] == '}')
        i += 1
    return s[start + 1:i - 1], i

def boxes(s):
    result = []
    for m in re.finditer(r'\\RequiredResultBox\{', s):
        result.append(argument(s, m.end() - 1)[0])
    return result

questions = re.split(r'(?=\\subsection\*\{Question \d)', summary)[1:]
inventory = []
out = [marker, r'\label{sec:summarized-solutions}',
       r'\addcontentsline{toc}{section}{Summarized solutions}',
       r'\begingroup',
       r'\setlength{\parskip}{2pt}',
       r'\setlength{\abovedisplayskip}{4pt}',
       r'\setlength{\belowdisplayskip}{4pt}',
       r'\setlength{\abovedisplayshortskip}{2pt}',
       r'\setlength{\belowdisplayshortskip}{2pt}',
       r'\setlength{\tabcolsep}{5pt}',
       '% Unframed local width budgets include the 12pt column gap.',
       '% Tables use natural widths including tabcolsep; plots reserve label space.']

def variable(s):
    m = re.search(r'\\KeyVariable\{', s)
    if not m:
        return s
    desc, end = argument(s, m.end() - 1)
    support, end = argument(s, end)
    replacement = (r'\textbf{Random variable:} $\GTenHLValue{X}$: ' + desc +
                   r'.\par' + '\n' + r'\textbf{Support:} ' + support +
                   r'.\quad\mbox{\textbf{Units:} \GTenHLValue{USD}.}\par')
    return s[:m.start()] + replacement + s[end:]

def clean(s):
    s = variable(s)
    s = s.removeprefix('%\n').strip()
    s = s.replace('% mdframed has already deducted its rules and padding.\n', '')
    s = s.replace(r'\\[4pt]', r'\\[1pt]').replace(r'\\[2pt]', r'\\[1pt]')
    s = s.replace(r'\\[3pt]', r'\\[1pt]')
    s = s.replace(r'\medskip', r'\par\smallskip')
    s = s.replace(r'.34\linewidth-6pt', r'.32\linewidth-6pt')
    s = s.replace(r'.66\linewidth-6pt', r'.68\linewidth-6pt')
    s = s.replace(r'width=.94\linewidth', r'width=\dimexpr\linewidth-20pt\relax')
    s = s.replace(r'\begin{center}', r'\par\smallskip{\centering')
    s = s.replace(r'\end{center}', r'\par}\smallskip')
    return s

def heading(s):
    return r'\par\Needspace{4\baselineskip}\textbf{' + s + r'}\par\nopagebreak'

for q, source in enumerate(questions, 1):
    contents = boxes(source)
    assert len(contents) == (3 if q <= 2 else 5)
    inventory.append({'question': q, 'boxes': contents})
    title = source.splitlines()[0]
    # Reserve the actual opening group: heading, definition and mapping table.
    # The 8cm/10cm budgets cover its 8/9 outcome rows at the current type size.
    opening = r'10\baselineskip' if q <= 2 else ('10cm' if q == 6 else '8cm')
    out += [r'\par\Needspace{' + opening + '}', title]
    if q <= 2:
        out += [heading('Task 1 (a).'), clean(contents[0]), heading('Task 2 (b).')]
        # Preserve both tables and the outcome order while using the free width.
        body = clean(contents[1])
        tables = list(re.finditer(r'\\begin\{tabular\}.*?\\end\{tabular\}', body, re.S))
        assert len(tables) == 2
        intro = body[:body.index(r'\par\smallskip{\centering')].strip()
        tail = body[body.rindex(r'\par}\smallskip') + len(r'\par}\smallskip'):].strip()
        pair = (intro + '\n' + r'\par\smallskip\noindent' + '\n' +
                r'\begin{minipage}[c]{\dimexpr .55\linewidth-6pt\relax}\centering' + '\n' +
                tables[0].group() + '\n' + r'\end{minipage}\hspace{12pt}%' + '\n' +
                r'\begin{minipage}[c]{\dimexpr .45\linewidth-6pt\relax}\centering' + '\n' +
                tables[1].group() + '\n' + r'\par\smallskip ' + tail + '\n' +
                r'\end{minipage}\par\smallskip')
        interpretation = clean(contents[2]).replace(r'\textbf{Interpretation}\par\smallskip', '', 1).strip()
        out += [pair, heading('Task 3 (c). Interpretation'), interpretation]
    else:
        interpretation = clean(contents[4]).replace(r'\textbf{Interpretation}\par\smallskip', '', 1).strip()
        out += [heading('Task 1.'), clean(contents[0]), clean(contents[1]),
                heading('Task 2.'), clean(contents[2]),
                '% Reserve the step plot, its labels, and the following task opening.',
                r'\Needspace{\dimexpr 4.1cm+5\baselineskip\relax}', clean(contents[3]),
                heading('Task 3 (c). Interpretation'), interpretation]
out += [r'\par\smallskip\secInicio[][sec:summarized-solutions]', r'\endgroup']
result = prefix + '\n\n'.join(out) + '\r\n\r\n' + text[text.rindex(r'\end{document}'):]
target.write_bytes(result.encode('utf-8'))
(root / 'inventory.json').write_text(json.dumps(inventory, indent=2), encoding='utf-8')
assert target.read_bytes().split(marker.encode())[0] == raw.split(marker.encode())[0]
print('Preserved prefix byte-for-byte; extracted all', sum(len(q['boxes']) for q in inventory), 'boxes.')
