"""Task-specific inventory/refactor for the ten G11 T2 roots; not a reusable validator."""
from pathlib import Path
import re, json, hashlib, collections

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
SRC = ROOT / 'book/grade11/term_2/1-practice_activities'
FILES = sorted(SRC.glob('G11_T2_L*_C*_practice.tex'), key=lambda p: int(re.search(r'_C(\d+)_', p.name)[1]))
assert len(FILES) == 10

def group(s, start):
    assert s[start] == '{'
    depth, i = 1, start + 1
    while depth:
        if s[i] in '{}':
            # An escaped brace is a glyph, not a TeX argument boundary.
            n, j = 0, i - 1
            while j >= 0 and s[j] == '\\': n, j = n + 1, j - 1
            if n % 2 == 0: depth += 1 if s[i] == '{' else -1
        i += 1
    return s[start+1:i-1], i

def taskblocks(s):
    result = []
    for m in re.finditer(r'\\QuestionsTasks(?:\[[^]]*\])?\{', s):
        body, end = group(s, m.end()-1)
        entries = []
        pos = 0
        while pos < len(body):
            if body[pos] != '{': pos += 1; continue
            criterion, pos = group(body, pos)
            pos = body.index('{', pos)
            label, pos = group(body, pos)
            pos = body.index('{', pos)
            text, pos = group(body, pos)
            entries.append(dict(criterion=criterion, target=label, text=text))
        result.append(dict(start=m.start(), end=end, entries=entries))
    return result

def inventory(p, s):
    headings = []
    for m in re.finditer(r'\\(section|subsection|subsubsection)(\*?)\{', s):
        title, end = group(s, m.end()-1)
        headings.append(dict(level=m[1], starred=bool(m[2]), title=title,
                             line=s[:m.start()].count('\n')+1))
    labels = re.findall(r'\\label\{([^}]+)\}', s)
    tasks = taskblocks(s)
    for b in tasks:
        before = s[:b['start']]
        b['problem'] = (re.findall(r'\\label\{((?:prob|subsec):[^}]+)\}', before) or [None])[-1]
        b['group'] = (re.findall(r'\\section\{[^}]+\}\s*\\label\{([^}]+)\}', before) or [None])[-1]
        for e in b['entries']: assert e['target'] in labels, (p.name, e)
    return dict(file=p.name, sha256=hashlib.sha256(s.encode()).hexdigest(),
        headings=headings, labels=labels, tasks=tasks,
        dependencies=re.findall(r'\\(?:input|include)\{([^}]+)\}', s),
        environments=dict(collections.Counter(re.findall(r'\\begin\{([^}]+)\}', s))),
        instructions=re.findall(r'\\textbf\{How to practise\.\}[^\n]*', s),
        highlight_controls=[l for l in s.splitlines() if 'Highlightsfalse' in l or 'Palette' in l],
        exception='No existing practice instructions.' if 'How to practise.' not in s else '')

def index(entries):
    return '\\SectionProblemsTableOfContents{\n' + '\\\\\n'.join(
        '    \\SectionProblemLink{'+label+'}{'+title+'}' for label,title in entries) + '\n}\n'

def replace_once(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new, 1)

def transform(p, s):
    c = int(re.search(r'_C(\d+)_', p.name)[1])
    # Front-matter criterion wording remains byte-for-byte intact.
    s = re.sub(r'\\begin\{enumerate\}\[label=\\textbf\{C\\arabic\*\},start=\d+\]\s*\\item ',
               lambda m: '\\begin{description}\n\t\t\\item[\\textbf{C'+str(c)+'}] ', s, count=1)
    if c in (1, 10):
        # This is the first list, immediately below Evaluated criteria.
        at = s.index('\\section*{Evaluated criteria}')
        end = s.index('\\end{enumerate}', at)
        s = s[:end] + s[end:].replace('\\end{enumerate}', '\\end{description}', 1)
    s = re.sub(r'\\phantomsection\s*\\label\{toc\}\s*\\tableofcontents',
               lambda m: '\\phantomsection\\label{toc}\n\\tableofcontents', s, count=1)
    if c in (1, 2, 3):
        # Move the existing legend intact into Introduction. Only its heading changes.
        at = s.index('\\subsection*{Key terms and highlight guide}')
        intro = s.index('\\section{Introduction}', at)
        legend = s[at:intro]
        # Move/remove layout reservations with the heading they belong to.
        legend = re.sub(r'\s*\\Needspace\{23\\baselineskip\}\s*$', '\n', legend)
        legend = legend.replace('\\subsection*{Key terms and highlight guide}', '\\subsection*{Highlight legend}')
        s = s[:at] + s[intro:]
        s = re.sub(r'\s*\\Needspace\{19\\baselineskip\}\s*(?=\\section\{Introduction\})', '\n', s)
        m = re.search(r'\\section\{Introduction\}\s*\\label\{[^}]+\}', s)
        s = s[:m.end()] + '\n' + legend.strip() + '\n\n' + s[m.end():]
        # A standard alias supplements the stable introduction label.
        if '\\label{sec:introduction}' not in s:
            m = re.search(r'\\section\{Introduction\}\s*\\label\{[^}]+\}', s)
            s = s[:m.end()] + '\\label{sec:introduction}' + s[m.end():]
        intro = s.index('\\section{Introduction}')
        s = s[:intro] + '\\clearpage\n' + s[intro:]
    if c == 1:
        s = s.replace('\\section{Notation reference and practice procedure}', '\\section{Notation Reference and Practice Procedure}')
        s = s.replace('\\section{General Worked problems}', '\\section{General Worked Problems}')
        # A legend is unnumbered; its navigation row must not inherit the section number.
        s = s.replace('\\SectionProblemLink{subsec:c1-key-terms}{Key terms and highlight guide}',
                      '\\hyperref[subsec:c1-key-terms]{Key terms and highlight guide}')
    if c == 2:
        # The comprehensive investigation is a full worked problem, moved as one block.
        a = s.index('\\subsection{Comprehensive worked example:')
        b = s.index('\\section{Notation Reference and Practice Procedure}', a)
        block = s[a:b]
        s = s[:a] + s[b:]
        a = s.index('\\section{General Worked Problems}')
        block = block.replace('[toc:c2-introduction]', '[sec:cycling-investigation]')
        new = ('\\section{General Worked Problems --- Investigating the cycling interval}\n'
               '\\label{sec:cycling-investigation}\n' + index([('subsec:c2-comprehensive', 'Comprehensive worked example: investigate the cycling interval')]) + '\n' + block)
        s = s[:a] + new + s[a:]
        s = s.replace('\\section{General Worked Problems}\n', '\\section{General Worked Problems --- Repeated estimates and coverage}\n')
        s = s.replace('\\SectionProblemLink{subsec:c2-key-terms}{Key terms and highlight guide}',
                      '\\hyperref[subsec:c2-key-terms]{Key terms and highlight guide}')
        s = s.replace('Introduction contents:', 'Activity navigation:').replace('Introduction contents.', 'Activity navigation.')
    if c == 3:
        # Keep detailed introductory maps with their existing examples. Move only
        # the general formula/critical-value reference before the reusable procedure.
        a = s.index('\\subsection*{Relationships and critical values}')
        b = s.index('% BEGIN C3 DIAGRAMS: intro-graph-design-budget', a)
        block = s[a:b].replace('[sec:c3-introduction]', '[sec:notation-and-procedure]')
        s = s[:a] + s[b:]
        a = s.index('\\subsection{Reusable graphing procedure}')
        s = s[:a] + block + '\n' + s[a:]
    if c == 5:
        prose = 'This activity uses the symmetric, unadjusted one-proportion normal ($z$) interval. The inverse problems recover the inputs to this same procedure. All problems address C5.'
        s = replace_once(s, prose+'\n', '')
        at = s.index('\\subsection{Introductory example 1:')
        s = s[:at] + prose + '\n\n' + s[at:]
    if c == 6:
        old = '\\section{General Worked Problems}\\label{sec:worked-solution-examples}\n'
        s = replace_once(s, old, '')
        # General planning notation belongs with the existing procedure.
        a = s.index('Choose a question type:')
        b = s.index('\\subsection{Type 1:', a)
        lead = s[a:b]
        nav, formula = lead.split('\n\n', 1)
        s = s[:a] + s[b:]
        at = s.index('\\subsection{Type 1:')
        s = s[:at] + formula.strip() + '\n\\clearpage\n' + s[at:]
        families = [
          ('t1','standard-error cap', [('prob:t1-mean','Cargo records: a standard error of at most 1.5 minutes'),('prob:t1-prop','Energy eligibility: a standard error of at most 2.5 percentage points')]),
          ('t2','margin-of-error cap', [('prob:c6-1','Planning a port inspection study (C6)'),('prob:c6-2','Planning a household energy survey (C6)')]),
          ('t3','total-width cap', [('prob:t3-mean','Export processing: a total width of at most 5 minutes'),('prob:t3-prop','Energy uptake: a total width of at most 6 percentage points')]),
          ('t4','confidence target', [('prob:t4-mean','Cargo planning: support at least 95 percent confidence'),('prob:t4-prop','Subsidy planning: support at least 90 percent confidence')])]
        for n,(lab,focus,problems) in enumerate(families,1):
            pat = r'\\subsection\{(Type '+str(n)+r':[^}]+)\}\\label\{prob:'+lab+r'\}'
            m = re.search(pat,s); assert m
            heading = '\\section{General Worked Problems --- '+m[1]+'}\\label{prob:'+lab+'}'
            if n==1: heading += '\\label{sec:worked-solution-examples}'
            heading += '\n'+index(problems)+'\n'
            if n==1: heading += nav+'\n\n'
            s=s[:m.start()]+heading+s[m.end():]
            # Both tasks in each family are separate, single-criterion problems.
            for pl,_ in problems:
                begin=s.index('\\label{'+pl+'}')
                q=s.index('\\QuestionsTasks[sec:worked-solution-examples]',begin)
                s=s[:q]+s[q:].replace('\\QuestionsTasks[sec:worked-solution-examples]','\\QuestionsTasks[prob:'+lab+']',1)
                # End return target will be normalized from ownership below.
        s = re.sub(r'\\subsubsection\{', r'\\subsection{', s)
    if c == 7:
        s = replace_once(s, '\\section{General Worked Problems}\\label{sec:worked-solution-examples}\n', '')
        s = re.sub(r'\\subsection\{(Family [1-4]:[^}]+)\}\\label\{(sec:family-[^}]+)\}',
            lambda m: '\\section{General Worked Problems --- '+m[1]+'}\\label{'+m[2]+'}'+('\\label{sec:worked-solution-examples}' if m[2]=='sec:family-one' else ''), s)
        s = re.sub(r'\\subsubsection\{', r'\\subsection{', s)
    if c == 10:
        at=s.index('\\subsection*{Highlight legend}')
        s=s[:at]+'\\clearpage\n\\section{Introduction}\\label{sec:introduction}\n'+s[at:]
        s=s.replace('\\section{Worked Solution Examples}', '\\section{General Worked Problems}')
        # Put solution labels after their own heading, so the target is precise.
        s=re.sub(r'\\phantomsection\s*\\label\{(sol:[^}]+)\}\s*(\\subsubsection\*\{[^}]+\})',
                 lambda m:m[2]+'\\label{'+m[1]+'}',s)
    # Assign explicit criterion indices independently inside each existing block.
    solution_ids={}
    for b in reversed(taskblocks(s)):
        counts=collections.Counter(e['criterion'].split('-')[0] for e in b['entries'])
        seen=collections.Counter()
        body=s[b['start']:b['end']]
        for e in b['entries']:
            base=e['criterion'].split('-')[0]; seen[base]+=1
            new=base+'-'+str(seen[base]) if counts[base]>1 else e['criterion']
            body=body.replace('{'+e['criterion']+'}/{'+e['target']+'}', '{'+new+'}/{'+e['target']+'}',1)
            solution_ids[e['target']]='C'+new
        s=s[:b['start']]+body+s[b['end']:]
    # Keep every existing meaningful solution title; add/change the structural ID.
    for label,cid in solution_ids.items():
        pos=s.index('\\label{'+label+'}')
        heads=list(re.finditer(r'\\subsubsection\*\{([^}]+)\}',s[:pos]))
        h=heads[-1]
        title=h[1]
        if re.match(r'C\d+',title): title=re.sub(r'^C\d+(?:-\d+)?',cid,title)
        else: title=cid+' -- '+title
        s=s[:h.start(1)]+title+s[h.end(1):]
    # Normalize every return within the linked solution's block to original owner.
    # No reasoning is split or duplicated, including multi-part shared arguments.
    heads=list(re.finditer(r'\\(?:section|subsection|subsubsection)\*?\{',s))
    owners=[]
    current_group=None; current_problem=None
    for h in heads:
        title,end=group(s,h.end()-1)
        tail=s[end:end+220]
        labels=re.findall(r'^\s*\\label\{([^}]+)\}',tail)
        cmd=s[h.start():h.end()]
        if cmd.startswith('\\section{'):
            current_group=labels[0] if labels else None
            current_problem=None
        elif cmd.startswith('\\subsection{'):
            if labels: current_problem=labels[0]
        if cmd.startswith('\\subsubsection*{') and labels and labels[0] in solution_ids:
            owners.append((h.start(),labels[0],current_problem,current_group))
    # Each worked solution extends until the next linked solution or next problem/group.
    for start,label,problem,grp in reversed(owners):
        next_task=[m.start() for m in re.finditer(r'\\(?:section|subsection)\{',s[start+1:])]
        end=start+1+min(next_task) if next_task else s.index('\\end{document}',start)
        later=[pos for pos,_,_,_ in owners if start<pos<end]
        if later: end=min(later)
        body=s[start:end]
        assert problem and grp,(p.name,label,problem,grp)
        assert '\\secInicio' in body,(p.name,label)
        body=re.sub(r'\\secInicio(?:\[[^]]*\]){0,2}',lambda m:'\\secInicio['+problem+']['+grp+']',body)
        s=s[:start]+body+s[end:]
    return s

if __name__ == '__main__':
    import sys
    if sys.argv[1]=='inventory':
        inv={p.name:inventory(p,p.read_text(encoding='utf-8')) for p in FILES}
        (WORK/'before-inventory.json').write_text(json.dumps(inv,indent=2),encoding='utf-8')
        # Protect all existing repository files outside target source/PDF pairs.
        targets={p.resolve() for p in FILES}|{p.with_suffix('.pdf').resolve() for p in FILES}
        protected={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                   for base in (ROOT/'book',ROOT/'.agents') for p in base.rglob('*')
                   if p.is_file() and p.resolve() not in targets}
        (WORK/'protected-hashes.json').write_text(json.dumps(protected),encoding='utf-8')
        for p in FILES:
            i=inv[p.name]; print(p.name,len(i['headings']),'headings;',len(i['tasks']),'problems;',sum(len(b['entries']) for b in i['tasks']),'linked tasks;',i['exception'])
    elif sys.argv[1]=='edit':
        for p in FILES:
            s=(WORK/'baseline'/p.name).read_text(encoding='utf-8')
            out=transform(p,s)
            p.write_text(out,encoding='utf-8',newline='\r\n')
            print('Updated',p.name)
