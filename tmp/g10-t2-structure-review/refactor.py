from pathlib import Path
import re, json, hashlib, sys

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
SOURCE = ROOT / 'book/grade10/term_2/1-practice_activities'
mapping = {}

def replace_once(s, old, new):
    assert s.count(old) == 1, (old[:100], s.count(old))
    return s.replace(old, new, 1)

def criteria(s, c):
    s = s.replace(r'\section*{Evaluated criterion}', r'\section*{Evaluated criteria}')
    s = re.sub(r'\\addcontentsline\{toc\}\{section\}\{Evaluated criteri(?:on|a)\}\s*', '', s)
    pat = (r'\\textbf\{Evaluated criteria --- C1:\} ([^\n]+)' if c == 1
           else rf'\\textbf\{{C{c}:\}} ([^\n]+)')
    def wrap(m):
        return ('\\section*{Evaluated criteria}\n' if c == 1 else '') + '\\begin{description}\n' + rf'\item[\textbf{{C{c}}}] ' + m[1] + '\n\\end{description}'
    return re.sub(pat, wrap, s)

def problem_list(entries):
    return '\\SectionProblemsTableOfContents{\n' + ' \\\\\n'.join(rf'    \SectionProblemLink{{{label}}}{{{title}}}' for label, title in entries) + '\n}\n\\par\\medskip\n'

def finish(s, c):
    # Preserve every existing label; add a standard introduction alias if absent.
    if r'\label{sec:introduction}' not in s:
        s = s.replace(r'\section{Introduction}', r'\section{Introduction}\label{sec:introduction}', 1)
    return s

def long_activity(s, c):
    s = criteria(s, c)
    if c in (1, 2):
        a = s.index(r'\setcounter{tocdepth}')
        b = s.index(r'\tableofcontents', a) + len(r'\tableofcontents')
        toc = s[a:b]
        s = s[:a] + s[b:]
        # Contents must directly follow the title (before existing criteria/instructions).
        a = s.index(r'\maketitle') + len(r'\maketitle')
        s = s[:a] + '\n' + toc + s[a:]
        # Move the existing legend, including its explanation, into Introduction.
        a = s.index(r'\phantomsection\label{tab:highlight-legend}')
        if c == 2:
            a = s.rfind(r'\subsection*{Highlight legend}', 0, a)
        b = s.index(r'\section{Introduction}', a)
        legend = s[a:b].strip()
        if c == 1:
            legend = '\\subsection*{Highlight legend}\n' + legend
        s = s[:a] + s[b:]
        intro = re.search(r'\\section\{Introduction\}(?:\\label\{[^}]+\})+', s)
        s = s[:intro.start()] + '\\clearpage\n' + intro[0] + '\n' + legend + '\n' + s[intro.end():]
    elif c == 3:
        a = s.index(r'\clearpage\section*{Highlight legend}')
        b = s.index(r'\clearpage\section{Introduction}', a)
        legend = s[a:b].replace(r'\clearpage\section*{Highlight legend}', r'\subsection*{Highlight legend}').strip()
        s = s[:a] + s[b:]
        intro = re.search(r'\\section\{Introduction\}\\label\{[^}]+\}', s)
        s = s[:intro.end()] + '\n' + legend + '\n' + s[intro.end():]
    if c == 1:
        s = s.replace('\\vspace{-2\\baselineskip}\n', '', 1)
        for i in (1, 2, 3):
            s = s.replace(rf'{{1}}/{{#2-{i}}}', rf'{{1-{i}}}/{{#2-{i}}}')
            s = s.replace(rf'\TaskHyperref{{#1-{i}}}{{\taskheading{{{i}}}}}', rf'\TaskHyperref{{#1-{i}}}{{\textbf{{C1-{i}}}\enspace\taskheading{{{i}}}}}')
        s = s.replace(r'\noindent\taskheading{#2}\par\nopagebreak', r'\noindent\textbf{C1-#2}\enspace\taskheading{#2}\par\nopagebreak')
        # Add returns at each already existing solution-stage boundary.
        body_start = s.index(r'\begin{document}')
        head, body = s[:body_start], s[body_start:]
        matches = list(re.finditer(r'\\subsection\{[^\n]+', body))
        for m in reversed(matches):
            end = next((n.start() for n in matches if n.start() > m.start()), len(body))
            block = body[m.start():end]
            stages = list(re.finditer(r'\\solutiontask\{([^}]+)\}\{([123])\}', block))
            if stages:
                ret = re.search(r'\\secInicio\[([^\]]+)\]\[([^\]]+)\]', block)
                assert ret
                for st in reversed(stages[1:]):
                    block = block[:st.start()] + ret[0] + '\n\n' + block[st.start():]
                body = body[:m.start()] + block + body[end:]
        s = head + body
    if c == 2:
        s = s.replace('{2}/{sol:#2-1}', '{2-1}/{sol:#2-1}').replace('{2}/{sol:#2-2}', '{2-2}/{sol:#2-2}')
        s = s.replace(r'\subsubsection*{\taskheading{#2}}', r'\subsubsection*{C2-#2\enspace\taskheading{#2}}')
    if c in (3, 4):
        # Explicit indices match the two existing tasks of every problem.
        s = re.sub(rf'\{{{c}\}}/\{{(sol:[^}}]+)-(model|decision)\}}', lambda m: '{'+str(c)+'-'+('1' if m[2]=='model' else '2')+'}/{'+m[1]+'-'+m[2]+'}', s)
        for i in (1, 2):
            s = s.replace(rf'\subsubsection*{{Task {i} --- Worked solution}}', rf'\subsubsection*{{C{c}-{i} --- Task {i} --- Worked solution}}')
    if c == 3:
        # Introductory tasks share existing explanations; add precise targets,
        # leaving the repeated highlighted statements and all reasoning intact.
        for word, num in [('one', 'One'), ('two', 'Two')]:
            start = s.index(rf'\subsection{{Introductory example {1 if word=="one" else 2}:')
            end = s.index(r'\subsection', start + 12)
            block = s[start:end]
            old = '\\CThreePlain{\\CThreeIntroTaskOne}\n\\CThreePlain{\\CThreeIntroTaskTwo}'
            new = '\\QuestionsTasks[sec:t2-c3-introduction]{\n' + rf'{{3-1}}/{{sol:c3-intro-{word}-model}}/{{\CThreePlain{{\CThreeIntroTaskOne}}}},' + '\n' + rf'{{3-2}}/{{sol:c3-intro-{word}-decision}}/{{\CThreePlain{{\CThreeIntroTaskTwo}}}}' + '\n}'
            block = replace_once(block, old, new)
            marker = r'\paragraph{Worked explanation --- highlighted statement.}'
            block = replace_once(block, marker, rf'\subsubsection*{{C3-1 --- Worked explanation}}\label{{sol:c3-intro-{word}-model}}'+'\n'+marker)
            marker = '\\clearpage\n\\CThreeIntroTaskTwo'
            block = replace_once(block, marker, rf'\secInicio[ex:intro-{word}][sec:t2-c3-introduction]'+'\n\\clearpage\n'+rf'\subsubsection*{{C3-2 --- Worked explanation}}\label{{sol:c3-intro-{word}-decision}}'+'\n\\CThreeIntroTaskTwo')
            block = re.sub(r'\\clearpage\s*$', '', block)
            block = block.rstrip() + '\n' + rf'\secInicio[ex:intro-{word}][sec:t2-c3-introduction]' + '\n\\clearpage\n\n'
            s = s[:start] + block + s[end:]
        s = s.replace(r'\secInicio[][sec:t2-c3-introduction]'+'\n\\clearpage\n\\section{General', r'\secInicio[][sec:t2-c3-notation]'+'\n\\clearpage\n\\section{General')
    return finish(s, c)

def short_activity(s, c):
    s = criteria(s, c)
    s = s.replace(r'\section{Introduction}', '\\clearpage\n\\section{Introduction}', 1)
    # Slice original top-level sections without rewriting their body content.
    starts = list(re.finditer(r'\\section\{([^}]+)\}', s))
    front = s[:starts[0].start()]
    sections = {}
    for i, m in enumerate(starts):
        end = starts[i+1].start() if i+1<len(starts) else s.index(r'\end{document}')
        sections[m[1]] = s[m.start():end]
    intro = sections['Introduction']
    general = sections['General worked problems']
    parts = list(re.finditer(r'\\subsection\{([^}]+)\}', general))
    assert len(parts)==3
    first = general[parts[0].start():parts[1].start()]
    bridge = general[parts[1].start():parts[2].start()]
    advanced_first = general[parts[2].start():]
    notation = sections['Notation reference and practice procedure'].replace('Notation reference and practice procedure', 'Notation Reference and Practice Procedure',1)
    notation = notation.replace(r'\section{Notation Reference and Practice Procedure}', rf'\section{{Notation Reference and Practice Procedure}}\label{{sec:t2-c{c}-notation}}',1)
    enum = notation.index(r'\begin{enumerate}')
    # Detailed reference first; existing bridge, then the existing procedure.
    notation = notation[:enum] + bridge + '\n\\subsection{Practice procedure}\n' + notation[enum:]
    groups = []
    for name in ['Foundational contextual practice','Intermediate contextual practice','Advanced contextual practice']:
        block = sections[name]
        # Keep the old group anchors on the containing numbered stage.
        block = re.sub(r'\\section\{[^}]+\}\\label\{[^}]+\}', lambda m: r'\subsection*{'+name+'}', block, count=1)
        groups.append(block)
    general_label = f'sec:t2-c{c}-general'
    advanced_label = f'sec:t2-c{c}-advanced'
    general_body = first + groups[0] + groups[1]
    advanced_body = advanced_first + groups[2]
    entries = [[], []]
    taskmap = []
    def convert(block, group, target):
        problems = list(re.finditer(r'\\subsection\{([^}]+)\}(?:\\label\{([^}]+)\})?', block))
        for i, m in reversed(list(enumerate(problems))):
            end = problems[i+1].start() if i+1<len(problems) else len(block)
            chunk = block[m.start():end]
            # Only one existing item per problem; retain its compound wording.
            q = re.search(r'\\textbf\{Questions/Tasks\}\s*\\begin\{enumerate\}\s*\\item ([\s\S]*?)\\end\{enumerate\}', chunk)
            assert q, (c,m[1])
            assert r'\item' not in q[1]
            label = m[2] or f'prob:c{c}-'+('general' if target==0 else 'advanced')+f'-{i+1}'
            sol = f'sol:c{c}-'+('general' if target==0 else 'advanced')+f'-{i+1}'
            taskmap.append({'problem':m[1],'problem_label':label,'criterion':f'C{c}', 'solution_label':sol,'task':q[1].strip(),'shared_solution':True})
            chunk = chunk[:q.start()] + rf'\QuestionsTasks[{group}]{{'+'\n'+rf'{{{c}}}/{{{sol}}}/{{'+q[1].strip()+'}\n}\n' + chunk[q.end():]
            if not m[2]:
                chunk = chunk.replace(m[0], m[0]+rf'\label{{{label}}}',1)
            chunk = chunk.replace(r'\subsubsection*{Complete worked solution}', rf'\subsubsection*{{C{c} --- Complete worked solution}}\label{{{sol}}}',1)
            chunk = re.sub(r'\\secInicio(?:\[[^\]]*\]){0,2}\s*', '', chunk)
            # Keep the return attached to the worked reasoning, before any next
            # unnumbered contextual heading or pagination reservation.
            next_heading = re.search(r'\\subsection\*', chunk)
            tail = ''
            if next_heading:
                tail = chunk[next_heading.start():]
                chunk = chunk[:next_heading.start()]
            reservation = re.search(r'(?:\\Needspace\{[^}]+\}\s*)+$', chunk)
            if reservation:
                tail = reservation[0] + tail
                chunk = chunk[:reservation.start()]
            chunk = '\\Needspace{14\\baselineskip}\n' + chunk.rstrip() + '\n' + rf'\secInicio[{label}][{group}]' + '\n\n' + tail
            entries[target].insert(0,(label,m[1]))
            block = block[:m.start()] + chunk + block[end:]
        return block
    general_body = convert(general_body,general_label,0)
    advanced_body = convert(advanced_body,advanced_label,1)
    mapping[str(c)] = taskmap
    general = rf'\section{{General Worked Problems}}\label{{{general_label}}}\label{{sec:t2-c{c}-foundational}}\label{{sec:t2-c{c}-intermediate}}'+'\n'+problem_list(entries[0])+general_body
    advanced = rf'\section{{Advanced Problems}}\label{{{advanced_label}}}'+'\n'+problem_list(entries[1])+advanced_body
    closing = sections['Closing reference: key ideas and common errors'].replace(r'\section{',r'\subsection*{',1)
    return finish(front + intro + '\n\\clearpage\n' + notation + '\n\\clearpage\n' + general + '\n\\clearpage\n' + advanced + closing + '\\end{document}\n',c)

for path in sorted((WORK/'baseline').glob('*.tex')):
    c = int(re.search(r'_C(\d)_',path.name)[1])
    if len(sys.argv)>1 and str(c) not in sys.argv[1:]:
        continue
    original = path.read_text(encoding='utf-8')
    updated = long_activity(original,c) if c<=4 else short_activity(original,c)
    (SOURCE/path.name).write_text(updated,encoding='utf-8',newline='\n')
    print(path.name, len(original), '->',len(updated))
(WORK/'task-solution-mapping.json').write_text(json.dumps(mapping,indent=2),encoding='utf-8')
