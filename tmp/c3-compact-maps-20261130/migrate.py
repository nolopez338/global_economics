"""Task-specific C3 content-preserving migration; not a reusable validator."""
from pathlib import Path
import re, shutil

root = Path(__file__).resolve().parents[2]
work = Path(__file__).resolve().parent
dest = root/'book/grade11/term_2/1-practice_activities'
source = dest/'G11_T2_L1_C3_practice.tex'
s = (work/'original.tex').read_text(encoding='utf-8')
shutil.copyfile(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex', dest/'G11_T2_L1_C3_practice_maps.tex')
s = s.replace(r'\input{practice_procedure_diagrams.tex}', r'\input{G11_T2_L1_C3_practice_maps.tex}')
s = s.replace('% Stage identities are independent of example values; panels reuse fragments.', '% Stage identities are independent of example values; maps follow dependencies.')
s = s.replace('% Graph construction: four stages, in two explicitly connected reading rows.', '% Graph construction: shared controls, equation, then coordinates and plot.')
anchor = r'\PPDeclareFamily{c3-construct-output}'
pos = s.index(anchor)
end = s.index('\n\n',pos)
s = s[:end] + '\n' + r'''\PPDeclareFamily{c3-construct}{%
  \PPStage{fixed}{1. What stays fixed}%
  \PPStage{equation}{2. What varies and the equation}%
  \PPStage{table}{3. Coordinate table: horizontal, vertical}%
  \PPStage{graph}{4. Resulting graph}}''' + s[end:]

def arg(text, at):
    assert text[at]=='{', (at,text[at:at+50])
    start=at+1; depth=1; at+=1
    while depth:
        if text[at]=='{' and text[at-1]!='\\': depth+=1
        if text[at]=='}' and text[at-1]!='\\': depth-=1
        at+=1
    return text[start:at-1],at

def cells(body):
    out=[]
    for m in re.finditer(r'\\PP(Cell|Shared|Panel)\{',body):
        stage,p=arg(body,m.end()-1)
        if m[1]=='Shared': case='shared'
        else: case,p=arg(body,p)
        content,p=arg(body,p)
        out.append((stage,case,content))
    return out

def compact(content,wide=False):
    if r'\begin{tabular}' in content: return content
    # Join equality/product fragments without changing the mathematical tokens.
    content=re.sub(r'\$\\\\\$(?==|\\times|\\Longleftrightarrow)', '', content)
    if wide: return content.replace(r'\\', r'\enspace ')
    parts=content.split(r'\\')
    # Keep the case identity as a separate first line; let explanatory prose wrap.
    if parts and not parts[0].startswith('$'):
        parts[0]=r'\textbf{'+parts[0]+'}'
    return r'\\'.join(parts)

def stagecard(stage,case,content,wide=False):
    return r'\PPStageCard'+('[width=fit]' if wide else '')+'{'+stage+'}{'+stage+'-'+case+'}{'+compact(content,wide)+'}'

def edge(a,b,opts=''):
    return r'\PPConnect'+('['+opts+']' if opts else '')+'{'+a+'}{'+b+'}{}'

env=re.compile(r'\\begin\{PracticeProcedure\}\[([^\]]*)\]\{([^}]+)\}\{(\d+)\}(.*?)\\end\{PracticeProcedure\}',re.S)
matches=list(env.finditer(s)); replacements=[]; count=0
for i,m in enumerate(matches):
    if i and matches[i-1][2] in ('c3-calculation','c3-graph-start','c3-budget-start','c3-construct-input'): continue
    fam=m[2]; cs=cells(m[4]); start=m.start(); finish=m.end()
    pair=fam in ('c3-calculation','c3-graph-start','c3-budget-start','c3-construct-input')
    if pair:
        nxt=matches[i+1]; cs+=cells(nxt[4]); finish=nxt.end()
    mode='detailed' if 'mode=detailed' in m[1] else ('symbolic' if s.rfind('% BEGIN C3 DIAGRAMS: symbolic-procedures',0,start)>s.rfind('% END C3 DIAGRAMS: symbolic-procedures',0,start) else 'compact')
    if fam=='c3-calculation': family='c3-competing' if any(x[0]=='compare' for x in cs) else 'c3-interval'
    elif fam=='c3-budget-start': family='c3-budget'
    elif fam=='c3-graph-start': family='c3-graph'
    elif fam=='c3-construct-input': family='c3-construct'
    else: family=fam
    rows=[]; edges=[]
    if family=='c3-construct':
        d={a:c for a,b,c in cs}
        rows += [r'\PPRow{'+stagecard('fixed','1',d['fixed'],True)+'}',r'\PPRow{'+stagecard('equation','1',d['equation'],True)+'}']
        rows += [r'\PPRow{'+stagecard('table','1',d['table'])+'\n'+r'\PPGraph{graph-1}{\textbf{4. Resulting graph}\par '+d['graph']+'}}']
        edges=[edge('fixed-1','equation-1'),edge('equation-1','table-1'),edge('table-1','graph-1','ppd/from anchor=east,ppd/to anchor=west'),edge('equation-1','graph-1')]
        # The formula feeds the smooth curve; the table feeds the discrete markers.
    else:
        stages=list(dict.fromkeys(x[0] for x in cs)); prev=[]
        for stage in stages:
            entries=[x for x in cs if x[0]==stage]
            rows.append(r'\PPRow{'+('\n'.join(stagecard(*x,wide=len(entries)==1) for x in entries))+'}')
            ids=[a+'-'+b for a,b,c in entries]
            if len(prev)==len(ids): edges += [edge(a,b) for a,b in zip(prev,ids)]
            elif len(prev)==1: edges += [edge(prev[0],b) for b in ids]
            elif len(ids)==1: edges += [edge(a,ids[0]) for a in prev]
            prev=ids
    # Remove old wrapper/title and inter-panel prose; retain the surrounding explanation.
    wrapper=r'\par\noindent\begin{minipage}{\linewidth}'
    wp=s.rfind(wrapper,0,start)
    if wp>=0 and '\\end{minipage}' not in s[wp:start]:
        start=wp
        tail=r'\end{minipage}\par'
        assert s[finish:].lstrip().startswith(tail)
        finish=s.index(tail,finish)+len(tail)
    out='\\begin{PracticeMap}[mode='+mode+(',row gap=4mm' if family=='c3-construct' else '')+']{'+family+'}\n'+'\n'.join(rows+edges)+'\n\\end{PracticeMap}'
    replacements.append((start,finish,out)); count+=1
for a,b,out in reversed(replacements): s=s[:a]+out+s[b:]
# Explanations refer to compact maps and aligned case columns, not removed panels.
s=s.replace('Rectangles group reasoning stages; each horizontal lane follows one sample size. A shared input box feeds both lanes.', 'Compact cards identify reasoning stages; aligned columns follow the two sample sizes. A shared input card feeds both cases.')
s=s.replace("The linked second panel carries exactly the first panel's margins, in the same vertical order. Its arrows join the two interval results into a controlled comparison.", 'Each margin feeds its own endpoints and width directly below; the final arrows join the interval results into a controlled comparison. All monetary quantities in this map use thousand COP.')
s=s.replace('both lanes use', 'both case columns use').replace('In the second panel the upper endpoint', 'In each result card the upper endpoint')
s=s.replace('common inputs feed aligned A and B lanes', 'common inputs feed aligned A and B columns')
s=s.replace('The second panel continues from that bound to the chosen interval and the next-level failure check.', 'The bound feeds the chosen interval and the next-level failure check in the same map.')
s=s.replace('{confidence} lanes.', '{confidence} case columns.')
# Units formerly supplied by inter-panel continuation remain local to each interval map.
s=s.replace('\\begin{PracticeMap}[mode=compact]{c3-interval}', '\\noindent All monetary quantities in this map use '+('thousand COP')+'.\n\\begin{PracticeMap}[mode=compact]{c3-interval}', 1)
# Freight summaries have USD units; insert by their anchors, without touching formulas.
for ident,unit in [('diag:c3-1-b','thousand COP'),('diag:c3-2-a','USD'),('diag:c3-2-b','USD'),('diag:c3-3','thousand COP')]:
    p=s.index('\\label{'+ident+'}')
    q=s.index('\\begin{PracticeMap}',p)
    s=s[:q]+'\\noindent All monetary quantities in this map use '+unit+'.\n'+s[q:]
# Give the full comparison map space; symbolic budget is a separate complete procedure.
s=s.replace('For the \\hyperref[diag:c3-budget-detail]{distinct budget family}', '\\clearpage\nFor the \\hyperref[diag:c3-budget-detail]{distinct budget family}')
# Remove redundant repeated page breaks left by earlier graph pagination.
s=re.sub(r'\\clearpage\s*\\clearpage',r'\\clearpage',s)
source.write_text(s,encoding='utf-8')
print('Migrated maps:',count,'; old panels:',len(matches))
