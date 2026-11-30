from pathlib import Path
import re, json, shutil

root = Path(__file__).resolve().parents[2]
dest = root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex'
original = (Path(__file__).parent/'original.tex').read_text(encoding='utf-8')

def group(s, pos):
    assert s[pos] == '{', (s[pos:pos+50],pos)
    depth=1; end=pos+1
    while depth:
        if s[end]=='{' and s[end-1]!='\\': depth+=1
        if s[end]=='}' and s[end-1]!='\\': depth-=1
        end+=1
    return s[pos+1:end-1],end

def cells(s):
    out={}
    for m in re.finditer(r'\\PPCell',s):
        p=m.end(); args=[]
        for _ in range(3):
            a,p=group(s,p); args.append(a)
        out[(args[0],int(args[1]))]=args[2]
    return out

def visible(s):
    s=re.sub(r'\\(?:HL\w+|textbf|text|mathrm)\{([^{}]*)\}',r'\1',s)
    s=re.sub(r'\\[a-zA-Z]+', 'x',s)
    return len(re.sub(r'[{}$\s]','',s))

def compact(s,limit=43):
    # Preserve every source token; only reflow existing explicit line breaks.
    chunks=s.split(r'\\'); lines=[]; current=''
    for c in chunks:
        if current and (visible(current)+visible(c)>limit or current.startswith(r'\textbf')):
            lines.append(current);current=''
        current = (current+r'\enspace\allowbreak ' if current else '')+c
    if current: lines.append(current)
    result=r'\\'.join(lines)
    # Keep a source mathematical statement together when neighbouring objects
    # wrap. This changes wrapping only; normal 11-point mathematics is retained.
    return re.sub(r'\$([^$]+)\$',lambda m:r'\mbox{$'+m[1]+'$}',result)

def card(stage,node,content,fit=False,limit=43):
    return '\\PPStageCard'+('[width=fit]' if fit else '')+'{'+stage+'}{'+node+'}{'+compact(content,limit)+'}'
def row(*c): return '  \\PPRow{'+ '\n    '.join(c)+'}\n'
def edge(a,b): return '  \\PPConnect{'+a+'}{'+b+'}{}\n'

def plot(lo,hi,center,xmin,xmax,ticks,unit):
    # Axis is a linear response scale; filled endpoint markers denote the CI.
    return r'''\begin{tikzpicture}[x=\linewidth/11.5,y=1mm]
\draw[black!65,->] (0,0)--(10,0);
'''+''.join(r'\draw[black!65] ('+str(9.2*(t-xmin)/(xmax-xmin))+r',1)--++(0,-2) node[below,font=\normalsize] {$'+str(t)+r'$};'+'\n' for t in ticks)+r'\draw[black!75,line width=.65pt] ('+str(9.2*(lo-xmin)/(xmax-xmin))+r',7)--('+str(9.2*(hi-xmin)/(xmax-xmin))+r',7);'+'\n'+''.join(r'\fill[black!75] ('+str(9.2*(v-xmin)/(xmax-xmin))+r',7) circle (1.3pt);'+'\n' for v in (lo,hi))+r'\draw[black!65] ('+str(9.2*(center-xmin)/(xmax-xmin))+r',3)--++(0,8);'+'\n'+r'\node[anchor=north,font=\normalsize] at (4.6,-9) {'+unit+r'};'+'\n'+r'\end{tikzpicture}'

patterns=list(re.finditer(r'\\begin\{PracticeProcedure\}\[([^\]]*)\]\{([^}]+)\}\{(\d+)\}(.*?)\\end\{PracticeProcedure\}',original,re.S))
assert len(patterns)%2==0
inventory=[]
replacements=[]
for ix in range(0,len(patterns),2):
    first,second=patterns[ix:ix+2]
    fam=first[2].removesuffix('-start'); mode='detailed' if 'detailed' in first[1] else ('symbolic' if first.start()<original.index(r'\section{General Worked Problems}') else 'compact')
    n=int(first[3]); c=cells(first[4]); c.update(cells(second[4]))
    start=first.start(); end=second.end()
    # Remove the obsolete panel title and its reserved fixed-height budget.
    prefix=original[:start]
    heads=list(re.finditer(r'\\Needspace\{[^}]+\}\s*\\par\\noindent\\textbf\{',prefix))
    tm=heads[-1]
    title,titleend=group(prefix,tm.end()-1)
    assert titleend==len(prefix.rstrip())
    title=title.split(': panel 1 of 2')[0]
    start=tm.start()
    if mode=='symbolic' and fam!='c4-rounded':
        linked=heads[-2]
        linked_title,linked_end=group(prefix,linked.end()-1)
        assert r'\hyperref' in linked_title and not prefix[linked_end:tm.start()].strip()
        title=linked_title
        start=linked.start()
    elif len(heads)>1:
        linked=heads[-2]
        linked_title,linked_end=group(prefix,linked.end()-1)
        if 'subsequent' in linked_title and not prefix[linked_end:tm.start()].strip():
            title=linked_title
            start=linked.start()
    maptext='\\begin{PracticeMap}[mode='+mode+']{'+fam+'}\n'
    if fam=='c4-forward':
        if n==2:
            known=[c['known',i].split(r'\\') for i in (1,2)]
            assert known[0][:3]==known[1][:3]
            # Mean, population SD and count are genuinely shared; C branches.
            maptext+=row(card('known','known',r'\\'.join(known[0][:3]),True,80))
            for stage in ['cutoff','uncertainty','bounds']:
                maptext+=row(*(card(stage,f'{stage}-{i}',c[stage,i]) for i in (1,2)))
            for i in (1,2):
                # Confidence belongs to each cutoff card, independent of the
                # shared response data. Bring sigma/n into the SE/margin via
                # external corridors, where they join the relevant cutoff.
                side='west' if i==1 else 'east'
                coord='2mm' if i==1 else '\\linewidth-2mm'
                maptext+='  \\PPRoute[ppd/from anchor='+side+',ppd/to anchor='+side+']{known}{uncertainty-'+str(i)+'}{-- ('+coord+',0 |- \\PPNode{known}.'+side+') |-}{}\n'
                maptext+=edge(f'cutoff-{i}',f'uncertainty-{i}')+edge(f'uncertainty-{i}',f'bounds-{i}')
            # One common scale for the two confidence cases and both n budgets.
            unit='thousand COP per courier' if 'couriers' in title or '64' in title or '256' in title else ''
            mean=float(re.search(r'\\HLSampleMean\{([0-9.]+)\}',known[0][0])[1])
            sd=float(re.search(r'\\HLPopulationSD\{([0-9.]+)\}',known[0][1])[1])
            count=int(re.search(r'\\HLObservationCount\{([0-9]+)\}',known[0][2])[1])
            if mean==410: bounds=(380,440,[380,410,440]);unit='thousand COP per courier'
            elif mean==74: bounds=(68,80,[68,74,80]);unit='USD per pallet'
            else: bounds=(113,127,[114,120,126]);unit='USD per shipment'
            graphs=[]
            for i in (1,2):
                z=float(re.findall(r'\\HLCriticalValue\{([0-9.]+)\}',c['cutoff',i])[-1]); e=z*sd/count**.5
                graphs.append(r'\PPGraph{graph-'+str(i)+'}{'+plot(mean-e,mean+e,mean,*bounds,unit)+'}')
            maptext+=row(*graphs)
            for i in (1,2): maptext+=edge(f'bounds-{i}',f'graph-{i}')
            maptext+=row(*(card('decision',f'decision-{i}',c['decision',i]) for i in (1,2)))
            for i in (1,2): maptext+=edge(f'graph-{i}',f'decision-{i}')
        else:
            maptext+=row(card('known','known',c['known',1],True,80))
            # Distinct dependence paths: C selects z*, sigma/n select SE;
            # both results enter the margin calculation.
            unc=c['uncertainty',1].split(r'\\'); se=unc[0]; margin=r'\\'.join(unc[1:])
            maptext+=row(card('cutoff','cutoff',c['cutoff',1]),r'\PPCard{se}{\textbf{Standard error}\par '+se+'}')
            maptext+=row(card('uncertainty','margin',margin,True,80))
            maptext+=row(card('bounds','bounds',c['bounds',1],True,80))
            if ix==0:
                maptext+=row(r'\PPGraph{interval}{'+plot(410.2,429.8,420,405,435,[410,420,430],'thousand COP per courier')+'}')
                maptext+=edge('bounds','interval')
            maptext+=row(card('decision','decision',c['decision',1],False,90))
            maptext+=edge('known','cutoff')+edge('known','se')+edge('cutoff','margin')+edge('se','margin')+edge('margin','bounds')+edge('interval' if ix==0 else 'bounds','decision')
    elif fam in ('c4-recover-n','c4-recover-sd'):
        # Independent reports stay in separate columns until a comparison.
        for stage in ['known','center','recover','rebuild','decision']:
            maptext+=row(*(card(stage,f'{stage}-{i}',c[stage,i],n==1,80 if n==1 else 43) for i in range(1,n+1)))
        for i in range(1,n+1):
            for a,b in zip(['known','center','recover','rebuild'],['center','recover','rebuild','decision']): maptext+=edge(f'{a}-{i}',f'{b}-{i}')
    elif fam=='c4-rounded':
        maptext+=row(card('known','known',c['known',1],True,90))
        maptext+=row(card('center','provisional',c['center',1]),card('test','test',c['test',1]))
        maptext+=edge('known','provisional')+edge('known','test')
        if int(second[3])==3:
            maptext+=row(*(card('rounded',f'rounded-{i}',c['rounded',i]) for i in (1,2)))
            for i in (1,2): maptext+=edge('test',f'rounded-{i}')
            maptext+=row(*(card('decision',f'decision-{i}',c['decision',i]) for i in (1,2)))
            for i in (1,2): maptext+=edge(f'rounded-{i}',f'decision-{i}')
            maptext+=row(card('rounded','rounded-3',c['rounded',3],True,80))
            maptext+=row(card('decision','decision-3',c['decision',3],False,90))
            # Third candidate has its own center, so it is not derived from
            # either of the first two records. Route from the shared inputs.
            maptext+='  \\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{known}{rounded-3}{-- (2mm,0 |- \\PPNode{known}.west) |-}{}\n'
            maptext+=edge('rounded-3','decision-3')
        else:
            maptext+=row(card('rounded','rounded',c['rounded',1],False,90))
            maptext+=row(card('decision','decision',c['decision',1],False,90))
            maptext+=edge('test','rounded')+edge('rounded','decision')
    else: raise ValueError(fam)
    maptext+='\\end{PracticeMap}'
    replacement='\\par\\noindent\\begin{minipage}{\\linewidth}\n\\phantomsection\\label{diag:c4-map-'+str(ix//2+1).zfill(2)+'}\n\\textbf{'+title+'}\n'+maptext+'\n\\end{minipage}\\par\n'
    replacements.append((start,end,replacement))
    inventory.append(dict(number=ix//2+1,family=fam,mode=mode,cases=n,title=title,original_cells=len(c)))

s=original
for a,b,r in reversed(replacements): s=s[:a]+r+s[b:]
s=s.replace(r'\input{practice_procedure_diagrams.tex}',r'\input{G11_T2_L1_C4_procedure_diagrams.tex}')
# Old keep-together containers started inside a now unified map; remove only
# those diagram/navigation wrappers, without changing any mathematical text.
# Original opening wrappers were between the old panels and are now gone;
# their closing wrappers follow return navigation, unlike the new wrappers.
s=re.sub(r'(\\secInicio[^\n]*\n)\\end\{minipage\}\\par',r'\1',s)
s=re.sub(r'\\Needspace\{\d+mm\}\s*', '',s)
s=re.sub(r'(% BEGIN procedure summary [^\n]*\n)',r'\1\\clearpage\n',s)
def method_link(match):
    anchor=match[1]
    if anchor.endswith('-b'): intro,symbolic='diag:intro-n','diag:c4-map-06'
    elif anchor.endswith('-c'): intro,symbolic='diag:intro-sd','diag:c4-map-07'
    elif anchor.endswith('advanced-2'): intro,symbolic='diag:intro-rounded','diag:symbolic-rounded'
    elif anchor.endswith('advanced-1'): intro,symbolic='diag:intro-sd','diag:symbolic-families'
    else: intro,symbolic='diag:intro-forward','diag:c4-map-05'
    return match[0]+'\\hyperref['+intro+']{Detailed method} / \\hyperref['+symbolic+']{symbolic procedure}.\\par\n'
s=re.sub(r'% BEGIN procedure summary (sol:[^\n]+)\n\\clearpage\n',method_link,s)
s=s.replace('Each rectangle names a stage. Read its single lane from left to right:\narrows carry the preceding results into the next calculation or check.\nThe two panels are one procedure: carry $\\bar x=420$ and $E=9.8$ into\nthe second panel, with the same units.', 'Each white card holds a mathematical object or calculation. Read mainly\ndownward: the confidence level selects the cutoff, while $\\sigma,n$ determine\nSE. These branches join to calculate $E$, then the endpoints and width.\nThe interval plot uses the same response units; its central tick marks $\\bar x$.')
s=s.replace('The recovered record passes between panels; it is not a second report.', 'The recovered record feeds the forward check; it is the same report.')
s=s.replace('Each lane is one independent report, with its own knowns and unknowns.', 'Each column is one independent report, with its own knowns and unknowns.')
s=s.replace('in order; each arrow transfers results used by the next stage. Linked\npanels retain the same lane and carry the explicitly named quantities,\nin the response units. A $2\\times2$ forward grid uses four aligned lanes;\neach inverse lane remains a separate report.', 'in dependency order; arrows transfer the quantities used by the next\ncalculation. Shared inputs branch into aligned confidence cases; their\ninterval plots use common response scales across both sample-size budgets.\nEach inverse column remains a separate report.')
# No need for unused split-family declarations after whole-map migration.
s=re.sub(r'^\\PPDeclareFamily\{c4-(?:forward-start|forward-end|recover-n-start|recover-sd-start|inverse-end|rounded-start|rounded-end)\}[^\n]*\n','',s,flags=re.M)
s=s.replace(r'\secInicio[][sec:notation-and-procedure]',r'\par\addvspace{5mm}% Keep the upward-offset navigation clear of the final card.'+'\n'+r'\secInicio[][sec:notation-and-procedure]')
dest.write_text(s,encoding='utf-8',newline='\n')
(Path(__file__).parent/'inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
print(f'Migrated {len(inventory)} complete maps from {len(patterns)} panels.')
