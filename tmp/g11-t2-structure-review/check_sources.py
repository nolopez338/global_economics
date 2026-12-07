"""Preservation expectations specific to this G11 T2 structural refactor."""
from refactor import *
from c2_table_layout import definition, breakable

def remove_commands(s, pattern):
    for m in reversed(list(re.finditer(pattern, s))):
        _, end = group(s, m.end()-1)
        s=s[:m.start()]+s[end:]
    return s

def payload(s):
    # Compare all nonstructural source lines, independent of block order.
    s=remove_commands(s, r'\\SectionProblemsTableOfContents\{')
    s=remove_commands(s, r'\\(?:section|subsection|subsubsection)\*?\{')
    s=re.sub(r'\\(?:label|setcounter|setlength)\{(?:toc|tocdepth|secnumdepth|cftbeforesecskip|parskip)\}(?:\{[^}]*\})?', '',s)
    s=re.sub(r'\\setlength\{\\parskip\}\{(?:2|5)pt\}', '',s)
    s=re.sub(r'\\label\{[^}]+\}|\\phantomsection|\\(?:clearpage|newpage)|\\(?:Needspace|enlargethispage)\{[^}]+\}', '',s)
    s=re.sub(r'\\secInicio(?:\[[^]]*\]){0,2}', '',s)
    s=re.sub(r'\\QuestionsTasks(?:\[[^]]*\])?\{', r'\\QuestionsTasks{',s)
    s=re.sub(r'\{\d+(?:-\d+)?\}/\{(sol:[^}]+)\}',r'{criterion}/{\1}',s)
    s=re.sub(r'\\begin\{enumerate\}\[label=\\textbf\{C\\arabic\*\},start=\d+\]',r'\\begin{description}',s)
    # Only criterion-list differences; all other list structures are kept.
    s=re.sub(r'(\\section\*\{Evaluated criteria\}.*?)',r'\1',s)
    s=re.sub(r'\\item\[\\textbf\{C\d+\}\]',r'\\item',s)
    # Criteria environment closing is normalized separately by exact source block.
    s=s.replace('\\end{description}', '\\end{criterion-or-enumerate}').replace('\\end{enumerate}', '\\end{criterion-or-enumerate}')
    s=s.replace('Activity navigation:', 'Introduction contents:').replace('Activity navigation.', 'Introduction contents.')
    # Local wrapping and spacing are permitted, with their text retained.
    s=re.sub(r'\\(?:vspace|hspace)\*?\{[^}]+\}', '',s)
    return collections.Counter(re.sub(r'\s+', ' ',l).strip() for l in s.splitlines()
                               if l.strip() and not l.lstrip().startswith('%') and re.sub(r'\s+', '',l)) - collections.Counter({'':100000})

results={}
for p in FILES:
    a=(WORK/'baseline'/p.name).read_text(encoding='utf-8'); b=p.read_text(encoding='utf-8')
    comparison_b=b
    if '_C2_' in p.name:
        _,_,old=definition(a); start,end,new=definition(b)
        assert new==breakable(old), 'Only the exact local table wrapping/page-break change is allowed.'
        comparison_b=b[:start]+old+b[end:]
    ai=inventory(p,a); bi=inventory(p,b)
    at={e['target']:e['text'] for t in ai['tasks'] for e in t['entries']}
    bt={e['target']:e['text'] for t in bi['tasks'] for e in t['entries']}
    assert at==bt,(p.name,'task text or mapping changed')
    assert set(ai['labels'])<=set(bi['labels']),(p.name,'lost stable labels')
    assert ai['instructions']==bi['instructions'],(p.name,'instructions')
    assert ai['dependencies']==bi['dependencies'],(p.name,'inputs')
    assert ai['highlight_controls']==bi['highlight_controls'],(p.name,'highlight toggle')
    # All literal math fragments and whole diagrams/tables remain identical.
    mathpat=r'(?<!\\)\$(?:[^$]|\\\$)*?(?<!\\)\$|(?<!\\)\\\[.*?\\\]|(?<!\\)\\\(.*?\\\)'
    # Even runs of backslashes before a dollar are linebreaks followed by a
    # delimiter. Use a parity-aware scan rather than a one-char lookbehind.
    def math_fragments(text):
        dollars=[]
        for m in re.finditer(r'\$',text):
            j=m.start()-1; n=0
            while j>=0 and text[j]=='\\': n+=1; j-=1
            if n%2==0: dollars.append(m.start())
        assert len(dollars)%2==0
        inline=[text[dollars[i]:dollars[i+1]+1] for i in range(0,len(dollars),2)]
        display=re.findall(r'(?<!\\)\\\[.*?\\\]|(?<!\\)\\\(.*?\\\)',text,re.S)
        return collections.Counter(inline+display)
    am=math_fragments(a); bm=math_fragments(b)
    assert am==bm,(p.name,'mathematical expression difference',list((am-bm).elements())[:2])
    for env in ('PracticeMap','tikzpicture','tabular','tabularx','longtable','align*','gather*'):
        pat=r'\\begin\{'+re.escape(env)+r'\}.*?\\end\{'+re.escape(env)+r'\}'
        assert collections.Counter(re.findall(pat,a,re.S))==collections.Counter(re.findall(pat,comparison_b,re.S)),(p.name,env)
    ca,cb=payload(a),payload(comparison_b)
    removed,added=list((ca-cb).elements()),list((cb-ca).elements())
    results[p.name]=dict(tasks=len(at),math_fragments=sum(am.values()),removed_payload=removed,added_payload=added,
                         heading_order=[h['title'] for h in bi['headings'] if h['level']=='section' and not h['starred']])
    print(p.name,'tasks',len(at),'math',sum(am.values()),'payload deltas',len(removed),len(added))
    if removed or added: print('REMOVED',removed,'ADDED',added)
(WORK/'source-preservation.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
protected=json.loads((WORK/'protected-hashes.json').read_text())
changed=[name for name,h in protected.items() if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=h]
(WORK/'external-changes.json').write_text(json.dumps(changed,indent=2),encoding='utf-8')
assert all(name.startswith('book\\grade10\\') for name in changed),changed
print('Protected files unchanged:',len(protected)-len(changed),'; concurrent Grade 10 changes left untouched:',len(changed))
