from pathlib import Path
import re, math, json
from decimal import Decimal, ROUND_HALF_UP

root = Path(__file__).resolve().parents[2]
folder = root / 'book/grade11/term_2/1-practice_activities'
source = folder / 'G11_T2_L1_C4_practice.tex'
maps = folder / 'G11_T2_L1_C4_decision_maps.tex'
s = source.read_text(encoding='utf-8')
m = maps.read_text(encoding='utf-8')
(Path(__file__).parent / 'original.tex').write_text(s, encoding='utf-8')
(Path(__file__).parent / 'original_maps.tex').write_text(m, encoding='utf-8')

for context in ('Courier', 'Warehouse', 'Freight'):
    start = s.index('\\newcommand{\\' + context + 'TaskB}')
    end = s.index('\\newcommand{\\' + context + 'TaskC}', start)
    s = s[:start] + s[end:]
for i in range(1,4):
    start = s.index('\\clearpage\n\\subsubsection*{C4 -- Stage 2: Select eligible reports}\\label{sol:c4-' + str(i) + '-b}')
    end = s.index('\\clearpage\n\\subsubsection*{C4 -- Stage 3:', start)
    s = s[:start] + s[end:]
    s = s.replace('{4}/{sol:c4-' + str(i) + '-b}/{Stage 2: screen the reports.},\n', '')
for context in ('Courier', 'Warehouse', 'Freight'):
    s = s.replace('\\' + context + 'TaskB\n\\par\\medskip\n', '')
s = s[:s.index('\\newcommand{\\AdvancedOne}')]

# Reframe the second motivating example entirely around supplied n and sample SD.
start = s.index('If the \\HLPopulationSD{population}')
end = s.index('\\secInicio[][sec:introduction]', start)
s = s[:start] + r'''The study supplies $\HLObservationCount{n}=\HLObservationCount{100}$ pallets. It used a \HLSampleSD{sample} \HLSampleSD{SD} in an approximate normal interval; the \HLPopulationSD{population} \HLPopulationSD{SD} is unknown. First read the \HLMarginOfError{half-width}, then estimate the \HLSampleSD{sample} \HLSampleSD{SD}:
\[
\HLMarginOfError{E}=(\HLIntervalBounds{51.645}-\HLIntervalBounds{48.355})/2=\HLMarginOfError{1.645},\qquad
\HLSampleSD{s}\approx\frac{\HLMarginOfError{1.645}\sqrt{\HLObservationCount{100}}}{\HLCriticalValue{1.645}}=\HLSampleSD{10}.
\]
Both quantities are in USD per pallet. This estimates the sample SD used in the approximate construction; it does not identify the true population SD. The full width is $\HLIntervalWidth{W}=\HLIntervalBounds{51.645}-\HLIntervalBounds{48.355}=\HLIntervalWidth{3.29}$ USD per pallet.

\textbf{Task 2 extension.} Population SD $\HLPopulationSD{\sigma}$ describes population variability. Sample SD $\HLSampleSD{s}$ is calculated from sample data and estimates $\HLPopulationSD{\sigma}$. Only Task 2 uses $\HLSampleSD{s}$ as an approximation in the normal formula. A second independent study supplies $\HLObservationCount{n}=\HLObservationCount{400}$, $\HLConfidence{C}=\HLConfidence{90\%}$, $\HLCriticalValue{z^*}=\HLCriticalValue{1.645}$ and exact construction endpoints $[\HLIntervalBounds{48.76625},\HLIntervalBounds{51.23375}]$ USD per pallet. Its margin is $\HLMarginOfError{1.23375}$ USD, so $\HLSampleSD{s}\approx\HLMarginOfError{1.23375}\sqrt{\HLObservationCount{400}}/\HLCriticalValue{1.645}=\HLSampleSD{15}$ USD and $\HLIntervalWidth{W}=\HLIntervalWidth{2.4675}$ USD.

The second study has the larger estimated sample SD (\HLSampleSD{15} versus \HLSampleSD{10} USD); the first has the wider interval (\HLIntervalWidth{3.29} versus \HLIntervalWidth{2.4675} USD). Width depends on the supplied count and cutoff as well as sample variability.
\CfourIntroSample

''' + s[end:]

s = s.replace('Stages 1 and 2', 'Task 1').replace('Stage 3', 'Task 2').replace('Stage 1', 'Task 1')
s = s.replace('Known-SD reading: $\\HLPopulationSD{10}$ USD.', 'Population SD is unknown.')
s = s.replace('Approximate reading recovers', 'Approximate construction estimates')
s = s.replace('count factor or ratio', 'square-root count factor or ratio')
s = s.replace('inverse reports,', 'Task 2 reports,')
s = s.replace('Reports are independent; do not share unknowns or solve reports as simultaneous equations.', 'Each study is independent. All sample sizes are supplied.')
s = s.replace('In Task 2 reports,', 'In Task 2,')
start = s.index('\\HLSampleMean{\\bar x}=\\frac{\\HLIntervalBounds{L}+\\HLIntervalBounds{U}}{\\HLSampleMean{2}},')
end = s.index('\\end{enumerate}', start) + len('\\end{enumerate}')
s = s[:start] + r'''\HLMarginOfError{E}=\frac{\HLIntervalBounds{U}-\HLIntervalBounds{L}}{2},\qquad
\underbrace{\HLSampleSD{s}\approx\frac{\HLMarginOfError{E}\sqrt{\HLObservationCount{n}}}{\HLCriticalValue{z^*}}}_{\text{Task 2 only}}.
\]
\begin{enumerate}
\item \textbf{Read the supplied data.} Identify units, the supplied sample sizes and the comparison requested. Convert $\HLTailArea{\alpha}$ to $\HLConfidence{C}$ and use the stated cutoff.
\item \textbf{Task 1: choose the cheapest offered study.} For every offered combination, calculate the known-SD margin, interval, collection cost $\GTenHLSecond{a}\HLObservationCount{n}$, penalty $\GTenHLThird{b}(e^{\HLMarginOfError{E}/\HLMarginOfError{E_0}}-1)$ and total $\GTenHLValue{T}$. Compare unrounded totals; report the supplied $\HLObservationCount{n}$, confidence level and cost of the cheapest offer.
\item \textbf{Task 2: compare estimated sample variability and interval width.} Read $\HLMarginOfError{E}=(\HLIntervalBounds{U}-\HLIntervalBounds{L})/2$, estimate $\HLSampleSD{s}\approx\HLMarginOfError{E}\sqrt{\HLObservationCount{n}}/\HLCriticalValue{z^*}$ and calculate $\HLIntervalWidth{W}=\HLIntervalBounds{U}-\HLIntervalBounds{L}$. Identify the largest estimated sample SD and the widest interval separately. For rounded endpoints, describe the estimates' precision; use the supplied known-SD inputs for Task 1 costs.
\end{enumerate}''' + s[end:]
s = s.replace('\\CfourSymbolicInverse\n','').replace('\\CfourSymbolicRounded\n','')
s = s.replace('choose, screen and compare', 'choose and compare')
s = s.replace('Task 1 chooses the cheapest listed study. Stage 2 selects all reports meeting a context rule. Task 2 compares', 'Every problem has exactly two tasks. Task 1 chooses the cheapest offered study. Task 2 compares')
s = s.replace('Recover the \\CS{sample}', 'Estimate the \\CS{sample}')
s = s.replace('Recovered \\HLSampleSD{sample}', 'Estimated \\HLSampleSD{sample}')
s = s.replace('each recovered $\\HLSampleSD{s}$', 'each estimated $\\HLSampleSD{s}$')
s = s.replace('Choose the cheapest study', 'Choose the cheapest offered study').replace('choose the cheapest study', 'choose the cheapest offered study')
# Exact decimal half-up rounding of the retained freight row.
s = s.replace('\\HLMarginOfError{3.7012}', '\\HLMarginOfError{3.7013}').replace('\\HLIntervalBounds{116.2987}', '\\HLIntervalBounds{116.2988}')

# Keep only the two retained diagram families and their existing stable anchors.
decl = m[:m.index('\\newcommand')]
decl = re.sub(r'\\PPDeclareFamily\{c4inverse\}.*?(?=\\PPDeclareFamily)', '', decl, flags=re.S)
decl = decl[:decl.index('\\PPDeclareFamily{c4rounded}')]
blocks = re.split(r'(?=\\newcommand\{)', m[m.index('\\newcommand'):])
keep = ['CfourIntroCost','CfourIntroSample','CfourSymbolicCost','CfourSymbolicSample',
        'CfourCourierCost','CfourWarehouseCost','CfourFreightCost',
        'CfourCourierSample','CfourWarehouseSample','CfourFreightSample']
m = decl + ''.join(b for b in blocks if any(b.startswith('\\newcommand{\\'+name+'}') for name in keep))
m = m.replace('If eligibility is required, screen before selecting the least $\\GTenHLValue{T}$.', 'All sample sizes are supplied; select only among the offered combinations.')
m = m.replace('Recover the \\HLSampleSD{sample}', 'Estimate the \\HLSampleSD{sample}')
m = m.replace('Recovered \\HLSampleSD{sample}', 'Estimated \\HLSampleSD{sample}')
m = m.replace('Recover \\HLSampleSD{sample}', 'Estimate \\HLSampleSD{sample}')
m = m.replace('sample-SD} recovery', 'sample-SD} estimation')
m = m.replace('alternative reading of example 2', 'introductory example 2')
m = m.replace('Alternative approximate construction:', 'First approximate study:')
m = m.replace('\\HLIntervalBounds{116.2987}', '\\HLIntervalBounds{116.2988}')
# Extend the existing introductory sample map's result cards to compare both studies.
m = m.replace('Estimated \\HLSampleSD{sample} \\HLSampleSD{spread}: \\HLSampleSD{10} USD per pallet. It estimates \\HLPopulationSD{population} \\HLPopulationSD{variability}.',
 r'Second study: $\HLObservationCount{n}=\HLObservationCount{400}$; $\HLCriticalValue{z^*}=\HLCriticalValue{1.645}$.\\$\HLMarginOfError{E}=(\HLIntervalBounds{51.23375}-\HLIntervalBounds{48.76625})/2=\HLMarginOfError{1.23375}$.\\$\HLSampleSD{s}\approx\HLMarginOfError{1.23375}\sqrt{\HLObservationCount{400}}/\HLCriticalValue{1.645}=\HLSampleSD{15}$.\\Largest estimated sample SD: second study, 15 USD per pallet.')
m = m.replace('\\HLIntervalWidth{Interval} \\HLIntervalWidth{width}: \\HLIntervalWidth{3.29} USD per pallet. It also depends on $\\HLObservationCount{n}$ and $\\HLCriticalValue{z^*}$.',
 r'Second study: $\HLIntervalWidth{W}=\HLIntervalBounds{51.23375}-\HLIntervalBounds{48.76625}=\HLIntervalWidth{2.4675}$.\\Widest interval: first study, $\HLIntervalWidth{3.29}$ USD per pallet.\\More observations can offset larger sample variability.')

roles = dict(n='HLObservationCount', mean='HLSampleMean', sigma='HLPopulationSD', s='HLSampleSD', C='HLConfidence', z='HLCriticalValue', E='HLMarginOfError', bound='HLIntervalBounds', W='HLIntervalWidth', a='GTenHLSecond', P='GTenHLThird', T='GTenHLValue')
def h(role, value): return '\\' + roles[role] + '{' + str(value) + '}'
def num(v, places=4):
    d = Decimal(str(v)).quantize(Decimal(10)**-places, rounding=ROUND_HALF_UP)
    return f'{d:.{places}f}'.rstrip('0').rstrip('.') if places != 2 else f'{d:,.2f}'.replace(',',r'\,')
def table(headers, rows, spec):
    return '\\begin{center}\n\\begin{tabular}{@{}'+spec+'@{}}\\toprule\n'+' & '.join(headers)+r'\\\midrule'+'\n'+'\n'.join(' & '.join(row)+r'\\' for row in rows)+'\n\\bottomrule\\end{tabular}\n\\end{center}\n'
def costrows(offers, sigma, a, b, e0):
    return [dict(id=i+1,n=n,mean=mean,C=C,z=z,E=(E:=z*sigma/math.sqrt(n)),L=mean-E,U=mean+E,A=a*n,P=(P:=b*math.expm1(E/e0)),T=a*n+P) for i,(n,mean,C,z) in enumerate(offers)]
adv1 = costrows([(n,mean,C,z) for C,z in [('95',1.96),('99',2.576)] for n,mean in [(64,72),(144,74),(196,75),(256,73)]],12,2,250,2)
adv2 = costrows([(60,410,'95',1.96),(64,410,'95',1.96),(100,410,'99',2.576)],80,4000,400000,10)
sample1=[('A',64,'95',1.96,69.06,74.94),('B',144,'95',1.96,72.04,75.96),('C',196,'90',1.645,73.32,76.68),('D',256,'99',2.576,71.53,74.47)]
sample2=[('A',60,'95',1.96,390,430),('B',64,'95',1.96,391,429),('C',400,'99',2.576,397,423)]
def sample_prompt(data, unit, rounded=False):
    text = r'\textbf{Task 2 -- Compare estimated sample variability and interval width.} These independent studies use sample SD in approximate normal constructions; population SD is unknown. '
    text += ('Each endpoint was rounded to the nearest whole thousand COP. Use the displayed endpoints for nominal estimates, and assess whether the two winning study IDs remain secure within endpoint rounding error. ' if rounded else 'Endpoints are exact relative to the supplied construction cutoffs. ')
    text += r'Calculate $\CE{E}=(\CB{U}-\CB{L})/2$, $\CS{s}\approx\CE{E}\sqrt{\CN{n}}/\CZ{z^*}$ and $\CW{W}=\CB{U}-\CB{L}$. Identify separately the largest estimated sample SD and the widest interval; explain why they can differ. All endpoints, margins, SDs and widths are in '+unit+'.\n'
    return text+table(['Study',r'$\CN{n}$',r'$\CC{C}$',r'$\CZ{z^*}$','Approximate interval'],[[ID,'$\\CN{'+str(n)+'}$','$\\CC{'+C+r'\%}$','$\\CZ{'+str(z)+'}$','$[\\CB{'+str(L)+'},\\CB{'+str(U)+'}]$'] for ID,n,C,z,L,U in data],'crrrl')
prompt1 = r'''\textbf{Task 1 -- Choose the cheapest offered study.} A warehouse procurement team is offered handling-charge studies with the following supplied counts and sample means. For each row, both $\CC{C}=\CC{95\%}$ ($\CZ{z^*}=\CZ{1.96}$) and $\CC{C}=\CC{99\%}$ ($\CZ{z^*}=\CZ{2.576}$) are offered, giving eight combinations. Known $\CP{\sigma}=\CP{12}$ USD per pallet applies to all offers. Use $\CK{a}=\CK{2}$ USD per observation, $\CJ{b}=\CJ{250}$ USD and $\CE{E_0}=\CE{2}$ USD per pallet.
'''+table(['Offer group',r'$\CN{n}$',r'$\CM{\bar x}$ (USD per pallet)'],[[ID,'$\\CN{'+str(n)+'}$','$\\CM{'+str(mean)+'}$'] for ID,n,mean in [('A',64,72),('B',144,74),('C',196,75),('D',256,73)]],'crr')+r'''For all eight combinations calculate $\CE{E}$, $[\CB{L},\CB{U}]$, collection cost $\CK{a}\CN{n}$, penalty $\CJ{b}(e^{\CE{E}/\CE{E_0}}-1)$ and total $\CT{T}$. Choose the cheapest offered combination, reporting its supplied count, confidence level and cost. Explain the confidence--cost tradeoff at fixed $\CN{n}$ and why different sample means do not alter this cost model.
'''
prompt2 = r'''\textbf{Task 1 -- Choose the cheapest offered study.} A courier cooperative receives three distinct offers. All counts are supplied and final: A uses $\CN{n}=\CN{60}$ at $\CC{C}=\CC{95\%}$, $\CZ{z^*}=\CZ{1.96}$; B uses $\CN{n}=\CN{64}$ at the same level and cutoff; C uses $\CN{n}=\CN{100}$ at $\CC{C}=\CC{99\%}$, $\CZ{z^*}=\CZ{2.576}$. All have $\CM{\bar x}=\CM{410}$ and known $\CP{\sigma}=\CP{80}$ thousand COP per courier. Use $\CK{a}=\CK{4{,}000}$ COP per observation, $\CJ{b}=\CJ{400{,}000}$ COP and $\CE{E_0}=\CE{10}$ thousand COP per courier.

Calculate the construction margin, interval, collection cost, uncertainty penalty and total cost for every offer. Choose the cheapest offered study and report its count, confidence level and cost. Also display each interval rounded to the nearest whole thousand COP. Explain why equal rounded intervals can accompany different construction margins and costs. Use unrounded construction margins in the cost model.
'''
prompts=[(prompt1,sample_prompt(sample1,'USD per pallet')),(prompt2,sample_prompt(sample2,'thousand COP per courier',True))]
for i,(a,b) in enumerate(prompts,1):
    s += '\\newcommand{\\Advanced'+str(i)+'TaskA}{%\n'+a+'}\n\\newcommand{\\Advanced'+str(i)+'TaskB}{%\n'+b+'}\n'

s += r'''\clearpage
\section{Advanced Problems}\label{sec:advanced}
\SectionProblemsTableOfContents{
\SectionProblemLink{prob:c4-advanced-1}{Warehouse offers and confidence tradeoffs (C4)}\\
\SectionProblemLink{prob:c4-advanced-2}{Courier offers and rounded endpoints (C4)}}
\par\vspace{5mm}
Both problems use the same two tasks. The first coordinates confidence levels and costs; the second distinguishes construction precision from displayed endpoint precision. Every sample size is supplied.
'''

def cost_solution(rows,sigma,a,b,e0,currency,unit):
    first=rows[0]; winner=min(rows,key=lambda x:x['T'])
    text=r'\textbf{Worked solution.} Use known population SD for every offer. Calculate $\HLMarginOfError{E}=\HLCriticalValue{z^*}\HLPopulationSD{\sigma}/\sqrt{\HLObservationCount{n}}$ and $[\HLIntervalBounds{L},\HLIntervalBounds{U}]=[\HLSampleMean{\bar x}-\HLMarginOfError{E},\HLSampleMean{\bar x}+\HLMarginOfError{E}]$. The mean changes the center, while the count and cutoff determine precision for fixed population SD.'+'\n'
    text+=r'For row 1, $'+h('E','E')+'='+h('z',first['z'])+'('+h('sigma',sigma)+')/\\sqrt{'+h('n',first['n'])+'}\\approx'+h('E',num(first['E']))+'$ '+unit+'.\n'
    text+=r'\textbf{Part A: construction intervals} ('+unit+'). Row IDs match Part B.\n'
    text+=table(['ID','$'+h('n','n')+'$','$'+h('C','C')+'$','$'+h('E','E')+'$','$['+h('bound','L')+','+h('bound','U')+']$'],[[str(r['id']),'$'+h('n',r['n'])+'$','$'+h('C',r['C']+r'\%')+'$','$'+h('E',num(r['E']))+'$','$['+h('bound',num(r['L']))+','+h('bound',num(r['U']))+']$'] for r in rows],'crrrl')
    text+=r'\clearpage\textbf{Part B: monetary costs} ('+currency+'). Use the same row IDs.\n'
    text+='$'+h('a','a')+h('n','n')+'='+h('a',a)+'('+h('n',first['n'])+')='+h('a',num(first['A'],2))+'$; $'+h('P','P')+'='+h('P',b)+'(e^{'+h('E',num(first['E'],8))+'/'+h('E',e0)+'}-1)\\approx'+h('P',num(first['P'],2))+'$ '+currency+'. The displayed exponent is illustrative; retain the unrounded margin for evaluation.\n'
    text+=table(['ID',h('a','Collection')+' $'+h('a','an')+'$',h('P','Penalty')+' $'+h('P','P')+'$',h('T','Total')+' $'+h('T','T')+'$'],[[str(r['id']),h('a',num(r['A'],2)),h('P',num(r['P'],2)),h('T',num(r['T'],2))] for r in rows],'crrr')
    text+='The cheapest offered combination is row '+str(winner['id'])+': $'+h('n','n')+'='+h('n',winner['n'])+'$, $'+h('C','C')+'='+h('C',winner['C']+r'\%')+'$, with total cost '+h('T',num(winner['T'],2))+' '+currency+'. Decisions use unrounded totals. More observations increase collection cost while reducing the margin and penalty.\n'
    return text

def sample_solution(data,unit,rounded):
    text=r'\textbf{Worked solution.} Read each half-width, estimate the sample SD with the supplied count and cutoff, and compare full widths separately. These estimates describe the approximate sample-SD constructions, not true population SD.'+'\n'
    vals=[dict(ID=ID,n=n,z=z,L=L,U=U,E=(E:=(U-L)/2),s=E*math.sqrt(n)/z,W=U-L) for ID,n,C,z,L,U in data]
    text+=table(['Study','$'+h('E','E')+'$', 'Estimated $'+h('s','s')+'$', '$'+h('W','W')+'$'],[[r['ID'],'$'+h('E',num(r['E']))+'$','$'+h('E',num(r['E']))+r'\sqrt{'+h('n',r['n'])+'}/'+h('z',r['z'])+r'\approx'+h('s',num(r['s']))+'$',h('W',num(r['W']))] for r in vals],'crcr')
    sr=max(vals,key=lambda r:r['s']); wr=max(vals,key=lambda r:r['W'])
    text+='All results are in '+unit+'. The largest estimated sample SD is study '+sr['ID']+', approximately '+h('s',num(sr['s']))+' '+unit+'. The widest interval is study '+wr['ID']+', '+h('W',num(wr['W']))+' '+unit+'.\n'
    text+=r'Width is $\HLIntervalWidth{W}=2\HLCriticalValue{z^*}\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$. A larger supplied count can outweigh a larger sample SD; changing confidence changes the cutoff. These are separate comparisons.'+'\n'
    if rounded:
        text+=r'''\textbf{Endpoint rounding.} The nominal values above use the displayed endpoints. Each true construction endpoint is within $\HLIntervalBounds{0.5}$ thousand COP of its displayed value. Therefore the construction margin is within $\HLMarginOfError{0.5}$ of the displayed half-width, and the construction width is within $\HLIntervalWidth{1}$ of the displayed width. Conservative bounds are:
'''
        text+=table(['Study','Margin bounds','Estimated SD bounds','Width bounds'],[[r['ID'],'$['+h('E',num(r['E']-.5))+','+h('E',num(r['E']+.5))+']$','$['+h('s',num((r['E']-.5)*math.sqrt(r['n'])/r['z']))+','+h('s',num((r['E']+.5)*math.sqrt(r['n'])/r['z']))+']$','$['+h('W',num(r['W']-1))+','+h('W',num(r['W']+1))+']$'] for r in vals],'clll')
        text+=r'''The SD ranges preserve C as the largest: even its lower bound exceeds both other upper bounds. A has the widest displayed interval; its construction width cannot be smaller than B's under these bounds, with at most a boundary tie from conservative rounding bounds. The exact construction widths cannot be read from whole-number endpoints. No extra precision is claimed for the nominal estimates.
'''
    return text,vals

def compact_map(name,family,title,inputs,calculations,results):
    return '\\newcommand{\\'+name+'}{%\n\\par\\noindent\\begin{minipage}{\\linewidth}\\phantomsection\\label{map:'+name+'}\n\\textbf{'+title+'}\\par\nArrows carry supplied data into the calculations and then their separate decision results.\n\\begin{PracticeMap}[mode=compact]{'+family+'}\n\\PPRow{\\PPCard{inputs}{'+inputs+'}}\n\\PPRow{\\PPCard{calculations}{'+calculations+'}}\n\\PPRow{\\PPCard{results}{'+results+'}}\n\\PPConnect{inputs}{calculations}{}\n\\PPConnect{calculations}{results}{}\n\\end{PracticeMap}\\end{minipage}\\par\\addvspace{3mm}}\n'

for i,rows,sigma,a,b,e0,currency,unit,data in [(1,adv1,12,2,250,2,'USD','USD per pallet',sample1),(2,adv2,80,4000,400000,10,'COP','thousand COP per courier',sample2)]:
    title=['Warehouse offers and confidence tradeoffs','Courier offers and rounded endpoints'][i-1]
    prob='prob:c4-advanced-'+str(i); sol='sol:c4-advanced-'+str(i)
    s+='\\clearpage\n\\subsection{'+title+'}\\label{'+prob+'}\n\\QuestionsTasks[sec:advanced]{{4}/{'+sol+'}/{Task 1: choose the cheapest offered study.},\n{4}/{'+sol+'-b}/{Task 2: compare estimated sample SD and width.}}\n\\Advanced'+str(i)+'TaskA\n\\par\\medskip\n\\Advanced'+str(i)+'TaskB\n'
    s+='\\clearpage\n\\subsubsection*{C4 -- Task 1: Choose the cheapest offered study}\\label{'+sol+'}\n\\textbf{Problem statement with concept highlights.}\n{\\CfourGuidancetrue\\Advanced'+str(i)+'TaskA}\n'+cost_solution(rows,sigma,a,b,e0,currency,unit)
    if i==1:
        s+='At each supplied count, 99\\% uses a larger cutoff than 95\\%, increasing the margin and penalty while leaving collection cost unchanged. The different sample means shift interval centers but do not enter this cost model.\n'
    else:
        s+=table(['Offer','Rounded interval ('+unit+')'],[[ID,'$['+h('bound',round(r['L']))+','+h('bound',round(r['U']))+']$'] for ID,r in zip('ABC',rows)],'cl')
        s+='A and B both display $['+h('bound',390)+','+h('bound',430)+']$, although their known-SD construction margins and collection costs differ. The cost table uses the supplied counts and full-precision margins, so the rounded display does not change the choice.\n'
    name='CfourAdvanced'+str(i)+'Cost'
    s+='\\'+name+'\n\\secInicio['+prob+'][sec:advanced]\n'
    winner=min(rows,key=lambda r:r['T'])
    inp=r'\textbf{Supplied offers.} '+('; '.join('$'+h('n',r['n'])+'$, '+h('C',r['C']+r'\%') for r in rows))+r'.\\Known $'+h('sigma','\sigma')+'='+h('sigma',sigma)+'$ '+unit+r'.\\$'+h('a','a')+'='+h('a',a)+'$ '+currency+'/observation; $'+h('P','b')+'='+h('P',b)+'$ '+currency+'; $'+h('E','E_0')+'='+h('E',e0)+'$ '+unit+'.'
    calc=r'\textbf{Winning offer calculation.} $'+h('E','E')+'='+h('z',winner['z'])+'('+h('sigma',sigma)+')/\\sqrt{'+h('n',winner['n'])+'}='+h('E',num(winner['E']))+'$ '+unit+r'.\\Interval $['+h('bound',num(winner['L']))+','+h('bound',num(winner['U']))+']$ '+unit+r'.\\$'+h('a','an')+'='+h('a',num(winner['A'],2))+'$; $'+h('P','P')+'='+h('P',b)+'(e^{'+h('E',num(winner['E']))+'/'+h('E',e0)+'}-1)\\approx'+h('P',num(winner['P'],2))+'$ '+currency+'.'
    result='Compare all '+str(len(rows))+' unrounded totals. Choose $'+h('n','n')+'='+h('n',winner['n'])+'$ at '+h('C',winner['C']+r'\%')+': $'+h('T','T')+'\\approx'+h('T',num(winner['T'],2))+'$ '+currency+'.'
    m+=compact_map(name,'c4cost','Advanced '+str(i)+': offered-study cost summary',inp,calc,result)
    s+='\\clearpage\n\\subsubsection*{C4 -- Task 2: Compare sample SD and interval width}\\label{'+sol+'-b}\n\\textbf{Problem statement with concept highlights.}\n{\\CfourGuidancetrue\\Advanced'+str(i)+'TaskB}\n'
    solution,vals=sample_solution(data,unit,i==2); s+=solution
    name='CfourAdvanced'+str(i)+'Sample'
    s+='\\'+name+'\n\\secInicio['+prob+'][sec:advanced]\n'
    inp='Independent approximate studies; population SD unknown.\\\\'+r' $'+h('n','n')+'=('+','.join(h('n',r['n']) for r in vals)+')$; $'+h('z','z^*')+'=('+','.join(h('z',r['z']) for r in vals)+')$ in study order.\\\\'+('Endpoints rounded to whole thousand COP.' if i==2 else 'Exact construction endpoints in USD per pallet.')
    calc=r'$\HLMarginOfError{E}=(\HLIntervalBounds{U}-\HLIntervalBounds{L})/2$, $\HLSampleSD{s}\approx\HLMarginOfError{E}\sqrt{\HLObservationCount{n}}/\HLCriticalValue{z^*}$, $\HLIntervalWidth{W}=2\HLMarginOfError{E}$.\\'
    calc+='\\\\'.join(r['ID']+': $'+h('E','E')+'='+h('E',num(r['E']))+'$, $'+h('s','s')+'\\approx'+h('s',num(r['s']))+'$, $'+h('W','W')+'='+h('W',num(r['W']))+'$' for r in vals)+r'.\\All values in '+unit+'.'
    sr=max(vals,key=lambda r:r['s']);wr=max(vals,key=lambda r:r['W'])
    result='Largest estimated sample SD: '+sr['ID']+', '+h('s',num(sr['s']))+' '+unit+r'.\\Widest displayed interval: '+wr['ID']+', '+h('W',num(wr['W']))+' '+unit+'.'
    if i==2: result+=r'\\Rounding gives conservative width bounds A: $[39,41]$, B: $[37,39]$, C: $[25,27]$. C remains largest in estimated sample SD; construction widths allow at most an A/B boundary tie.'
    m+=compact_map(name,'c4sample','Advanced '+str(i)+': sample variability and width summary',inp,calc,result)
s+='\\end{document}\n'
source.write_text(s,encoding='utf-8')
maps.write_text(m,encoding='utf-8')
(Path(__file__).parent/'calculations.json').write_text(json.dumps({'advanced1':adv1,'advanced2':adv2,'sample1':sample1,'sample2':sample2},indent=2),encoding='utf-8')
print('Revised practice and local decision maps; neutral procedure library unchanged.')
