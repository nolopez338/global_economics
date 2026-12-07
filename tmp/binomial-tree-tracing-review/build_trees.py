from pathlib import Path
import itertools as it
import math, json, re

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
TARGET=ROOT/'book/fundamentals/binomial_combinations.tex'
s=(WORK/'before.tex').read_text(encoding='utf-8')
coverage=[]

def record(key,kind,total,detail):
    coverage.append(dict(case=key,tree=kind,total=total,detail=detail,
                         summary='Existing actual-value map retained after reasoning and before return links',
                         tracing='Local letter/decision badges match branches, continuation counts and contribution equation'))

def block(title,body,note):
    return '\n\\par\\begin{minipage}{\\linewidth}\n\\textbf{Counting tree: '+title+'}\\par\n'+body+'\n'+note+'\n\\end{minipage}\\par\n'

def complete(key,paths,title='',outcome='ordered record',group=None,canonical=False):
    # Full prefix trie: every supplied path and every edge is actually drawn.
    paths=[tuple(map(str,p)) for p in paths]
    prefixes={p[:d] for p in paths for d in range(len(p)+1)}
    levels=max(map(len,paths)); n=len(paths)
    first=list(dict.fromkeys(p[0] for p in paths))
    colors={x:'ABCDEQ'[i%6] for i,x in enumerate(first)}
    group_colors={g:'ABCDEQ'[i%6] for i,g in enumerate(dict.fromkeys(group(p) for p in paths))} if group else {}
    ypos={p:-(i*.48) for i,p in enumerate(paths)}
    for d in range(levels-1,-1,-1):
        for p in [v for v in prefixes if len(v)==d]:
            ypos[p]=sum(ypos[q] for q in paths if q[:d]==p)/sum(q[:d]==p for q in paths)
    ordered=sorted(prefixes,key=lambda p:(len(p),ypos[p]),reverse=False)
    names={p:f'n{i}' for i,p in enumerate(ordered)}
    xstep=min(2.0,8.0/max(1,levels))
    out=['\\begin{center}\\begin{tikzpicture}[x=1cm,y=1cm]']
    for p in ordered:
        co=colors[p[0]] if p else 'Q'
        if group and p:
            descendants={group(q) for q in paths if q[:len(p)]==p}
            co=group_colors[next(iter(descendants))] if len(descendants)==1 else 'Q'
        label='Start' if not p else p[-1]
        out.append(r'\node[bcn] ('+names[p]+f') at ({len(p)*xstep:.2f},{ypos[p]:.2f}) '+r'{\BCSet{'+co+'}{'+label+'}};')
        if p:
            out.append(r'\draw[bctree,bc-'+co+'] ('+names[p[:-1]]+')--('+names[p]+');')
        if p in paths:
            label=''.join(p)
            if group and not canonical: label+=r' $\mapsto$ '+group(p)
            out.append(r'\node[bcleaf] at ('+f'{levels*xstep+.25:.2f},{ypos[p]:.2f}'+r') {\BCSet{'+co+'}{'+label+'}};')
    for d in range(1,levels+1):
        out.append(r'\node[font=\small] at ('+f'{d*xstep:.2f},.65'+r') {Decision '+str(d)+'};')
    out.append(r'\end{tikzpicture}\end{center}')
    terms=[]
    for x in first:
        count=sum(p[0]==x for p in paths)
        terms.append(r'\BCSet{'+colors[x]+'}{'+str(count)+'}')
    note=('Complete tree: each path records one '+outcome+'. At each level the shown choices exhaust the allowed next entries; '
          'different edges choose different entries. Terminal labels are complete outcomes'+(' with their unordered group indicated' if group else '')+'. '
          'First-entry sets '+', '.join(r'\BCSet{'+colors[x]+'}{'+x+'}' for x in first)+' are disjoint. Their contributions give $'+'+'.join(terms)+r'=\BCComb{'+str(n)+'}$.')
    if group:
        parts=[r'\BCSet{'+c+'}{'+str(sum(group(p)==g for p in paths))+'}' for g,c in group_colors.items()]
        note=('Complete ordered tree: one path is one '+outcome+'. Every available next label is shown, so paths exhaust all sequences without overlap. '
              'Matching group labels at the leaves identify the same unordered outcome; only edges belonging wholly to one group share its treatment. '
              'Terminals are complete ordered outcomes, not subsets or multisets. Their group sizes give $'+'+'.join(parts)+r'=\BCComb{'+str(n)+'}$ ordered paths. Count the distinct group labels to count unordered outcomes.')
        if canonical:
            note=('Complete canonical tree: a path is one multiset, written in nondecreasing order R, G, B. At each level every label at least as large as the previous one is shown. '
                  'Sorting produces exactly one path for each multiset. Terminals are complete unordered outcomes; matching multiset names retain the ordered-group and encoding-table identities. '
                  'The disjoint leaf contributions give $'+'+'.join(parts)+r'=\BCComb{'+str(n)+'}$ multisets. These are six canonical paths, not the nine ordered drawing paths.')
    record(key,'complete',n,outcome)
    return block(title or key,'\n'.join(out),note)

def comb(key,n,k,replace=True,title='',labels=None):
    # A complete main path; every alternative is an explicit entrance to omitted subtrees.
    labs=labels or list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')[:n]
    main=[labs[0]]*k if replace else labs[:k]
    total=n**k if replace else math.perm(n,k)
    out=[r'\begin{center}\begin{tikzpicture}[x=1cm,y=1cm]',r'\node[bcn] (p0) at (0,0) {Start};']
    step=min(2.15,13.8/max(1,k)); terms=[]
    for d in range(1,k+1):
        co='ABCDEQ'[(d-1)%6]; alts=n-1 if replace else n-d
        per=n**(k-d) if replace else math.perm(n-d,k-d)
        out.append(r'\node[bcn] (p'+str(d)+f') at ({d*step:.2f},0) '+r'{'+main[d-1]+'};')
        out.append(r'\draw[bctree] (p'+str(d-1)+')--(p'+str(d)+');')
        out.append(r'\node[font=\small,align=center] at ('+f'{d*step:.2f},.8'+') {Position '+str(d)+r'\\'+str(n if replace else n-d+1)+' choices};')
        if alts:
            count=alts*per; terms.append((co,count))
            out.append(r'\node[bcn,align=center,text width='+f'{step-.12:.2f}cm'+'] (e'+str(d)+f') at ({d*step:.2f},-2.05) '+r'{\BCSet{'+co+'}{D'+str(d)+r'}\\'+str(alts)+r' choices\\'+str(k-d)+r' levels\\'+r'$'+str(per)+r'$ each\\'+r'\BCSet{'+co+'}{$'+str(count)+r'$}'+(r'\\paths' if k>=7 else ' paths')+'};')
            out.append(r'\draw[bctree,bc-'+co+',dashed] (p'+str(d-1)+')--(e'+str(d)+');')
    out.append(r'\end{tikzpicture}\end{center}')
    equation='+'.join(r'\BCSet{'+c+'}{'+str(v)+'}' for c,v in terms)+r'+1=\BCComb{'+str(total)+'}'
    note=('One complete path is '+''.join(main)+', an ordered '+('sequence' if replace else 'list of distinct entries')+'. '+
          ('Replacement restores all '+str(n)+' choices after each entry. ' if replace else 'Used labels are unavailable, so the displayed choice totals decrease. ')+
          'D$d$ contains paths whose first departure from the displayed path occurs at position $d$. '
          'Its dashed edge groups every other available choice, not one choice. The node is an entrance to omitted subtrees: '
          'the remaining decision levels and continuations per choice are stated. These sets and the one displayed path exhaust the tree without overlap. '
          'The total, including all omitted branches, is $'+equation+'$.')
    record(key,'abbreviated; complete sample path',total,f'n={n}, k={k}, replacement={replace}; first-departure partition')
    return block(title or key,'\n'.join(out),note)

def subset(key,n,k,title='',labels=None):
    labs=labels or [str(i) for i in range(1,n+1)]
    paths=list(it.combinations(labs,k))
    if len(paths)<=12 and k<=4:
        result=complete(key,paths,title or key,'increasing-label selection')
        return result.replace('Complete tree:','Use the fixed label order '+r'$'+'<'.join(labs)+r'$. Only increasing paths are allowed: sorting any subset produces exactly one such path. Complete tree:')
    return canonical_comb(key,n,k,False,title or key,labs)

def canonical_comb(key,n,k,repeat,title,labels=None):
    labs=labels or [str(i) for i in range(1,n+1)]
    total=math.comb(n+k-1,k) if repeat else math.comb(n,k)
    main=[labs[0]]*k if repeat else labs[:k]
    out=[r'\begin{center}\begin{tikzpicture}[x=1cm,y=1cm]',r'\node[bcn] (p0) at (0,0) {Start};']
    terms=[]; step=min(2.1,13.4/max(1,k))
    for d in range(1,k+1):
        co='ABCDEQ'[(d-1)%6]
        # Along the least-label path, count first departures without assuming equal subtree sizes.
        states=math.comb(n+k-d,k-d+1) if repeat else math.comb(n-d+1,k-d+1)
        maincount=math.comb(n+k-d-1,k-d) if repeat else math.comb(n-d,k-d)
        others=states-maincount
        countchoices=n-1 if repeat else n-k
        ranges=(labs[1]+'--'+labs[-1]) if repeat else (labs[d]+'--'+labs[n-k+d-1] if countchoices else 'none')
        out.append(r'\node[bcn] (p'+str(d)+f') at ({d*step:.2f},0) '+'{'+main[d-1]+'};')
        out.append(r'\draw[bctree] (p'+str(d-1)+')--(p'+str(d)+');')
        out.append(r'\node[font=\small] at ('+f'{d*step:.2f},.65'+') {Entry '+str(d)+'};')
        if others:
            terms.append((co,others))
            out.append(r'\node[bcn,align=center,text width='+f'{step-.12:.2f}cm'+'] (e'+str(d)+f') at ({d*step:.2f},-1.9) '+r'{\BCSet{'+co+'}{D'+str(d)+r'}\\'+str(countchoices)+r' choices\\'+ranges+r'\\'+str(k-d)+r' levels\\'+r'\BCSet{'+co+'}{$'+str(others)+r'$} paths};')
            out.append(r'\draw[bctree,bc-'+co+',dashed] (p'+str(d-1)+')--(e'+str(d)+');')
    out.append(r'\end{tikzpicture}\end{center}')
    eq='+'.join(r'\BCSet{'+c+'}{'+str(v)+'}' for c,v in terms)+r'+1=\BCComb{'+str(total)+'}'
    order='nondecreasing' if repeat else 'strictly increasing'
    note=('Use label order '+r'$'+'<'.join(labs)+r'$. A complete '+order+' path names one '+('multiset' if repeat else 'subset')+'. '
          'Sorting gives this path uniquely, so no division of these leaves is needed. The solid path '+','.join(main)+' is complete. '
          'D$d$ groups every allowed larger entry at the first departure position $d$ and all its valid continuations; '
          'dashed terminals are grouped entrances, not individual outcomes. Remaining entries must stay '+order+'. '
          'The '+str(countchoices)+' larger-entry choices at each displayed split can have different continuation counts; the label gives their combined count. '
          'Every other path has a unique first departure, so these groups are exhaustive and disjoint. Including omitted branches: $'+eq+'$.')
    record(key,'abbreviated canonical tree',total,order+' paths; first-departure partition')
    return block(title,'\n'.join(out),note)

def counts(key,n,k,title='',shift=None):
    # Category-count branching: complete for 2 categories, grouped later categories otherwise.
    total=math.comb(k+n-1,n-1)
    branches=[]
    var='y' if shift else 'x'
    for j in range(k+1):
        c=math.comb(k-j+n-2,n-2) if n>1 else 1
        co='ABCDEQ'[j%6]
        label=r'$x_1='+str(j)+'$'
        if shift: label=shift(j)
        desc=('$'+var+r'_2='+str(k-j)+'$; complete outcome' if n==2 else '$'+var+r'_2=0,\ldots,'+str(k-j)+r'$; remaining counts sum to '+str(k-j)+'; '+str(n-1)+' levels')
        branches.append((co,label,desc,c,False))
    note=('A complete path fixes the category counts in order, not the order of drawing. '
          'The last count is forced by the total. Each nonnegative count list has exactly one path. '
          'The first-count cases shown are exhaustive and do not overlap. '+
          ('Every endpoint is one complete count list. ' if n==2 else 'Each endpoint is a grouped entrance to all remaining count decisions, not a single outcome. Zero counts are allowed. ')+
          'For example the '+('complete path $(0,'+str(k)+')$' if n==2 else 'path $'+var+r'_1=0\to '+var+r'_2=0\to\cdots\to '+var+'_{'+str(n)+'}='+str(k)+'$')+
          ' is valid. The continuation counts add; they need not be equal. '+
          'Encoding each list by its '+str(k)+' stars and '+str(n-1)+' bars, then counting stars between bars, is reversible.')
    result=cases(key,title or key,branches,note,total,record_kind='complete count-choice tree' if n==2 else 'category-count tree; later subtrees grouped')
    if n>2:
        sample=[r'\begin{center}\begin{tikzpicture}[x=1cm,y=1cm]']
        sample.append(r'\node[bcn] (s0) at (0,0) {Start};')
        for d in range(1,n+1):
            sample.append(r'\node[bcn] (s'+str(d)+') at ('+str(d*2.1)+',0) {$'+var+'_'+str(d)+'='+str(k if d==n else 0)+'$};')
            sample.append(r'\draw[bctree,bc-A] (s'+str(d-1)+')--(s'+str(d)+');')
        sample.append(r'\end{tikzpicture}\end{center}')
        extra='\n'.join(sample)+'\nThis complete sample path expands the $'+var+'_1=0$ entrance above; the last count is forced. It is included in that group, not an extra outcome.\n'
        result=result.replace(r'\end{minipage}',extra+r'\end{minipage}')
    return result

def cases(key,title,branches,note,total=None,record_kind='case tree; explicitly grouped continuations'):
    out=[r'\begin{center}\begin{tikzpicture}[x=1cm,y=1cm]',r'\node[bcn] (root) at (0,0) {Start};']
    step=1.15
    for i,(co,label,desc,c,forbidden) in enumerate(branches):
        y=(len(branches)-1)*step/2-i*step
        out.append(r'\node[bcn,align=center,text width=3.1cm] (c'+str(i)+f') at (3.0,{y:.2f}) '+r'{\BCSet{'+co+'}{'+label+'}};')
        out.append(r'\node[bcleaf,draw=gray!55,rounded corners=2pt,align=left,text width=8.7cm] (l'+str(i)+f') at (5.2,{y:.2f}) '+'{'+(r'$\times$ forbidden: ' if forbidden else '')+desc+r'; \BCSet{'+co+'}{$'+str(c)+'$}'+r'};')
        out.append(r'\draw[bctree,bc-'+co+(',dashed' if forbidden else '')+'] (root)--(c'+str(i)+')--(l'+str(i)+');')
    out.append(r'\end{tikzpicture}\end{center}')
    if total is not None:
        note+=' The represented total is $'+'+'.join(r'\BCSet{'+co+'}{'+str(c)+'}' for co,_,_,c,f in branches if not f)+r'=\BCComb{'+str(total)+'}$. '
    record(key,record_kind,total,title)
    coverage[-1]['branches']=[dict(identity=co,label=label,construction=desc,count=c,forbidden=f) for co,label,desc,c,f in branches]
    return block(title,'\n'.join(out),note)

def add_before(anchor,new):
    global s
    assert anchor in s,anchor
    s=s.replace(anchor,new+'\n'+anchor,1)

# Neutral definitions come first: mathematical construction precedes palette design.
neutral=r'''
% Local possibility identities. Palette is applied only after the tree audit.
\newcommand{\BCSet}[2]{#2}
\tikzset{bc-A/.style={},bc-B/.style={},bc-C/.style={},bc-D/.style={},bc-E/.style={},bc-Q/.style={}}
'''
s=s.replace(r'\begin{document}',neutral+'\n'+r'\begin{document}',1)

# Introduction: preserve the three existing complete trees verbatim at this phase.
record('A: two colors/two draws','existing complete tree',4,'all 4 sequences')
record('A: three colors/three draws','existing complete tree',27,'all 27 sequences')
record('B: three-color full arrangements','existing complete tree',6,'all 6 distinct-entry paths; also prefix pairs with forced completion')
intro_small=complete('A: 2^3',it.product('RG',repeat=3),'two colors, three draws')
intro_small+=complete('A: 3^2',it.product('RGB',repeat=2),'three colors, two draws')
intro_small+=complete('A: 4^2',it.product('RGBY',repeat=2),'four colors, two draws')
add_before('For five colors R, G, B, Y',intro_small+r'\clearpage'+'\n')
# Replace only the existing abbreviated five-draw picture and its explanation with a precise comb.
start=s.index('For five colors R, G, B, Y'); end=s.index(r'\BCMap{detailed}{bc-repeat}',start)
s=s[:start]+'For five colors R, G, B, Y, W, record five ordered draws with replacement.\n'+comb('A: 5^5',5,5,True,'five colors, five draws',list('RGBYW'))+s[end:]
add_before(r'\subsubsection*{The pattern and the general expression}',comb('A: five-color pattern k=1..7',5,7,True,'seven draws extend the same restored-choice tree')+r'\clearpage'+'\n')
add_before(r'\subsubsection*{Constructing the factorial quotient}',comb('B: five-marble k=1..5',5,5,False,'full five-marble tree with stopping levels')+'Stopping at depths 0, 1, 2, 3, 4, 5 gives 1, 5, 20, 60, 120, 120 prefixes. The final edge is forced. The three-color complete tree above likewise identifies every pair prefix with its unique full completion.\n')
add_before('Fix one selection of $k$ distinct objects.',complete('C: six ordered pairs',it.permutations('RGB',2),'ordered paths grouped into subsets',group=lambda p:r'$\{'+','.join(sorted(p,key='RGB'.index))+r'\}$')+'The two paths with any fixed brace label form one group of size $2!$. The earlier complete three-color arrangement tree shows all $3!=6$ paths in the single group $\\{R,G,B\\}$.\n')
add_before('For $n=5,k=3$, ordered drawing',subset('C: choose 3 of 5',5,3,'each triple once; omitted pair recovered by complement'))
add_before(r'\textbf{Keep the ordered and unordered equalities separate:}',cases('C: boundary comparison n=4','ordered completion versus membership',[
 ('A','Pair prefixes',r'$12$ prefixes, each with $2$ triple continuations and $1$ final continuation',24,False),
 ('B','Omit one label',r'$1,2,3,4$ each determines one three-member subset',4,False),
 ('C','Omit no labels',r'one full subset; no membership decision remains',1,False)],'These panels count different outcome types and must not be added. The ordered branch represents $12\\cdot2\\cdot1=24$ full rows and the same 24 triples; the membership branches count 4 and 1. An empty selection has one empty path; a singleton has one branch for each label.'))
add_before(r'\subsubsection*{Construct an encoding from color counts}',complete('D: ordered drawings grouped unequally',it.product('RGB',repeat=2),'ordered color sequence',group=lambda p:r'$['+','.join(sorted(p,key='RGB'.index))+']$')+'The RR, GG, BB groups have one path each; RG, RB, GB each have two. Their six group boundaries are the bracket labels, not the first-color branch identities.\n'+subset('D: canonical six multisets',3,2,'six multisets counted once',list('RGB')) .replace('increasing-label selection','canonical selection'))
# Above subset needs repeats, replace generated 3-leaf block with complete six nondecreasing paths.
a=s.index(r'\textbf{Counting tree: six multisets counted once}'); a=s.rfind(r'\par\begin{minipage}',0,a); b=s.index(r'\end{minipage}\par',a)+len(r'\end{minipage}\par')
s=s[:a]+complete('D: six canonical multisets',it.combinations_with_replacement('RGB',2),'six nondecreasing paths, R < G < B','multiset in nondecreasing color order',group=lambda p:''.join(p),canonical=True)+'Sorting each multiset in the fixed order R, G, B gives exactly one path; repetitions such as RR stay valid.\n'+s[b:]
coverage[:]=[x for x in coverage if x['case']!='D: canonical six multisets']
add_before('Check by fixing $x_R=0,1,2,3,4,5$',counts('D: three colors/five draws',3,5,'fix R count, then G count; B is forced'))

# General worked cases; insert after the outcome explanation and before first calculation.
trees={}
trees['WR1']=complete('WR1',it.product('HL',repeat=3),'three-note signals')
trees['WR2']=complete('WR2 main',it.product('RGBY',repeat=2),'four restored colors, two positions')+cases('WR2 check','same-color versus different-color records',[
 ('A','Same color',r'choose color in 4 ways; second is forced equal',4,False),('B','Different colors',r'4 first choices; 3 different second choices',12,False)],'A complete path chooses a case, then the indicated ordered colors. Equality or inequality of the two entries is exhaustive and disjoint; endpoints group all indicated records.',16)
trees['WR3']=''.join(comb('WR3 '+name,n,k,True,name) for name,n,k in [('Base',4,4),('Extra position',4,5),('Extra symbol',5,4)])
trees['WR4']=comb('WR4',3,8,True,'eight lamps; O = off',list('ORG'))+cases('WR4 blocks','two independent blocks',[
 ('A','First: OOOO',r'1 fixed first block; last block has $3^4=81$ choices',81,False),('B','Other first blocks',r'80 other first blocks, each with 81 last blocks',6480,False)],'A full path gives a first-block record and a last-block record. The first block is either OOOO or one of the other 80, so these grouped branches cover all settings once. The two block roles have equal numerical counts, but different identities.',6561)
trees['WR5']=comb('WR5 correct',6,4,True,'replacement permits AAAA')+comb('WR5 distinct comparison',6,4,False,'distinct records only')+cases('WR5 partition','partition of all 1296 records',[
 ('A','All distinct',r'$6\cdot5\cdot4\cdot3$ allowed distinct-entry paths',360,False),('B','Some repeat',r'all remaining records, including AAAA',936,False)],'A record either repeats or does not. Endpoints are disjoint complete-outcome groups, so $1296-360=936$ identifies the repeated group.',1296)
trees['WO1']=complete('WO1',it.permutations('AB'),'two complete arrangements')
trees['WO2']=comb('WO2',4,4,False,'four pieces; forced last choice')
trees['WO3']=comb('WO3 shared stopping levels',4,4,False,'stop at depth 2, 3, or 4')+'At depth 2 there are 12 prefixes. Each has two next edges, producing 24 triples; each triple has one forced final edge, giving 24 full lists. These are prefixes of the same tree, not three quantities to add.\n'
trees['WO4']=comb('WO4',7,4,False,'labels A--G; chair, recorder, timer, reporter')
trees['WO5']=comb('WO5 ordered',6,6,False,'six books; compare depth 5 with depth 6')+cases('WO5 unordered contrast','membership decisions instead of row positions',[
 ('A','Omit one book',r'6 possible omitted labels, each gives one five-book subset',6,False),('B','Omit no book',r'one full six-book subset; no branching remains',1,False)],'The alternatives answer different selection-size questions and are not added. An individual omitted-label branch identifies one subset; the six-label endpoint groups all six. The ordered tree has 720 prefixes at both depths 5 and 6.')
trees['CW1']=subset('CW1',4,2,'increasing paths select each color pair once',list('RGBY'))
trees['CW2']=subset('CW2',6,3,'three-person teams in increasing name order')+complete('CW2 group of 6',it.permutations('123'),'one team, six ordered representations')+'All six paths above represent the single team $\\{1,2,3\\}$; every distinct three-person team has the same six listings. These six are a divisor group, not six teams.\n'
trees['CW3']=subset('CW3 pairs',7,2,'pairs')+subset('CW3 triples',7,3,'triples')+cases('CW3 extension routes','three construction paths to one triple',[
 ('A',r'$\{1,2\}$',r'add 3 to reach $\{1,2,3\}$',1,False),('B',r'$\{1,3\}$',r'add 2 to reach $\{1,2,3\}$',1,False),('C',r'$\{2,3\}$',r'add 1 to reach $\{1,2,3\}$',1,False)],'Here a full path is a pair-plus-new-topic construction, not a final triple. Every triple has exactly these three routes after relabeling. Thus 21 pairs times 5 extensions gives 105 paths in groups of 3, or 35 triples.',3)
trees['CW4']=subset('CW4 omit pair',12,2,'omit two labels; retain their ten-label complement')
trees['CW5']=subset('CW5',8,3,'three selected medal labels')+complete('CW5 listing divisor',it.permutations('123'),'the six listings of one medal subset')+'The six leaf paths form one divisor group. The unused five labels have $5!$ completions in the full eight-label arrangement tree; that tail is a different factor from these $3!$ listings.\n'
trees['CR1']=counts('CR1',2,3,'R count first; B count forced')
trees['CR2']=counts('CR2 encoding',4,3,'four color counts')+cases('CR2 multiplicity check','partition by multiplicity',[
 ('A','3 the same',r'choose repeated color: R, G, B, or Y',4,False),('B','2 + 1',r'4 repeated-color choices; 3 different singleton choices',12,False),('C','1 + 1 + 1',r'choose 3 of 4 colors canonically',4,False)],'A full path gives one multiset. These are all integer multiplicity patterns of 3, hence exhaustive and disjoint. Endpoints group the indicated complete outcomes.',20)
trees['CR3']=''.join(counts('CR3 '+name,n,k,name) for name,n,k in [('Base',3,4),('Extra scoop',3,5),('Extra flavor',4,4)])+cases('CR3 new flavor check','count of the new flavor',[
 ('A',r'$x_4=0$',r'old 3-flavor count lists total 4',15,False),('B',r'$x_4=1$',r'old counts total 3',10,False),('C',r'$x_4=2$',r'old counts total 2',6,False),('D',r'$x_4=3$',r'old counts total 1',3,False),('E',r'$x_4=4$',r'all old counts zero',1,False)],'The first decision fixes the new-flavor count. Endpoints group unique old-flavor count paths; different first counts cannot overlap. Nonzero new-flavor branches contribute $10+6+3+1=20$ new outcomes.',35)
trees['CR4']=subset('CR4 bar positions',12,4,'choose four increasing bar positions among twelve')+'A complete path fixes bar positions, not snack types drawn in time. Its complement fixes the eight star positions. Reading five compartments gives one snack order, and encoding the order recovers the same path. Example bars 3,4,8,10 decode to $(2,0,3,1,2)$.\n'
trees['CR5']=counts('CR5 canonical count lists',3,4,'color counts total four')+cases('CR5 multiplicities','unequal ordered-representation groups',[
 ('A','4',r'3 multisets; 1 ordering each',3,False),('B','3 + 1',r'6 multisets; 4 orderings each',6,False),('C','2 + 2',r'3 multisets; 6 orderings each',3,False),('D','2 + 1 + 1',r'3 multisets; 12 orderings each',3,False)],'Each path first chooses a multiplicity pattern, then a multiset in that group. The patterns exhaust the partitions of 4 into at most 3 positive parts, so no overlap occurs. The endpoint counts are multisets; their unequal sequence-group sizes yield $3(1)+6(4)+3(6)+3(12)=81$.',15)

# Advanced trees expose constraints and alternative constructions explicitly.
trees['AR1']=cases('AR1 fixed positions','place the unique R, then branch in the free slots',[
 ('A','R at position 1',r'R followed by 3 free G/B slots; $2^3$ continuations',8,False),('B','R at position 2',r'one free slot, R, then two free slots; $2^3$',8,False),('C','R at position 3',r'two free slots, R, then one free slot; $2^3$',8,False),('D','R at position 4',r'3 free slots followed by R; $2^3$',8,False),('Q','Another R in a free slot',r'not allowed in any fixed-position case',0,True)],'A complete path records the R position and a G/B assignment to every free position. The R-position cases are disjoint and exhaustive for exactly one R. Grouped endpoints enter three binary decisions. The following full G/B subtree is shared by each allowed case.',32)+complete('AR1 shared continuations',it.product('GB',repeat=3),'the eight free-position assignments','ordered assignment to the three free positions')
trees['AR2']=cases('AR2 red count','choose all R positions, then fill nonred positions',[
 ('Q','0 R: forbidden',r'no R positions; $3^5$ nonred sequences',243,True),('A','1 R',r'$\binom51$ position subsets; $3^4$ continuations each',405,False),('B','2 R',r'$\binom52$ position subsets; $3^3$ each',270,False),('C','3 R',r'$\binom53$ position subsets; $3^2$ each',90,False),('D','4 R',r'$\binom54$ position subsets; $3$ each',15,False),('E','5 R',r'all positions fixed R; no free decisions',1,False)],'A path chooses an R count, its increasing position subset, then one of G/B/Y at each other position. An R in any nonred slot is forbidden. Endpoints group those explicit position and color subtrees. Red count uniquely partitions all 1024 sequences. Removing Q gives 781; removing A as well leaves B--E, totaling 376.',781)
trees['AD1']=cases('AD1 direct and complement','position of the sole red marble',[
 ('A','R at position 1',r'positions 2,3: five then four different nonred labels',20,False),('B','R at position 2',r'positions 1,3: five then four different nonred labels',20,False),('C','R at position 3',r'positions 1,2: five then four different nonred labels',20,False),('Q','No R: forbidden',r'three distinct nonred positions: $5\cdot4\cdot3$',60,True)],'A path fixes the R position (or none), then the ordered nonred entries. Used labels and any second R are forbidden. Sample: RAB; alternatives RBA, RAC remain distinct. The grouped endpoints enter respectively two or three decreasing-choice levels. All four groups partition the unrestricted 120; A+B+C = 60 = 120-Q.',60)
trees['AD2']=cases('AD2 block orientations','compress adjacent A and B',[
 ('A','Block AB',r'arrange block, C, D, E, F in five positions: $5!$',120,False),('B','Block BA',r'arrange block, C, D, E, F in five positions: $5!$',120,False),('Q','No adjacent AB/BA',r'forbidden when counting together; $720-240$',480,True)],'A together-path records one internal block order and a distinct-unit permutation. Endpoints group the five decreasing-choice levels $5,4,3,2,1$. Sample AB,C,D,E,F expands to ABCDEF. Compression is reversible. The two orientations are disjoint; their union has 240 rows. All 720 rows partition into together and apart.',240)+cases('AD2 position-pair check','alternative adjacency construction',[
 ('A','Neighbor pair starts at 1',r'AB or BA, then 4 remaining books in $4!$ orders',48,False),('B','Starts at 2',r'2 orientations times 24 completions',48,False),('C','Starts at 3',r'2 orientations times 24 completions',48,False),('D','Starts at 4',r'2 orientations times 24 completions',48,False),('E','Starts at 5',r'2 orientations times 24 completions',48,False)],'A complete path fixes the unique occupied neighbor pair, its orientation, and the other four entries. Each grouped endpoint represents an orientation split followed by four decreasing-choice levels. The start positions are exhaustive and disjoint for adjacent rows; this is an alternative tree, not an extra factor in the block tree.',240)
trees['AS1']=cases('AS1 art and science','increasing art pair, then science singleton',[
 ('A',r'$\{1,2\}$',r'choose science member S1, S2, S3, S4, or S5',5,False),('B',r'$\{1,3\}$',r'five science continuations',5,False),('C',r'$\{1,4\}$',r'five science continuations',5,False),('D',r'$\{2,3\}$',r'five science continuations',5,False),('E',r'$\{2,4\}$',r'five science continuations',5,False),('Q',r'$\{3,4\}$',r'five science continuations',5,False)],'Each first edge chooses a whole canonical art-pair group, not an individual art student. A complete path then chooses one science member. Endpoint groups omit just the five named singleton edges. Every valid team uniquely splits by club membership; 3-art and 2-science constructions are forbidden. Each art pair has 2 ordered listings, hence $4\cdot3/2=6$ first branches.',30)
trees['AS2']=cases('AS2 complement and disjoint cases','number of leaders in the team',[
 ('Q','0 leaders: forbidden',r'canonical 4-subset of six others: $\binom64$',15,True),('A','Exactly 1 leader',r'2 leader choices, then canonical 3-subset of six: $2\cdot20$',40,False),('B','Both leaders',r'leaders fixed; canonical 2-subset of six: $\binom62$',15,False)],'A complete path gives a leader subset and an other-student subset. Canonical increasing paths count each component once. The leader-count branches exhaust 0,1,2 and cannot overlap. Endpoints group those subset trees. Sample A: L1 with {1,2,3}; sample B: L1,L2 with {1,2}. The equal values 15 for Q and B describe different sets. All teams: $15+40+15=70$; valid: $70-Q=A+B$.',55)
trees['AM1']=cases('AM1 restriction','reserve one occurrence of each type',[
 ('Q','Some type absent',r'forbidden count lists; unrestricted 36 minus valid 15',21,True),('A','All types positive',r'reserve (1,1,1); residual counts total 4',15,False)],'A path enters a complete count-list group. Positivity or its failure partitions all 36 orders. For the allowed group, subtraction of (1,1,1) is reversible and does not change the count. The next tree branches through its residual counts.',15)+counts('AM1 residual',3,4,'residual first count; add one per type when decoding',shift=lambda j:r'$y_1='+str(j)+r',\ x_1='+str(j+1)+'$')
trees['AM2']=cases('AM2 original restrictions','B required; then apply the A limit',[
 ('Q','B = 0: forbidden',r'A+C=7 gives 8 original count lists',8,True),('A','B positive; A = 0',r'$b=1,\ldots,7$; $c=7-b$',7,False),('B','B positive; A = 1',r'$b=1,\ldots,6$; $c=6-b$',6,False),('C','B positive; A = 2',r'$b=1,\ldots,5$; $c=5-b$',5,False),('D','B positive; A at least 3',r'reserve B and 3 A; residual total 3 gives 10',10,True)],'A full path gives (a,b,c). Original unrestricted count lists total 36. After excluding Q, reserve one B: 28 remain. A,B,C,D partition those 28 by A count. Endpoints are grouped count-choice subtrees with C forced. D is exactly the forbidden residual set removed from 28; allowed A+B+C = 18.',18)+counts('AM2 forbidden residual',3,3,'inside forbidden D: remove the reserved B and three A')+'Decode this forbidden tree by $(a,b,c)=(x_1+3,x_2+1,x_3)$. Its ten paths correspond exactly to the ten orders removed, not ten valid orders.\n'

# Expand a representative grouped entrance in each constrained construction.
# The identified component is shared only with the explicitly stated relabeling.
trees['AR2']+=subset('AR2 sample R-position subset',5,2,'expand the two-R position choice')+comb('AR2 sample nonred slots',3,3,True,'expand the three nonred slots',list('GBY'))+'Combine the complete position path (1,2) with the complete nonred path GGG to get RRGGG. Any other two-position path has the same 27 nonred continuations. For a different R count, change only the subset size and number of free slots as labeled in the case tree. These sample panels expand existing entrances; do not add their leaves to 781 again.\n'
trees['AD1']+=comb('AD1 shared nonred subtree',5,2,False,'two free nonred slots; labels A--E')+'For the R-first branch, the complete path A,B produces RAB. Put the same two-slot subtree into either other fixed R position to get ARB or ABR. It expands each 20-path entrance in the case tree once.\n'
trees['AD2']+=comb('AD2 block-unit subtree',5,5,False,'five distinct units: T is the AB or BA block',list('TCDEF'))+'The complete unit path TCDEF expands to ABCDEF in the AB branch and BACDEF in the BA branch. Used units cannot recur. Each unit arrangement has one of five positions for T and one of $4!=24$ orders of the other units: $5\cdot24=120$ per orientation, agreeing with the alternative construction.\n'
trees['AS1']+=complete('AS1 science expansion',[(f'S{i}',) for i in range(1,6)],'expand the science choices for art pair {1,2}','science singleton, with art pair fixed')+'The complete path S1 gives team {1,2,S1}; similarly S2 through S5 give the other four teams for this art pair. Each other art pair has exactly this five-leaf subtree.\n'
trees['AS2']+=subset('AS2 sample other-student subset',6,3,'expand the other-member selection for one leader')+'Fix leader L1. The complete canonical path (1,2,3) gives team {L1,1,2,3}. Fixing L2 uses the same 20-path subtree. With both leaders fixed, use a separate increasing tree of length two, including the pair {5,6}, giving 15 paths; with no leader, select four entries, again 15 paths. Those are separate canonical trees, not truncations with a forced equality of counts.\n'
trees['AM2']+=counts('AM2 allowed A=0 expansion',2,6,'inside allowed A: choose residual B, then C')+'In this panel $x_1=b-1$, $x_2=c$, with $a=0$ fixed. Thus the complete path (0,6) decodes to (a,b,c)=(0,1,6). For a=1 or 2, change the residual total to 5 or 4, yielding the six or five paths stated in the case tree.\n'

for ident in trees:
    trees[ident]=trees[ident].replace('Another R in a free slot','Extra R: forbidden').replace('Neighbor pair starts at 1','Pair starts at 1').replace('No adjacent AB/BA','A,B apart')
    trees[ident]=trees[ident].replace('Extra R: forbidden','Extra R').replace('0 leaders: forbidden','0 leaders')
    trees[ident]=trees[ident].replace('B positive; A = 0',r'$b\geq1,\ a=0$').replace('B positive; A = 1',r'$b\geq1,\ a=1$').replace('B positive; A = 2',r'$b\geq1,\ a=2$').replace('B positive; A at least 3',r'$b\geq1,\ a\geq3$').replace('B = 0: forbidden',r'$b=0$: forbidden')

for ident,tree in trees.items():
    marker=r'\BCSolution{'+ident+'}'
    start=s.index(marker)+len(marker)
    # Place after first outcome paragraph, always before the first displayed calculation.
    end=s.index(r'\BCSummary',start)
    segment=s[start:end]
    blank=segment.find('\n\n'); display=segment.find(r'\[')
    offsets=[x for x in (blank,display) if x>=0]
    at=start+min(offsets) if offsets else start
    s=s[:at]+'\n'+tree+'\n'+s[at:]

# n=0/k=0 and one-category cases have no useful branching: retain exact explicit explanations.
for key,why in [
 ('A: empty sequence','A zero-decision tree has one root which is also its leaf; the existing empty-product explanation is more informative.'),
 ('B/C: empty or full subset boundaries','Empty choices and the full subset each have one canonical path; explicit root/leaf interpretation and membership contrast retained.'),
 ('D: one category or zero draws','All counts or all separators are forced; the existing unique encoding is the accurate visual representation.'),
 ('Symbolic reference','The four required symbolic procedure maps summarize formulas; contextual counting trees remain in the linked introduction.')]:
    record(key,'explicit nonbranching representation',1,why)

TARGET.write_text(s,encoding='utf-8')
(WORK/'trees-neutral.tex').write_text(s,encoding='utf-8')
(WORK/'coverage-data.json').write_text(json.dumps(coverage,indent=2),encoding='utf-8')
print(f'{len(coverage)} coverage entries; {len(trees)} solutions with trees; source {len(s)} characters')
