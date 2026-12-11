from read_sources import *
def questions(raw):
    return re.split(r'(?=\\sectionScored\{)',raw)[1:]
def tasks(q):
    return re.split(r'(?=\\Needspace\{8\\baselineskip\}\s*\\subsection\*\{Task)',q)
all_data={}
for v in VERSIONS:
    raw=(DIR/f'G10_T2_L1_C1C2_exam_solution_{v}.tex').read_text(encoding='utf-8')
    qs=[]
    for i,q in enumerate(questions(raw),1):
        title=re.match(r'\\sectionScored\{([^}]+)\}',q)[1]
        parts=re.split(r'\\subsection\*\{Task.*?\}\s*\\label\{sol:q\dt\d\}',q,flags=re.S)
        # The first closing brace belongs to score: match through task label.
        heads=re.findall(r'\\subsection\*\{(Task[^\n]+)\n\\label\{sol:q\dt\d\}',q)
        desc=parts[0].split('\n',1)[1].strip()
        desc=re.sub(r'\\Needspace\{[^}]+\}\s*$','',desc).strip()
        ts=[]
        for t in parts[1:]:
            ins=re.search(r'\\noindent\\textbf\{\\boldmath (.*?)\}\\par\\nopagebreak',t,re.S)
            rubric=re.search(r'\\textbf\{Proposed partial credit\.\}.*?\\begin\{tabular\}.*?\\midrule(.*?)\\midrule\s*\\CreditDescription\{\\textbf\{Total\}\} & \\textbf\{([^}]+)\}',t,re.S)
            ts.append(dict(instruction=ins[1] if ins else '',rubric=plain(rubric[1]) if rubric else '',total=rubric[2] if rubric else '',raw=t))
        qs.append(dict(title=title,description=desc,tasks=ts))
    all_data[v]=qs
(Path(__file__).parent/'inventory.json').write_text(json.dumps(all_data,indent=2),encoding='utf-8')
for v in sys.argv[1:]:
    for i,q in enumerate(all_data[v],1):
        print('\nVERSION',v,'QUESTION',i,q['title'],'\n'+plain(q['description']))
        for j,t in enumerate(q['tasks'],1):
            print('TASK',j,'INSTRUCTION',t['instruction'],'RUBRIC',t['total'],t['rubric'])
            # Read all substantive prose/tables, omitting already-read common
            # layout wrappers and graphs (independently audited from exact data).
            s=plain(t['raw'])
            s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','[GRAPH: exact data audited separately]',s,flags=re.S)
            s=s.split('\\textbf{Proposed partial credit.}')[0]
            s=re.sub(r'\\(?:CreditDescription|GTenHL\w+|HLCumulativeProbability)\{([^{}]*)\}',r'\1',s)
            s=re.sub(r'(?m)^.*(?:Needspace|subsection|label\{|secInicio|end\{minipage|begin\{minipage|noindent\\textbf\{\\boldmath).*\n','',s)
            s=re.sub(r'\\(?:toprule|midrule|bottomrule|par|smallskip|medskip|noindent|centering|displaystyle|boldmath)','',s)
            s=re.sub(r'\\\\(?:\[[^\]]*\])?', '; ',s)
            s=re.sub(r'\n\s*\n','\n',s)
            print(s.strip())
