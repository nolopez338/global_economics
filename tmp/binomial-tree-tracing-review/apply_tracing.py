from pathlib import Path
import re,json
W=Path(__file__).resolve().parent
T=W.parents[1]/'book/fundamentals/binomial_combinations.tex'
s=(W/'trees-neutral.tex').read_text(encoding='utf-8')
old=r'''% Local possibility identities. Palette is applied only after the tree audit.
\newcommand{\BCSet}[2]{#2}
\tikzset{bc-A/.style={},bc-B/.style={},bc-C/.style={},bc-D/.style={},bc-E/.style={},bc-Q/.style={}}'''
new=r'''% Local possibility-set identities; shared n/k/operator/result roles stay unchanged.
% A key is local to its named tree or comparison, never a numeral or counting family.
\definecolor{BCTraceA}{HTML}{0072B2}
\definecolor{BCTraceB}{HTML}{D55E00}
\definecolor{BCTraceC}{HTML}{009E73}
\definecolor{BCTraceD}{HTML}{8E5EA2}
\definecolor{BCTraceE}{HTML}{B77900}
\definecolor{BCTraceQ}{HTML}{4D4D4D}
\newcommand{\BCSetMath}[2]{\colorbox{\BCTraceCurrent!13}{$\mathsurround=0pt #1#2$}}
\newcommand{\BCSet}[2]{\ifGTenHighlights\begingroup
 \edef\BCTraceCurrent{BCTrace#1}\color{\BCTraceCurrent!62!black}\setlength{\fboxsep}{.25mm}
 \ifmmode\mathpalette\BCSetMath{#2}\else\colorbox{\BCTraceCurrent!13}{#2}\fi
 \endgroup\else#2\fi}
\newcommand{\BCBadge}[2]{\BCSet{#1}{\textsf{#2}}}
\newcommand{\BCStar}{\BCSet{C}{\star}}
\newcommand{\BCBar}{\BCSet{E}{\mid}}
\def\BCidR{A}\def\BCidG{B}\def\BCidB{C}
\newcommand{\BCFirst}[2]{\BCSet{\csname BCid#1\endcsname}{#2}}
\newcommand{\BCIndex}[2]{\ifcase#1\BCSet{A}{#2}\or\BCSet{B}{#2}\or\BCSet{C}{#2}\fi}
\tikzset{
 bc-A/.code={\ifGTenHighlights\pgfkeysalso{draw=BCTraceA!75!black}\fi},
 bc-B/.code={\ifGTenHighlights\pgfkeysalso{draw=BCTraceB!75!black}\fi},
 bc-C/.code={\ifGTenHighlights\pgfkeysalso{draw=BCTraceC!75!black}\fi},
 bc-D/.code={\ifGTenHighlights\pgfkeysalso{draw=BCTraceD!75!black}\fi},
 bc-E/.code={\ifGTenHighlights\pgfkeysalso{draw=BCTraceE!75!black}\fi},
 bc-Q/.code={\ifGTenHighlights\pgfkeysalso{draw=BCTraceQ}\fi},
 bc-name/.code={\edef\BCCurrentCase{\csname BCid#1\endcsname}\pgfkeysalso{bc-\BCCurrentCase}},
 bc-index/.code={\ifcase#1\pgfkeysalso{bc-A}\or\pgfkeysalso{bc-B}\or\pgfkeysalso{bc-C}\fi}}
'''
assert old in s
s=s.replace(old,new)
# Keep maps and their return links together. Narrow the local compact row gaps, not the library.
s=s.replace(r'\begin{PracticeMap}[mode=#1]{#2}',r'\begin{PracticeMap}[mode=#1,row gap=3mm]{#2}')
s=s.replace(r'\newcommand{\BCSummary}[4]{\BCMap{compact}{#1}{#2}{#3}{#4}}',r'\newcommand{\BCSummary}[4]{\par\begin{minipage}{\linewidth}\BCMap{compact}{#1}{#2}{#3}{#4}}')
s=s.replace(r'\par\secInicio[#1][#2]}',r'\par\secInicio[#1][#2]\end{minipage}\par}')
# Extend the existing concise legend in place, with only short entries.
needle=r'$m!$; $x_i$ & Factorial; category count & Decreasing product; occurrences of color $i$.\\'
s=s.replace(needle,needle+r'''[3pt]
\BCBadge{A}{A}, \BCBadge{B}{B}, \BCBadge{C}{C}, \BCBadge{D}{D}, \BCBadge{E}{E}, \BCBadge{Q}{Q} & Named possibility sets & Match a local label to its branches and contribution.\\[3pt]
$\BCStar$; $\BCBar$ & Occurrences; separators & Stars fill categories; bars separate them.\\''')
needle='Words and notation preserve the meaning in grayscale\nand with highlights disabled.'
s=s.replace(needle,needle+r'''

Local keys use blue A, orange B, teal C, purple D, ochre E and charcoal Q.
A key names a set or construction component, not a numeral or a counting family.
Keys restart in each named panel. Lettered labels, group boundaries and explicit
counts remain when color is off. In a complete tree a terminal is one outcome;
a dashed entrance groups omitted paths only when its label says so. A marked
$\times$ branch is forbidden. Color alone says nothing about likelihood.
The violet result treatment denotes a total; it does not give the union the
identity of one contributor. A badge beside a formula carries case identity
while its $\BCN{n}$ and $\BCK{k}$ retain their own roles.''')
# Detailed notation rows use the same meanings and linked real examples.
needle=r'$(R,G)$; $\{R,G\}$&List; subset'
at=s.index(needle)
s=s[:at]+r'''\BCBadge{A}{A}; \BCBadge{B}{B}; D$d$&Possibility identity&Local name for an outcome set, branch group or construction component; not a universal color for a number.&
\textbullet\ \hyperref[bc:repeat]{A}: R-, G-, B-first groups each contribute a different 9.\par
\textbullet\ \hyperref[bc:subset]{C}: equal brace labels group ordered listings.\\[5pt]
$\BCStar$; $\BCBar$&Encoding components&Teal stars count occurrences; ochre bars separate categories. Badges S and T identify their position sets.&
\textbullet\ \hyperref[bc:multiset]{D}: S has 5 stars, T has 2 bars, hence 7 positions; choosing S fixes T.\\[5pt]
'''+s[at:]

# Three required existing complete trees: branches retain the identity of their first choice.
a=s.index(r'\subsubsection*{Example A:'); b=s.index(r'\subsubsection*{Short counts',a)
p=s[a:b]
p=p.replace(r'{R};\node[bcn] (g)',r'{\BCSet{A}{R}};\node[bcn] (g)').replace(r'(1,-1) {G}',r'(1,-1) {\BCSet{B}{G}}')
p=p.replace(r'(root)--(r);\draw[bctree] (root)--(g)',r'(root)--(r);\draw[bctree,bc-B] (root)--(g)').replace(r'\draw[bctree] (root)--(r)',r'\draw[bctree,bc-A] (root)--(r)')
p=p.replace(r'\p/\yy in {r/1,g/-1}',r'\p/\yy/\co in {r/1/A,g/-1/B}')
p=p.replace(r'{R};',r'{\BCSet{\co}{R}};').replace(r'{G};',r'{\BCSet{\co}{G}};')
p=p.replace(r'\draw[bctree] (\p)',r'\draw[bctree,bc-\co] (\p)')
for label,co in [('RR','A'),('RG','A'),('GR','B'),('GG','B')]:
    p=p.replace('{'+label+'};',r'{\BCSet{'+co+'}{'+label+'}};')
p=p.replace('$2+2=2\\times2=',r'$\BCSet{A}{2}+\BCSet{B}{2}=2\times2=')
p=p.replace(r'{\a};',r'{\BCIndex{\i}{\a}};').replace(r'{\b};',r'{\BCIndex{\i}{\b}};').replace(r'{\c};',r'{\BCIndex{\i}{\c}};').replace(r'{\a\b\c};',r'{\BCIndex{\i}{\a\b\c}};')
p=p.replace(r'\draw[bctree]',r'\draw[bctree,bc-index=\i]') if False else p
for edge in ['(root)--(a\\i)','(a\\i)--(b\\i\\j)','(b\\i\\j)--(c\\i\\j\\l)']:
    p=p.replace(r'\draw[bctree] '+edge,r'\draw[bctree,bc-index=\i] '+edge)
p=p.replace('$9+9+9=',r'$\BCSet{A}{9}+\BCSet{B}{9}+\BCSet{C}{9}=')
p=re.sub(r'\\clearpage\s*$','',p)
p+='\nEach of the three first-color sets has all R, G, B branches at every remaining level. A full path is an ordered sequence; distinct paths differ at a draw. Terminal labels are complete outcomes. The three named sets exhaust the 27 sequences and do not overlap.\n'+r'\clearpage'+'\n'
s=s[:a]+p+s[b:]
a=s.index(r'\subsubsection*{Example B:'); b=s.index(r'\subsubsection*{Partial lists',a)
p=s[a:b]
p=p.replace(r'{\b};',r'{\BCFirst{\a}{\b}};').replace(r'{\c};',r'{\BCFirst{\a}{\c}};').replace(r'{\a\b\c};',r'{\BCFirst{\a}{\a\b\c}};').replace(r'{\a};',r'{\BCFirst{\a}{\a}};')
p=p.replace(r'\draw[bctree]',r'\draw[bctree,bc-name=\a]')
p=p.replace('Three first choices, two next choices',r'First-color sets \BCSet{A}{R}, \BCSet{B}{G}, \BCSet{C}{B} contribute $\BCSet{A}{2}+\BCSet{B}{2}+\BCSet{C}{2}=\BCComb{6}$. Every terminal is one full list. Unused-color branches exhaust the possibilities without overlap. Three first choices, two next choices')
s=s[:a]+p+s[b:]

# Purposeful table treatments, preserving component n/k semantics.
a=s.index(r'\toprule Draws'); b=s.index(r'\bottomrule',a)
p=s[a:b]
rows=[]
for line in p.splitlines():
    if '&' in line and not line.startswith(r'\toprule'):
        cells=line.split('&')
        if len(cells)==4:
            cells[0]=re.sub(r'^(\d+)',lambda m:r'$\BCK{'+m[1]+'}$',cells[0])
            cells[1]=cells[1].replace('5',r'\BCN{5}')
            cells[2]=re.sub(r'5\^([1-7])',lambda m:r'\BCRise{5}{'+m[1]+'}',cells[2])
            cells[3]=re.sub(r'^(\d+)',lambda m:r'$\BCComb{'+m[1]+'}$',cells[3])
            line='&'.join(cells)
    rows.append(line)
s=s[:a]+'\n'.join(rows)+'\n'+s[b:]
a=s.index(r'\toprule $k$'); b=s.index(r'\bottomrule',a)
p=s[a:b]
co={'5':'A','4':'B','3':'C','2':'D','1':'E'}
rows=[]
for line in p.splitlines():
    cells=line.split('&')
    if len(cells)==4 and not line.startswith(r'\toprule'):
        cells[0]=re.sub(r'^(\d+)',lambda m:r'$\BCK{'+m[1]+'}$',cells[0])
        cells[1]=re.sub(r'([1-5])',lambda m:r'\BCSet{'+co[m[1]]+'}{'+m[1]+'}',cells[1])
        cells[3]=re.sub(r'^(\d+)',lambda m:r'$\BCComb{'+m[1]+'}$',cells[3])
        line='&'.join(cells)
    rows.append(line)
s=s[:a]+'\n'.join(rows)+'\n'+s[b:]
pos=s.index(r'\toprule $k$')
s=s[:pos]+s[pos:].replace(r'\end{center}',r'''\end{center}
Here the factor identities C1--C5 mean choices at positions 1--5:
$\BCSet{A}{5},\BCSet{B}{4},\BCSet{C}{3},\BCSet{D}{2},\BCSet{E}{1}$.
Each row keeps exactly its first $\BCK{k}$ factors. These factor identities
differ from D$d$, the first-departure sets in the later tree.''',1)
# Grouping table matches the C ordered tree's unordered group identities.
for old,new in [
 (r'RG, GR&$\{R,G\}$',r'\BCSet{A}{RG, GR}&$\BCSet{A}{\{R,G\}}$'),
 (r'RB, BR&$\{R,B\}$',r'\BCSet{B}{RB, BR}&$\BCSet{B}{\{R,B\}}$'),
 (r'GB, BG&$\{G,B\}$',r'\BCSet{C}{GB, BG}&$\BCSet{C}{\{G,B\}}$')]:
    s=s.replace(old,new)
# Distinguish multiset brackets from set braces when repeats occur.
a=s.index(r'\textbf{Counting tree: ordered paths grouped into subsets}')
b=s.index(r'\textbf{Counting tree: six nondecreasing paths')
part=s[a:b]
d=part.index(r'\textbf{Counting tree: ordered paths grouped unequally}') if r'\textbf{Counting tree: ordered paths grouped unequally}' in part else -1
# Actual title is the supplied title below.
start=s.index(r'\textbf{Counting tree: ordered color sequence}')
if start>=0:
    end=s.index(r'\end{minipage}',start)
    p=s[start:end]
    p=re.sub(r'\\\{([RGB]),([RGB])\\\}',r'[\1,\2]',p)
    p=p.replace('Matching group labels','Matching multiset brackets')
    s=s[:start]+p+s[end:]
s=s.replace('Their six group boundaries are the brace labels','Their six multiset group boundaries are the bracket labels')
# Encoding table uses an outcome badge, then stars/bars as separate components.
for row,co in [('RR','A'),('RG','B'),('BB','Q'),('RB','C')]:
    pat=re.compile(r'^'+row+r'&\$([^$]+)\$&\$([^$]+)\$',re.M)
    s=pat.sub(lambda m:r'\BCBadge{'+co+'}{'+row+r'}&$\BCSet{'+co+'}{'+m[1]+r'}$&$'+m[2].replace(r'\star',r'\BCStar').replace(r'\mid',r'\BCBar')+'$',s)
# Component roles in the 2x2 reference table.
a=s.index(r'\textbf{The $2\times2$ comparison.}'); b=s.index('Construct the count using choices',a)
p=s[a:b].replace('$n^k$',r'$\BCRise{n}{k}$').replace('$P(n,k)=n!/(n-k)!$',r'$\BCPerm{n}{k}=n!/(n-k)!$').replace(r'$\binom{k+n-1}{k}$',r'$\BCStars{n}{k}$').replace(r'$\binom nk=n!/[k!(n-k)!]$',r'$\BCChoose{n}{k}=n!/[k!(n-k)!]$')
s=s[:a]+p+s[b:]

# Local prose and arithmetic tracing: these are semantic substitutions, scoped by solution.
traces={
'WR1':r'First-note sets: $\BCSet{A}{4}+\BCSet{B}{4}=\BCComb{8}$, matching H-first and L-first branches.',
'WR2':r'The complete tree has R/G/B/Y-first contributions $\BCSet{A}{4}+\BCSet{B}{4}+\BCSet{C}{4}+\BCSet{D}{4}=\BCComb{16}$. In the separate equality check, \BCBadge{A}{same} contributes $\BCSet{A}{4}$ and \BCBadge{B}{different} contributes $\BCSet{B}{12}$.',
'WR3':r'Comparison badges: \BCBadge{A}{Base} $\BCComb{256}$; \BCBadge{B}{Extra position} $\BCComb{1024}$; \BCBadge{C}{Extra symbol} $\BCComb{625}$. Thus $\BCSet{B}{1024}-\BCSet{C}{625}=\BCComb{399}$; increases from A are $\BCSet{B}{1024}-\BCSet{A}{256}=768$ and $\BCSet{C}{625}-\BCSet{A}{256}=369$.',
'WR4':r'Block factors have distinct component identities: \BCBadge{A}{first block} $\BCSet{A}{81}$ times \BCBadge{B}{last block} $\BCSet{B}{81}=\BCComb{6561}$. In the partition tree, the OOOO-first-block group contributes 81 and the other-first-block group contributes 6480; those are different local keys.',
'WR5':r'The partition tree traces \BCBadge{A}{distinct} $\BCSet{A}{360}$ and \BCBadge{B}{repeated} $\BCSet{B}{936}$ into $\BCSet{A}{360}+\BCSet{B}{936}=\BCComb{1296}$. Hence $1296-\BCSet{A}{360}=\BCSet{B}{936}$.',
'WO1':r'First-card sets contribute $\BCSet{A}{1}+\BCSet{B}{1}=\BCComb{2}$; the forced final edges multiply each by 1.',
'WO2':r'The first-piece partition is \BCBadge{A}{A-first} $\BCSet{A}{6}$, \BCBadge{B}{B-first} $\BCSet{B}{6}$, \BCBadge{C}{C-first} $\BCSet{C}{6}$, \BCBadge{D}{D-first} $\BCSet{D}{6}$. Their disjoint union has $\BCComb{24}$ rows; the first-departure diagram subdivides this same tree differently.',
'WO3':r'Stopping-level badges distinguish \BCBadge{A}{pairs} 12, \BCBadge{B}{triples} 24 and \BCBadge{C}{full lists} 24. The last two equal values have different outcome definitions; their forced-edge pairing explains the equality.',
'WO4':r'Job-block components: \BCBadge{A}{chair/recorder} $\BCSet{A}{42}$ times \BCBadge{B}{timer/reporter} $\BCSet{B}{20}=\BCComb{840}$. They count independent successive choices after used names are excluded.',
'WO5':r'Ordered stopping levels each give $\BCComb{720}$. In the separate membership tree, \BCBadge{A}{omit one} contributes $\BCSet{A}{6}$, whereas \BCBadge{B}{omit none} contributes $\BCSet{B}{1}$. These two selection-size counts are compared, not added.',
'CW1':r'Canonical first-color contributions are $\BCSet{A}{3}+\BCSet{B}{2}+\BCSet{C}{1}=\BCComb{6}$. Each unordered pair also has two ordered representations; the divisor $2!$ groups the 12 ordered paths, not the six canonical paths.',
'CW2':r'\BCBadge{A}{One fixed team} has \BCSet{A}{six ordered listings}; this group size is the divisor $3!=6$ in $120/6=\BCComb{20}$. The unused-tail $3!$ is a different construction component despite its equal value.',
'CW3':r'Comparison: \BCBadge{A}{pairs} $\BCComb{21}$ and \BCBadge{B}{triples} $\BCComb{35}$. In the route tree the three differently labeled paths to a fixed triple contribute $\BCSet{A}{1}+\BCSet{B}{1}+\BCSet{C}{1}=3$; that route group is the divisor in $105/3=35$.',
'CW4':r'\BCBadge{A}{Omitted pair} and \BCBadge{B}{selected ten} are complementary position sets. The same 66 complete outcomes can be labeled either way; the canonical tree counts omitted pairs once, then complementing relabels them.',
'CW5':r'\BCBadge{A}{Unused tail} has $5!=120$ completions; \BCBadge{B}{selected-member listings} has $3!=6$ representations. First $40320/120=336$ lists, then $336/6=\BCComb{56}$ subsets. The six-path panel displays the second divisor group explicitly.',
'CR1':r'\BCBadge{C}{S: stars} has 3 occurrence positions and \BCBadge{E}{T: bars} has 1 separator position. S and T partition 4 encoding positions. The four first-count branches each contribute one multiset, not equal numbers of drawing sequences.',
'CR2':r'Multiplicity check: \BCBadge{A}{3} contributes $\BCSet{A}{4}$, \BCBadge{B}{2+1} contributes $\BCSet{B}{12}$, \BCBadge{C}{1+1+1} contributes $\BCSet{C}{4}$; $\BCSet{A}{4}+\BCSet{B}{12}+\BCSet{C}{4}=\BCComb{20}$. Equal 4s retain different labels.',
'CR3':r'Comparison badges: \BCBadge{A}{Base} $\BCComb{15}$; \BCBadge{B}{Extra scoop} $\BCComb{21}$; \BCBadge{C}{Extra flavor} $\BCComb{35}$. In the new-flavor partition, $\BCSet{A}{15}+\BCSet{B}{10}+\BCSet{C}{6}+\BCSet{D}{3}+\BCSet{E}{1}=\BCComb{35}$; B--E contribute the increase 20.',
'CR4':r'\BCBadge{C}{S: stars} gives 8 occurrence positions; \BCBadge{E}{T: bars} gives 4 separator positions. Choosing T among 12 positions gives $\binom{12}{4}=\BCComb{495}$; S is its complement. The factor $4!$ groups listings of T, not purchase sequences.',
'CR5':r'Multiset contributions are $\BCSet{A}{3}+\BCSet{B}{6}+\BCSet{C}{3}+\BCSet{D}{3}=\BCComb{15}$. Ordered-path groups contribute $\BCSet{A}{3}\cdot1+\BCSet{B}{6}\cdot4+\BCSet{C}{3}\cdot6+\BCSet{D}{3}\cdot12=\BCComb{81}$. The 1,4,6,12 are group sizes, so a universal $4!$ divisor fails.',
'AR1':r'The four R-position sets contribute $\BCSet{A}{8}+\BCSet{B}{8}+\BCSet{C}{8}+\BCSet{D}{8}=4\cdot8=\BCComb{32}$. The shared eight-path subtree is reused once for each fixed R position; its G/B colors are local to that subtree.',
'AR2':r'Forbidden \BCBadge{Q}{0 R} contributes $\BCSet{Q}{243}$, so $1024-\BCSet{Q}{243}=\BCComb{781}$. Exactly-one \BCBadge{A}{1 R} contributes $\BCSet{A}{405}$; B--E give $\BCSet{B}{270}+\BCSet{C}{90}+\BCSet{D}{15}+\BCSet{E}{1}=\BCComb{376}=781-\BCSet{A}{405}$.',
'AD1':r'The required-R position sets give $\BCSet{A}{20}+\BCSet{B}{20}+\BCSet{C}{20}=\BCComb{60}$. Forbidden \BCBadge{Q}{no R} gives a different $\BCSet{Q}{60}$; $120-\BCSet{Q}{60}=\BCComb{60}$ counts the allowed union.',
'AD2':r'Block orientations contribute $\BCSet{A}{120}+\BCSet{B}{120}=\BCComb{240}$. The apart set has $\BCSet{Q}{480}=720-240$. In the alternative position-pair tree, five disjoint start sets each contribute $2\cdot24=48$, so their sum is also 240.',
'AS1':r'The six canonical art-pair sets each have 5 science continuations: $\BCSet{A}{5}+\BCSet{B}{5}+\BCSet{C}{5}+\BCSet{D}{5}+\BCSet{E}{5}+\BCSet{Q}{5}=6\cdot5=\BCComb{30}$. The factor 6 counts art pairs; the factor 5 counts science singleton continuations.',
'AS2':r'Forbidden \BCBadge{Q}{0 leaders} contributes $\BCSet{Q}{15}$. Allowed \BCBadge{A}{1 leader} contributes $\BCSet{A}{40}$ and \BCBadge{B}{2 leaders} contributes a different $\BCSet{B}{15}$. Thus $70-\BCSet{Q}{15}=\BCSet{A}{40}+\BCSet{B}{15}=\BCComb{55}$.',
'AM1':r'\BCBadge{A}{All positive} is the allowed group of 15; \BCBadge{Q}{some absent} is the forbidden group of 21. Within the residual tree, the five first-count sets contribute $\BCSet{A}{5}+\BCSet{B}{4}+\BCSet{C}{3}+\BCSet{D}{2}+\BCSet{E}{1}=\BCComb{15}$. Each original count is restored by adding one.',
'AM2':r'After reserving B, forbidden \BCBadge{D}{A at least 3} contributes $\BCSet{D}{10}$. The allowed branches give $\BCSet{A}{7}+\BCSet{B}{6}+\BCSet{C}{5}=\BCComb{18}=28-\BCSet{D}{10}$. The final residual tree expands D and must be decoded by adding the reserved 3 A and 1 B.',
}
for ident,trace in traces.items():
    a=s.index(r'\BCSolution{'+ident+'}'); b=s.index(r'\BCBack',a)
    p=s[a:b]
    # Apply n and k role wrappers only in explicit assignments, outside new tree blocks.
    chunks=re.split(r'(\\par\\begin\{minipage\}.*?\\end\{minipage\}\\par)',p,flags=re.S)
    for i in range(0,len(chunks),2):
        chunks[i]=re.sub(r'(?<![A-Za-z])n=(\d+)',lambda m:r'\BCN{n}=\BCN{'+m[1]+'}',chunks[i])
        chunks[i]=re.sub(r'(?<![A-Za-z])k=(\d+)',lambda m:r'\BCK{k}=\BCK{'+m[1]+'}',chunks[i])
    p=''.join(chunks)
    marker=r'\BCSummary'
    p=p.replace(marker,r'\par\textbf{Trace the contributions.} '+trace+'\n'+marker,1)
    # Carry the local comparison badges to the actual tree panel titles.
    if ident in ['WR3','CR3']:
        for title,co in [('Base','A'),('Extra position','B'),('Extra scoop','B'),('Extra symbol','C'),('Extra flavor','C')]:
            p=p.replace(r'Counting tree: '+title+'}',r'Counting tree: \BCBadge{'+co+'}{'+title+'}}')
    s=s[:a]+p+s[b:]

# Stars and bars in actual-value and symbolic procedure maps retain separate component roles.
def map_components(m):
    p=m.group(0)
    p=re.sub(r'(?<![\\\w])(\d+) stars',lambda x:r'\BCBadge{C}{S} $\BCSet{C}{'+x[1]+'}$ stars',p)
    p=re.sub(r'(?<![\\\w])(\d+) bars?\b',lambda x:r'\BCBadge{E}{T} $\BCSet{E}{'+x[1]+'}$ '+('bar' if x[1]=='1' else 'bars'),p)
    return p
# Short local fragment scope avoids altering tree definitions or labels.
s=re.sub(r'\\BCSummary\{bc-multiset\}.*?(?=\\BCBack)',map_components,s,flags=re.S)
s=s.replace('Five stars and $3-1=2$ bars correspond to count lists.',r'\BCBadge{C}{S}: five stars; \BCBadge{E}{T}: $3-1=2$ bars; together seven positions.')
s=s.replace(r'$x_i$; $\star$, $\mid$&Category count; encoding&$x_i\geq0$ occurrences in category $i$; star = occurrence, bar = separator.',r'$x_i$&Category count&$x_i\geq0$ occurrences in category $i$; the counts total $k$.')
s=s.replace('A key names a set or construction component, not a numeral or a counting family.', 'A key names a set or construction component, not a numeral or a counting family. Marble letters R, G, B name physical colors; a blue R badge still means the red-first set.')
s=s.replace('Decode $\\mid\\star\\star\\mid$ as $(0,2,0)$, or GG. Encode\n$(0,1,1)$ as $\\mid\\star\\mid\\star$, or GB.',r'Decode $\BCBar\BCStar\BCStar\BCBar$ as $\BCSet{D}{(0,2,0)}$, or \BCBadge{D}{GG}. Encode $\BCSet{E}{(0,1,1)}$ as $\BCBar\BCStar\BCBar\BCStar$, or \BCBadge{E}{GB}.')
s=s.replace('$k$ stars and $n-1$ bars occupy $k+n-1$ positions.',r'\BCBadge{C}{S}: $\BCK{k}$ stars; \BCBadge{E}{T}: $\BCN{n}-1$ bars; together $k+n-1$ positions.')
# A meaningful nonbranching visual is explicitly described rather than pretending to branch.
s=s.replace('zero entries; zero entries does not mean zero possibilities.', 'zero entries; zero entries does not mean zero possibilities. A zero-decision tree has one node: its root is also its sole terminal. There is no branch to draw.')
s=s.replace('For $n=1,k=0$, the encoding is empty and still unique.', 'For $n=1,k=0$, the encoding is empty and still unique. These forced encodings have a single path with no choice split; a branching tree would invent alternatives.')
# Tighten introductory pagination: do not dedicate a page to a single short abbreviation.
s=s.replace(r'\end{minipage}\par'+'\n'+r'\clearpage'+'\n'+r'\subsubsection*{The pattern',r'\end{minipage}\par'+'\n'+r'\subsubsection*{The pattern')
s=re.sub(r'\\clearpage\s*(?=\\subsubsection\*\{(?:The pattern|Compare, interpret, and check))','',s)
# Match the introductory map's check to the six count branches immediately above it.
s=s.replace('$6+5+4+3+2+1=21$',r'$\BCSet{A}{6}+\BCSet{B}{5}+\BCSet{C}{4}+\BCSet{D}{3}+\BCSet{E}{2}+\BCSet{Q}{1}=\BCComb{21}$')
s=s.replace('The final residual tree expands D','The forbidden residual tree expands D')
# Keep the concise legend brief; reading conventions belong to the detailed reference.
long_start=s.index('Local keys use blue A, orange B, teal C, purple D, ochre E and charcoal Q.')
long_end=s.index(r'\subsection{Permutations with replacement}',long_start)
long_text=s[long_start:long_end].strip()
short_text='Local keys: blue A, orange B, teal C, purple D, ochre E, charcoal Q. Keys restart by named panel. Labels identify sets or components, never a numeral; violet marks a total. R, G, B still name marble colors. Text and boundaries retain the meaning without color.\n\n'
s=s[:long_start]+short_text+s[long_end:]
at=s.index(r'\clearpage'+'\n'+r'\subsection*{Choose the family')
s=s[:at]+long_text+'\n\n'+s[at:]
a=s.index(r'\subsubsection*{Example A:'); b=s.index(r'\clearpage',a)
s=s[:a]+r'\par\begin{minipage}{\linewidth}'+'\n'+s[a:b]+r'\end{minipage}\par'+'\n'+s[b:]
# Name unlabeled objects once, before any such tree.
s=s.replace('Answers count possibilities and have no physical units.', 'Answers count possibilities and have no physical units. Unless a situation supplies names, ordered trees label the available objects A, B, C, and so on; canonical selection trees label them 1, 2, 3, and so on.')
# Put the independent order/replacement reminder beside the five-draw introduction,
# where it fits; preserve the original paragraph intact.
a=s.index(r'\textbf{Two separate decisions.}'); b=s.index(r'\clearpage',a)
reminder=s[a:b].strip()
s=s[:a]+s[b:]
at=s.index(r'\textbf{Counting tree: seven draws extend')
at=s.rfind(r'\par\begin{minipage}',0,at)
prefix=s[:at]
last_break=re.search(r'\\clearpage\s*$',prefix)
if last_break:
    prefix=prefix[:last_break.start()]
s=prefix+reminder+'\n\n'+s[at:]
# Let reference conventions lead into the decision procedure instead of leaving
# a continuation-only page after the detailed notation table.
s=re.sub(r'\\clearpage\s*(?=\\subsection\*\{Choose the family)',r'\n',s)
s=s.replace('Sorting each multiset in the fixed order R, G, B gives exactly one path; repetitions such as RR stay valid.\n','')
# Sections retain intentional new pages. Within worked sections reserve enough
# room for a question and the first tree, then let the next problem use the page.
at=s.index(r'\section{General Worked Problems')
tail=s[at:]
tail=re.sub(r'\\clearpage\s*(?=\\subsection\{)',lambda m:r'\Needspace{12cm}'+'\n',tail)
tail=re.sub(r'\\clearpage\s*(?=\\subsubsection\*\{(?:AR|AD|AS|AM)[12]:)',lambda m:r'\Needspace{12cm}'+'\n',tail)
s=s[:at]+tail
for plural,singular in [('1 choices','1 choice'),('1 levels','1 level'),('1 bars','1 bar'),('{$1$} paths','{$1$} path')]:
    s=s.replace(plural,singular)
T.write_text(s,encoding='utf-8')
print(f'Applied local palette and {len(traces)} contribution traces; {len(s)} characters')
