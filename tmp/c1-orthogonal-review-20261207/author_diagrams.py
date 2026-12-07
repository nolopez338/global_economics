"""Task-specific C1 map content and integration; not a reusable validator."""
from pathlib import Path
import shutil
import json

root = Path(__file__).resolve().parents[2]
work = Path(__file__).resolve().parent
dest = root / 'book/grade11/term_2/1-practice_activities'
support = dest / 'c1_support'
support.mkdir(exist_ok=True)
shutil.copy2(root / '.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex', support / 'practice_procedure_diagrams.tex')
original = (work / 'original.tex').read_text(encoding='utf-8-sig')
source = original.replace(r'\usepackage{needspace}', r'\input{c1_support/practice_procedure_diagrams.tex}'+'\n'+r'\input{G11_T2_L1_C1_procedure_diagrams.tex}'+'\n'+r'\usepackage{needspace}', 1)

definitions = [r'''% C1-only procedure maps. Shared preambles and neighboring deployments unchanged.
% Native cardinal ports and midpoint corridors come from the private v2.1 copy.
\PPDeclareFamily{cOneMatch}{
  \PPStage{scope}{Define the group}
  \PPStage{parameter}{Name the population parameters}
  \PPStage{statistic}{Read or calculate the sample statistics}}
\PPDeclareFamily{cOneCompare}{
  \PPStage{scope}{Check scope and measures}
  \PPStage{cases}{Identify the two cases}
  \PPStage{difference}{Compare the summaries}
  \PPStage{boundary}{Interpret the comparison}}
% Keep a title and its unbreakable map together at ordinary document size.
\NewDocumentEnvironment{COneSummary}{m m}{%
  \par\addvspace{6pt}\noindent\begin{minipage}{\linewidth}
  \phantomsection\label{#1}\textbf{#2}\par
}{\end{minipage}\par\nobreak\addvspace{4pt}\nobreak}
% Each lane preserves its own dependency. The final note explains pairing;
% no causal or exact-equality arrow is drawn from a sample to its population.
\NewDocumentCommand{\COneMatchMap}{O{compact} m m m m m}{%
  \begin{PracticeMap}[mode=#1]{cOneMatch}
    \PPRow{\PPStageCard{scope}{population}{#2}
           \PPStageCard{scope}{sample}{#3}}
    \PPRow[gap=2mm]{\PPStageCard{parameter}{parameters}{#4}
           \PPStageCard{statistic}{statistics}{#5}}
    \PPNote{interpretation}{#6}
    \PPConnect{population}{parameters}{}
    \PPConnect{sample}{statistics}{}
  \end{PracticeMap}}
% Two case cards genuinely supply a combined difference. Distinct north ports
% on the wide result avoid crossings, a false shared trunk, and border travel.
\NewDocumentCommand{\COneCompareMap}{O{compact} m m m m m}{%
  \begin{PracticeMap}[mode=#1]{cOneCompare}
    \PPRow[gap=2mm]{\PPLabel{scope}{\textbf{Check scope and measures.} #2}}
    \PPRow{\PPStageCard{cases}{first}{#3}
           \PPStageCard{cases}{second}{#4}}
    \PPRow[gap=2mm]{\PPStageCard{difference}{difference}{#5}}
    \PPNote{interpretation}{\textbf{Interpret the comparison.} #6}
    \coordinate (\PPNode{left-port}) at
      (\PPNode{first}.south |- \PPNode{difference}.north);
    \coordinate (\PPNode{right-port}) at
      (\PPNode{second}.south |- \PPNode{difference}.north);
    \draw[ppd/sequence,sharp corners] (\PPNode{first}.south) -- (\PPNode{left-port});
    \draw[ppd/sequence,sharp corners] (\PPNode{second}.south) -- (\PPNode{right-port});
  \end{PracticeMap}}
''']
inventory = []

def add(name, label, title, body, anchor):
    global source
    definitions.append('\\newcommand{\\'+name+'}{%\n'+r'\begin{COneSummary}{'+label+'}{'+title+'}\n'+body+'\n'+r'\end{COneSummary}}'+'\n')
    start = source.index(r'\label{'+anchor+'}')
    insertion = source.index(r'\secInicio', start)
    source = source[:insertion]+'\\'+name+'\n\n\t'+source[insertion:]
    inventory.append({'macro':name, 'diagram_label':label, 'after_reasoning_label':anchor, 'before':'next secInicio', 'title':title})

def match(pop, sample, params, stats, note, mode='compact'):
    return r'\COneMatchMap['+mode+']\n'+''.join('{'+v+'}\n' for v in [pop,sample,params,stats,note])

def compare(scope, first, second, diff, note, mode='compact'):
    return r'\COneCompareMap['+mode+']\n'+''.join('{'+v+'}\n' for v in [scope,first,second,diff,note])

add('COneIntroMatch','map:c1-intro-match','Example 1 map: groups, summaries and estimates',match(
    r'\HLPopulationGroup{All May bills for small shops in one district}.\\$\HLPopulationGroup{\mathcal P}$; $\HLObservationCount{N}$ unknown.',
    r'$\HLSampleGroup{X}$: \HLSampleGroup{randomly selected bills}.\\$\HLObservationCount{n}=\HLObservationCount{40}$; $y_j$ is one charge.',
    r'Mean charge: $\HLPopulationMean{\mu}$ unknown.\\Spread of charges: $\HLPopulationSD{\sigma}$ unknown.\\Paid-by-due-date fraction: $\HLPopulationProportion{p}$ unknown.',
    r'$\HLSampleMean{\bar x}=\HLSampleMean{210}$ thousand COP.\\$\HLSampleSD{s}$: spread, no value supplied.\\$\HLSampleProportion{\hat p}$: due-date fraction, no value supplied.',
    r'Each downward arrow identifies a group\textquotesingle s summaries. Pair mean with mean, spread with spread and the same payment condition with itself: $\bar x$ estimates $\mu$, $s$ estimates $\sigma$, and $\hat p$ estimates $p$. Means and standard deviations use thousand COP; proportions are unitless. See the \hyperref[subsec:c1-procedure]{written procedure}.', 'detailed'), 'subsec:c1-population-and-sample')

add('COneIntroCompare','map:c1-intro-compare','Example 2 map: redraw or redefine?',compare(
    r'Keep May, small shops, bill charge and thousand COP fixed. Arrows supply the cases to the comparison below.',
    r'\textbf{Redraw in one district}\\$\HLPopulationGroup{\mathcal P_{\mathrm{1D}}}$ stays fixed.\\$\HLSampleGroup{X_1},\HLSampleGroup{X_2}$; $n_1=n_2=40$.\\$\HLSampleMean{\bar x_1}=\HLSampleMean{210}$; $\bar x_2$ not supplied.',
    r'\textbf{Redefine to two districts}\\$\HLPopulationGroup{\mathcal P_{\mathrm{2D}}}$ is the combined list.\\$\HLSampleGroup{X_{\mathrm{2D}}}$; $n=40$.\\$\bar x_{\mathrm{2D}}$ not supplied.',
    r'Redraw: both sample means estimate $\HLPopulationMean{\mu_{\mathrm{1D}}}$.\\Combined list: its mean estimates $\HLPopulationMean{\mu_{\mathrm{2D}}}$.',
    r'A new draw can change statistics without changing parameters. A new scope redefines the parameter; $\mu_{\mathrm{1D}}$ and $\mu_{\mathrm{2D}}$ could still be numerically equal. No second mean is given, so no numerical difference can be calculated. Return to \hyperref[subsec:c1-quick-check]{Example 2} or use the \hyperref[subsec:c1-procedure]{procedure}.','detailed'), 'sol:c1-quick-check')

add('COneSymbolicMatch','map:c1-symbolic-match','Symbolic map: identify and pair summaries',match(
    r'$\HLPopulationGroup{\mathcal P}$: all units in scope.\\$\HLObservationCount{N}$ units, when known.',
    r'$\HLSampleGroup{X_i}$: selected units in draw $i$.\\$\HLObservationCount{n_i}$ units; $y_j$ is one observation.',
    r'$\HLPopulationMean{\mu}$: population mean.\\$\HLPopulationSD{\sigma}$: population SD.\\$\HLPopulationProportion{p}$: population fraction.',
    r'$\HLSampleMean{\bar x_i}$: sample mean.\\$\HLSampleSD{s_i}$: sample SD.\\$\HLSampleProportion{\hat p_i}=\dfrac{\text{selected units meeting condition}}{n_i}$.',
    r'Use the same variable, units and condition in each pair. The sample summaries estimate their population partners; unknown parameters remain unknown. Downward arrows identify summaries, as in \hyperref[map:c1-intro-match]{Example 1\textquotesingle s detailed map}.','symbolic'), 'subsec:c1-procedure')
add('COneSymbolicCompare','map:c1-symbolic-compare','Symbolic map: compare like with like',compare(
    r'Check the unit, time, place, variable or condition, and units before subtracting (written steps 4--5).',
    r'\textbf{Case A}\\Identify the group and whether its summary is a sample statistic or population parameter.',
    r'\textbf{Case B}\\Identify the second group and use the same measure and units.',
    r'Difference $=$ summary B $-$ summary A.\\For proportions, percentage-point difference $=100(p_B-p_A)$,\\using $\hat p$ in place of $p$ for a sample fraction.',
    r'The two arrows supply the summaries to the subtraction. A redraw fixes population parameters; a changed scope redefines them. Sample differences alone do not establish population differences. See \hyperref[map:c1-intro-compare]{Example 2\textquotesingle s detailed map}.','symbolic'), 'subsec:c1-procedure')

# Quantities below are copied from the existing worked reasoning, not new tasks.
contexts = [
 ('1','market','June-licensed stalls','1{,}200','60','June sales','million COP','digital payment', '4.8','1.2','18','0.30','1','5.1','1.0',None,'0.25', 'same'),
 ('2','checkout','Saturday purchases at one store','1{,}500','50','purchase value','thousand COP','loyalty-card use', '64','18','20','0.40','1','61','20','25','0.50', 'same'),
 ('3','transit','central-route Monday boardings','8{,}400','100','fare paid','thousand COP','discounted fare', '3.2','0.8','35','0.35',r'\mathrm{ctr}','3.4','0.9','30','0.30', 'expanded'),
 ('4','coffee','April coffee shipments','900','40','shipment weight','metric tonnes','departure on schedule', '18.4','4.0','12','0.30','1','19.1','3.6','12','0.30', 'same'),
 ('5','loans','active working-capital loans on June 30','800','50','outstanding balance','million COP','overdue installment on June 30', '8.0','2.4','10','0.20',r'\mathrm{wc}','8.8','2.9','8','0.16', 'expanded'),
]
from decimal import Decimal
def delta(b,a):
    d=Decimal(b)-Decimal(a)
    s=format(d,'f')
    return ('+' if d>0 else '')+s

for num,short,pop,N,n,measure,unit,condition,mean,sd,k,p,index,mean2,sd2,k2,p2,kind in contexts:
    sub=lambda symbol,i: symbol+'_{'+i+'}'
    mu = r'\mu' if kind=='same' else sub(r'\mu',index)
    sigma = r'\sigma' if kind=='same' else sub(r'\sigma',index)
    pp = 'p' if kind=='same' else sub('p',index)
    x,s,ph = [sub(z,index) for z in [r'\bar x','s',r'\hat p']]
    params = r'$\HLPopulationMean{'+mu+r'}$: mean.\\$\HLPopulationSD{'+sigma+r'}$: standard deviation.\\$\HLPopulationProportion{'+pp+r'}$: fraction: '+condition+'.'
    stats = r'$\HLSampleMean{'+x+r'}=\HLSampleMean{'+mean+r'}$; $\HLSampleSD{'+s+r'}=\HLSampleSD{'+sd+r'}$.\\$\HLSampleProportion{'+ph+'}='+k+'/'+n+r'=\HLSampleProportion{'+p+r'}$.'
    popnotation=r'\mathcal P' if kind=='same' else sub(r'\mathcal P',index)
    add('COne'+short.title()+'Match','map:c1-'+num+'-a','Task 1 summary: '+short,match(
      r'$\HLPopulationGroup{'+popnotation+r'}$: all '+pop+r'.\\$\HLObservationCount{N}=\HLObservationCount{'+N+'}$.',
      r'$\HLSampleGroup{'+sub('X',index)+r'}$: random sample.\\$\HLObservationCount{n}=\HLObservationCount{'+n+'}$.',
      params,stats,
      r'Downward arrows identify each group\textquotesingle s summaries. Paired quantities refer to '+measure+' and '+condition+'. Mean and SD use '+unit+'; the fraction is unitless. Statistics estimate the unknown population partners.'), 'sol:c1-'+num+'-a')
    idx2='2' if kind=='same' else r'\mathrm{comb}'
    x2,s2,ph2 = [sub(z,idx2) for z in [r'\bar x','s',r'\hat p']]
    pct2= p2 if k2 is None else k2+'/'+n+'='+p2
    first= r'\textbf{Original draw}\\'+stats
    second=r'\textbf{Revised draw}\\$\HLSampleMean{'+x2+r'}=\HLSampleMean{'+mean2+r'}$; $\HLSampleSD{'+s2+r'}=\HLSampleSD{'+sd2+r'}$.\\$\HLSampleProportion{'+ph2+'}='+pct2+'$.'
    diff=r'$\bar x_{'+idx2+'}-'+x+'='+mean2+'-'+mean+'='+delta(mean2,mean)+r'$ '+unit+r'.\\$s_{'+idx2+'}-'+s+'='+sd2+'-'+sd+'='+delta(sd2,sd)+r'$ '+unit+r'.\\$\hat p_{'+idx2+'}-'+ph+'='+p2+'-'+p+'='+delta(p2,p)+r'$ ('+delta(str(Decimal(p2)*100),str(Decimal(p)*100))+r' percentage points).'
    if kind=='same':
        scope='Same '+N+' '+pop+'; same '+measure+' and '+condition+'.'
        scope += (' Each draw has '+n+' units.' if num!='1' else ' Original draw: 60 stalls; fresh sample size not stated.')
        note=r'The arrows supply both draws to the differences. $\mu$, $\sigma$ and $p$ stay fixed; the statistics can vary.'
        if num=='1': note += ' The new share is given as 0.25; its count and sample size cannot be recovered from the stated data.'
    else:
        N2='12{,}000' if num=='3' else '1{,}000'
        added='3{,}600' if num=='3' else '200'
        scope='Same '+('Monday' if num=='3' else 'June 30')+' and measures; combined scope adds '+('suburban routes' if num=='3' else 'equipment loans')+r'.\\$N_{\mathrm{comb}}-N_{'+index+'}='+N2+'-'+N+'='+added+'$ units; both samples have '+n+' units.'
        note=r'The arrows supply both samples to the differences. Redefine $\mu_{\mathrm{comb}}$, $\sigma_{\mathrm{comb}}$ and $p_{\mathrm{comb}}$ for all combined units. Exact parameter differences require complete population summaries.'
    add('COne'+short.title()+'Compare','map:c1-'+num+'-b','Task 2 summary: '+short,compare(scope,first,second,diff,note), 'sol:c1-'+num+'-b')

retailer_params=r'$\HLPopulationMean{\mu_{\mathrm{F,I}}}$: fee mean.\\$\HLPopulationMean{\mu_{\mathrm{A,I}}}$: purchase mean.\\$\HLPopulationSD{\sigma_{\mathrm{F,I}}}$: fee SD.\\$\HLPopulationProportion{p_{\mathrm{H,I}}}$: high-fee fraction.\\$\HLPopulationProportion{p_{\mathrm{R,I}}}$: seven-day refund fraction.'
retailer_first=r'$\HLSampleMean{\bar x_{\mathrm{F,I}}}=\HLSampleMean{1.4}$; $\HLSampleMean{\bar x_{\mathrm{A,I}}}=\HLSampleMean{80}$.\\$\HLSampleSD{s_{\mathrm{F,I}}}=\HLSampleSD{0.6}$.\\$\HLSampleProportion{\hat p_{\mathrm{H,I}}}=12/60=\HLSampleProportion{0.20}$.\\$\HLSampleProportion{\hat p_{\mathrm{R,I}}}=6/60=\HLSampleProportion{0.10}$.'
add('COneRetailerMatch','map:c1-retailer-a','Task 1 summary: retailer',match(
  r'$\HLPopulationGroup{\mathcal P_{\mathrm I}}$: all September in-store card payments; $N=2{,}400$.',
  r'$\HLSampleGroup{X_{\mathrm I}}$: 60 random payments. High fee: at least 2 thousand COP; refund: within seven calendar days.',
  retailer_params,retailer_first,
  r'Downward arrows identify summaries. Pair lines by F (fee), A (purchase amount), H (high fee), R (refund). Means and fee SD use thousand COP; fractions are unitless. All population parameters remain unknown.'), 'sol:c1-merchant-fees-a')
add('COneRetailerCompare','map:c1-retailer-b','Task 2 summary: retailer',compare(
  r'Same September measures and full seven-day refund window. Add online payments: $4{,}000-2{,}400=1{,}600$; sample size changes by $80-60=20$.',
  r'\textbf{In-store: 60 of 2,400}\\'+retailer_first,
  r'\textbf{Combined: 80 of 4,000}\\$\HLSampleMean{\bar x_{\mathrm{F,C}}}=\HLSampleMean{1.8}$; $\HLSampleMean{\bar x_{\mathrm{A,C}}}=\HLSampleMean{95}$.\\$\HLSampleSD{s_{\mathrm{F,C}}}=\HLSampleSD{0.7}$.\\$\HLSampleProportion{\hat p_{\mathrm{H,C}}}=24/80=\HLSampleProportion{0.30}$.\\$\HLSampleProportion{\hat p_{\mathrm{R,C}}}=12/80=\HLSampleProportion{0.15}$.',
  r'Combined minus in-store, in thousand COP:\\fee mean: $1.8-1.4=+0.4$; purchase mean: $95-80=+15$; fee SD: $0.7-0.6=+0.1$.\\High-fee share: $0.30-0.20=+0.10$ ($+10$ percentage points).\\Refund share: $0.15-0.10=+0.05$ ($+5$ percentage points).',
  r'Both arrows supply sample summaries. Redefine $\mu_{\mathrm{F,C}}$, $\mu_{\mathrm{A,C}}$, $\sigma_{\mathrm{F,C}}$, $p_{\mathrm{H,C}}$, $p_{\mathrm{R,C}}$ for the combined population. Exact parameter differences need complete population summaries.'), 'sol:c1-merchant-fees-b')

processor_first=r'$\HLSampleMean{\bar x_{\mathrm{T,J},1}}=\HLSampleMean{1.6}$ business days.\\$\HLSampleMean{\bar x_{\mathrm{N,J},1}}=\HLSampleMean{145}$ thousand COP.\\$\HLSampleProportion{\hat p_{\mathrm{L,J},1}}=5/50=\HLSampleProportion{0.10}$.\\$\HLSampleProportion{\hat p_{\mathrm{M,J},1}}=8/50=\HLSampleProportion{0.16}$.'
add('COneProcessorMatch','map:c1-processor-a','Task 1 summary: payment processor',match(
 r'$\HLPopulationGroup{\mathcal P_{\mathrm J}}$: all July card transactions for the city\textquotesingle s merchants; $N$ not given.',
 r'$\HLSampleGroup{X_{\mathrm J,1}}$: 50 random transactions. Late: more than two business days; manual verification before release.',
 r'$\HLPopulationMean{\mu_{\mathrm{T,J}}}$: mean settlement time.\\$\HLPopulationMean{\mu_{\mathrm{N,J}}}$: mean net credit.\\$\HLPopulationProportion{p_{\mathrm{L,J}}}$: late fraction.\\$\HLPopulationProportion{p_{\mathrm{M,J}}}$: manual-verification fraction.',
 processor_first,
 r'Downward arrows identify summaries; corresponding lines pair means and fractions. T denotes time, N net credit, L late, M manual verification, J July. The sample summaries estimate unknown July parameters.'), 'sol:c1-settlement-a')
add('COneProcessorCompare','map:c1-processor-b','Task 2 summary: July redraw and June benchmarks',compare(
 r'Same July population, definitions and sample sizes ($n_1=n_2=50$). June benchmarks describe the complete June population.',
 r'\textbf{July draw 1}\\'+processor_first,
 r'\textbf{July draw 2}\\$\HLSampleMean{\bar x_{\mathrm{T,J},2}}=\HLSampleMean{1.9}$ business days.\\$\HLSampleMean{\bar x_{\mathrm{N,J},2}}=\HLSampleMean{152}$ thousand COP.\\$\HLSampleProportion{\hat p_{\mathrm{L,J},2}}=9/50=\HLSampleProportion{0.18}$.\\$\HLSampleProportion{\hat p_{\mathrm{M,J},2}}=6/50=\HLSampleProportion{0.12}$.',
 r'\textbf{Draw 2 minus draw 1:} time $1.9-1.6=+0.3$ business days;\\net credit $152-145=+7$ thousand COP; late $0.18-0.10=+0.08$ ($+8$ pp);\\manual $0.12-0.16=-0.04$ ($-4$ pp).\\\textbf{Subtract June:} time $\mu_{\mathrm{T,Jun}}=1.8$ business days,\\net credit $\mu_{\mathrm{N,Jun}}=150$ thousand COP, $p_{\mathrm{L,Jun}}=0.16$, $p_{\mathrm{M,Jun}}=0.12$.\\Draw 1: $1.6-1.8=-0.2$ days; $145-150=-5$ thousand COP;\\$0.10-0.16=-0.06$ ($-6$ pp); $0.16-0.12=+0.04$ ($+4$ pp).\\Draw 2: $1.9-1.8=+0.1$ days; $152-150=+2$ thousand COP;\\$0.18-0.16=+0.02$ ($+2$ pp); $0.12-0.12=0$ ($0$ pp).',
 r'Arrows supply both July draws; the stated June inputs supply the benchmark subtractions. Here days means business days and pp means percentage points. July parameters stay fixed across draws. Exact July-minus-June parameter differences need complete July summaries.'), 'sol:c1-settlement-b')

(dest / 'G11_T2_L1_C1_procedure_diagrams.tex').write_text('\n'.join(definitions), encoding='utf-8')
(dest / 'G11_T2_L1_C1_practice.tex').write_text(source, encoding='utf-8')
(work / 'diagram-inventory.json').write_text(json.dumps(inventory,indent=2), encoding='utf-8')
print(f'Integrated {len(inventory)} maps; original content retained, with two new private inputs.')
