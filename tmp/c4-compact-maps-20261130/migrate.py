"""One-document migration; saved original is the authoritative content input."""
from pathlib import Path
import re, json

root = Path(__file__).resolve().parents[2]
work = Path(__file__).resolve().parent
dest = root / 'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex'
original = (work / 'original.tex').read_text(encoding='utf-8')
text = original.replace(r'\input{practice_procedure_diagrams.tex}', r'\input{G10_T2_L1_C4_procedure_diagrams.tex}')
asset = root / '.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex'
dest.with_name('G10_T2_L1_C4_procedure_diagrams.tex').write_bytes(asset.read_bytes())

def arg(s, p):
    while s[p].isspace(): p += 1
    assert s[p] == '{', s[p:p+80]
    start = p = p + 1
    depth = 1
    while depth:
        if s[p] == '{' and s[p-1] != '\\': depth += 1
        if s[p] == '}' and s[p-1] != '\\': depth -= 1
        p += 1
    return s[start:p-1], p

inventory = []
pattern = re.compile(r'\\begin\{PracticeProcedure\}\[([^\]]+)\]\{([^}]+)\}\{(\d+)\}(.*?)\\end\{PracticeProcedure\}', re.S)

def convert(m):
    options, family, n, body = m.groups()
    n = int(n)
    mode = 'detailed' if 'detailed' in options else 'compact'
    if original.find(m.group()) in range(original.index(r'\label{diag:c4-symbolic}'), original.index(r'\section{General Worked Problems}')):
        mode = 'symbolic'
    cells = {}
    stages = []
    edges = []
    for c in re.finditer(r'\\(PPCell|PPShared|PPConnect)\b', body):
        name = c[1]; p = c.end(); args = []
        for _ in range(2 if name == 'PPShared' else 3):
            a,p = arg(body,p); args.append(a)
        if name == 'PPConnect': edges.append(args); continue
        stage = args[0]
        if stage not in stages: stages.append(stage)
        case, content = ('shared',args[1]) if name == 'PPShared' else args[1:]
        cells[stage,case] = content
    # Preserve family order even where original source interleaves case cells.
    order = {'c4-model':['conditions','count'], 'c4-map':['mass','money'],
             'c4-distribution':['support','cdf'], 'c4-event':['request','integer','probability'],
             'c4-expectation-start':['initial','formula'], 'c4-expectation-end':['zero','graph']}[family]
    def card(stage,case,fit=False):
        content = cells[stage,case]
        # The old narrow shared column forced needless formula/number breaks.
        if case == 'shared' and stage == 'mass':
            content = re.sub(r'(\\binom\{\d+\}k)\$\\\\\$', r'\1', content)
            content = content.replace('numerators:\\\\$', 'numerators: $')
            content = re.sub(r'(\$[\d,]+)\$\\\\\$([\d,]+\$)', r'\1,\2', content)
        return '\\PPStageCard' + ('[width=fit]' if fit else '') + '{'+stage+'}{'+stage+'-'+case+'}{'+content+'}'
    rows = []
    def row(items): rows.append('\\PPRow{\n  '+'\n  '.join(items)+'\n}')
    sideways = False
    if family in ('c4-model','c4-distribution') and n == 1:
        # One chain can be short and horizontal; no empty full-width bands.
        row([card(st,'1') for st in order]); sideways = True
    elif family == 'c4-event' and n >= 3:
        # A count request is a separate procedure from the monetary cases.
        row([card(st,'1') for st in order])
        for st in order: row([card(st,str(i)) for i in range(2,n+1)])
    else:
        for st in order:
            cases = ['shared'] if (st,'shared') in cells else [str(i) for i in range(1,n+1)]
            row([card(st,c, len(cases)==1) for c in cases])
    edge_tex = []
    for a,b,label in edges:
        lateral = sideways or (family == 'c4-event' and n >= 3 and a.endswith('-1'))
        opts = '[ppd/from anchor=east,ppd/to anchor=west]' if lateral else ''
        edge_tex.append('\\PPConnect'+opts+'{'+a+'}{'+b+'}{'+label+'}')
    inventory.append({'family':family,'mode':mode,'cases':n,'cells':len(cells),'edges':edges})
    return '\\begin{PracticeMap}[mode='+mode+',column gap=6mm]{'+family+'}\n'+'\n'.join(rows+edge_tex)+'\n\\end{PracticeMap}'

text = pattern.sub(convert,text)
# The old millimetre budgets represented fixed bands, not current natural cards.
text = re.sub(r'\\Needspace\{\d+mm\}\n', '', text)
text = text.replace('Read rectangles from left to right:', 'Read each card map downward, with parallel alternatives side by side:')
text = text.replace('The one-lane model', 'The model chain')
text = text.replace('In the monetary panels,\nlane $i$ is alternative $i$ throughout;', 'In the monetary maps,\ncolumn $i$ is alternative $i$ throughout;')
text = text.replace('Each left cell lists', 'Each upper card lists')
text = text.replace('The first lane is the requested count event; each following lane is one monetary loss.',
                    'The top chain is the requested count event; the parallel columns below are monetary losses.')
text = text.replace('retain each lane', 'retain each alternative')
text = text.replace('parallel lanes reuse the shared count.', 'parallel cases reuse the shared count.')
text = text.replace('An additional alternative adds a lane,', 'An additional alternative adds a column,')

# Join the formerly compulsory expectation panels into one mathematical map.
# Keep explanations before the map, avoiding an overlong title + boxed object.
join = re.compile(r'(\\begin\{PracticeMap\}\[([^\]]+)\]\{c4-expectation-start\})((?:(?!\\end\{PracticeMap\}).)*)\\end\{PracticeMap\}\n\\clearpage\n\\phantomsection\\textbf\{Panel 2 of 2: continues from the expectation formulas \(USD\)\}\\par\nUse the same formula and lane from Panel 1; check each line against its own zero line\. \n\\begin\{PracticeMap\}\[[^\]]+\]\{c4-expectation-end\}((?:(?!\\end\{PracticeMap\}).)*)\\end\{PracticeMap\}',re.S)
def joined(m):
    return '\\begin{PracticeMap}['+m[2]+']{c4-expectation}'+m[3]+m[4]+'\n'+ '\n'.join(
        '\\PPConnect{formula-'+str(i)+'}{zero-'+str(i)+'}{}' for i in range(1,4) if '{formula-'+str(i)+'}' in m[3]
    )+'\n\\end{PracticeMap}'
text, joins = join.subn(joined,text)
text = text.replace('The expectation family has four stages, split into two linked panels to retain readable mathematics.',
                    'The expectation map keeps four recognizable stages in aligned alternative columns.')
text = text.replace('Keep lane $i$ for $Y_i$ in both panels.', 'Keep column $i$ for $Y_i$ throughout the map.')
text = text.replace('Panel 2 continues from that formula:', 'The next row continues from that formula:')
text = text.replace('across both panels.', 'throughout the map.')
text = text.replace('retain the alternative lanes', 'retain the alternative columns')
text = text.replace(r'\textbf{Panel 1 of 2: continues with Own zero and strict signs.} ', '')
text = text.replace('zero and graph panels', 'zero and graph maps')
text = text.replace('monetary panels', 'monetary maps')
text = text.replace('Monetary distributions: retain each lane', 'Monetary distributions: retain each alternative')
text = text.replace('Strict-loss event lanes', 'Strict-loss event cases')
text = text.replace('monetary lanes', 'monetary cases')
# Keep the shared initial count mean in the map rather than on a prior page.
text = re.sub(r'Shared initial count mean: (.*?)\n(\\clearpage\n)?(\\begin\{PracticeMap\}\[[^\]]+\]\{c4-expectation\})',
              lambda m: (m[2] or '') + m[3] +
              '\n\\PPRow{\\PPCard[width=fit]{mean}{Shared initial count mean: '+m[1]+'}}',text)
text = re.sub(r'(\\begin\{PracticeMap\}\[[^\]]+\]\{c4-expectation\})(.*?)(\\end\{PracticeMap\})',
              lambda m: m[1]+m[2]+'\n'+'\n'.join('\\PPConnect{mean}{initial-'+str(i)+'}{}' for i in range(1,4) if '{initial-'+str(i)+'}' in m[2])+ '\n'+m[3],text,flags=re.S)

# The symbolic explanation's graph instruction precedes the complete family map.
symbolic_start=text.index('\\phantomsection\\textbf{Expectation family, Panel 1')
symbolic_end=text.index('% END C4 PROCEDURE DIAGRAMS',text.index('\\begin{PracticeMap}[mode=symbolic,column gap=6mm]{c4-expectation-end}',symbolic_start))
chunk=text[symbolic_start:symbolic_end]
maps=re.findall(r'\\begin\{PracticeMap\}\[[^\]]+\]\{c4-expectation-(?:start|end)\}(.*?)\\end\{PracticeMap\}',chunk,re.S)
assert len(maps)==2
instruction=re.search(r'\\item For each alternative draw.*?check\.',chunk,re.S)[0]
tail=chunk[chunk.rfind('\\end{PracticeMap}')+len('\\end{PracticeMap}'):]
symbolic_replacement=(instruction+'\n\\textbf{Expectation family: initial average, formula, own zero and graph checks}\\par\n'
    +'\\begin{PracticeMap}[mode=symbolic,column gap=6mm]{c4-expectation}\n'+maps[0]
    +'\n\\PPWide{sign-rule}{For each $i$: $\\mathbb E[Y_i]=a_i+b_i np$. Choose the case using the sign of $b_i$.\\\\Columns below are sign cases for any alternative.}\n'+maps[1]
    +'\n\\PPConnect{sign-rule}{zero-1}{}\n\\PPConnect{sign-rule}{zero-2}{}\n\\end{PracticeMap}'+tail)
text=text[:symbolic_start]+symbolic_replacement+text[symbolic_end:]

# Expose the count-to-masses dependency in one map, retaining family headings.
text=text.replace('% Value-independent family declarations; the expectation family uses linked panels.',
                  '% Value-independent family declarations; placement follows each dependency map.')
text=text.replace('\\PPDeclareFamily{c4-map}{%',
                  '\\PPDeclareFamily{c4-model-map}{%\n  \\PPStage{conditions}{Binomial conditions}%\n  \\PPStage{count}{Indicators and count}%\n  \\PPStage{mass}{Count masses}%\n  \\PPStage{money}{Monetary transformations}}\n\\PPDeclareFamily{c4-map}{%')
model_join=re.compile(r'\\begin\{PracticeMap\}\[([^\]]+)\]\{c4-model\}((?:(?!\\end\{PracticeMap\}).)*)\\end\{PracticeMap\}\n\\par\\medskip\n\\phantomsection\\textbf\{Count masses to monetary transformations\}\\par\n\\begin\{PracticeMap\}\[[^\]]+\]\{c4-map\}((?:(?!\\end\{PracticeMap\}).)*)\\end\{PracticeMap\}',re.S)
text,model_joins=model_join.subn(lambda m:'\\begin{PracticeMap}['+m[1]+']{c4-model-map}'+m[2]+m[3]+'\n\\PPConnect{count-1}{mass-shared}{}\n\\end{PracticeMap}',text)

# Symbolic steps are separate reusable objects; keep each heading with its map.
symbolic_begin=text.index('\\clearpage\\subsection{Reusable practice procedure}')
symbolic_stop=text.index('\\clearpage\\section{General Worked Problems}')
symbolic=text[symbolic_begin:symbolic_stop]
for start in ('\\item Derive $Y_i=', '\\item Derive each monetary distribution', '\\item Substitute $p_0$'):
    symbolic=symbolic.replace(start,'\\clearpage\n'+start)
symbolic=symbolic.replace('\\textbf{Task 2 --- Individual expected values.}', '\\clearpage\n\\textbf{Task 2 --- Individual expected values.}')
symbolic=symbolic.replace('\\par\\medskip\n\\phantomsection\\textbf{Strict-loss', '\\par\\medskip\n\\Needspace{120mm}\n\\phantomsection\\textbf{Strict-loss')
text=text[:symbolic_begin]+symbolic+text[symbolic_stop:]
# Keep each detailed explanation together on the page before its full map.
for label in ('art','internet'):
    start = text.index(r'\phantomsection\label{diag:c4-'+label+'-decision}')
    map_start = text.index(r'\begin{PracticeMap}',start)
    # Retain the original break before the explanation; the map is unbreakable.
    prefix = text[:start]
    text = prefix + text[start:map_start] + '\\clearpage\n\\textbf{Expectation and individual break-even map}\\par\n' + text[map_start:]

dest.write_text(text,encoding='utf-8',newline='\n')
(work/'inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
print('Converted',len(inventory),'diagrams;',joins,'worked expectation pairs and',model_joins,'model/mass pairs joined.')
