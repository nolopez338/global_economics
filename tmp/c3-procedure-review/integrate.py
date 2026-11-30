from pathlib import Path
import math

root = Path(__file__).resolve().parents[2]
target = root / 'book/grade11/term_2/1-practice_activities/G11_T2_L1_C3_practice.tex'
original = (Path(__file__).parent / 'original.tex').read_text(encoding='utf-8')
s = original

def H(role, value):
    return '\\Ctwo' + role + '{' + str(value) + '}'
def M(role, value):
    return '$' + H(role, value) + '$'
def cell(stage, lane, content):
    return f'\\PPCell{{{stage}}}{{{lane}}}{{{content}}}\n'
def shared(stage, content):
    return f'\\PPShared{{{stage}}}{{{content}}}\n'
def edge(a, b):
    # Leave visible text clearance while keeping the complete arrowhead inside
    # the destination frame's 2 mm padding, clear of its vertical border.
    return f'\\PPConnect[shorten <=.5mm,shorten >=.5mm,-{{Stealth[length=1.2mm,width=1.1mm]}}]{{{a}}}{{{b}}}{{}}\n'
def diagram(family, lanes, contents, height=34, mode='compact', heading=16):
    return (f'\\begin{{PracticeProcedure}}[mode={mode},lane height={height}mm,heading height={heading}mm]'
            f'{{{family}}}{{{lanes}}}\n' + contents + '\\end{PracticeProcedure}\n')
def title(text):
    return '\\par\\medskip\\noindent\\textbf{' + text + '}\\par\n'
def block(anchor, text):
    return f'% BEGIN C3 DIAGRAMS: {anchor}\n' + text + '\\par\\vspace{6mm}\n' + f'% END C3 DIAGRAMS: {anchor}\n'

preamble = r'''
\input{practice_procedure_diagrams.tex}
% Local longtable output repair: retain stretch without infinite shrink.
% It affects layout glue only, including the existing multipage legends.
\makeatletter
\patchcmd{\LT@output}{\vss}{\vfil}{}%
  {\PackageError{c3-practice}{Cannot repair longtable footer glue}{}}
\patchcmd{\LT@output}{\vss}{\vfil}{}%
  {\PackageError{c3-practice}{Cannot repair longtable continuation glue}{}}
\makeatother
% Stage identities are independent of example values; panels reuse fragments.
\newcommand{\CthreeCalculationStages}{%
  \PPStage{controls}{Inputs and controls}%
  \PPStage{uncertainty}{SE and cutoff}%
  \PPStage{margin}{Margin}}
\newcommand{\CthreeGeometryStage}{\PPStage{geometry}{Endpoints and width}}
\newcommand{\CthreeCheckStage}{\PPStage{check}{Checks and context}}
\newcommand{\CthreeComparisonStage}{%
  \PPExtension{compare}{Compare designs}{Both inputs change}}
\PPDeclareFamily{c3-interval}{\CthreeCalculationStages\CthreeGeometryStage\CthreeCheckStage}
\PPDeclareFamily{c3-calculation}{\CthreeCalculationStages}
\PPDeclareFamily{c3-results}{\CthreeGeometryStage\CthreeCheckStage}
\PPDeclareFamily{c3-competing}{\CthreeCalculationStages\CthreeGeometryStage\CthreeComparisonStage\CthreeCheckStage}
\PPDeclareFamily{c3-comparison-results}{\CthreeGeometryStage\CthreeComparisonStage\CthreeCheckStage}
\newcommand{\CthreeGraphStart}{%
  \PPStage{calculations}{Calculations}%
  \PPStage{coordinates}{Supporting coordinates}}
\newcommand{\CthreeGraphFinish}{%
  \PPStage{plots}{Numerical axes and plots}%
  \CthreeCheckStage}
\PPDeclareFamily{c3-graph}{\CthreeGraphStart\CthreeGraphFinish}
\PPDeclareFamily{c3-graph-start}{\CthreeGraphStart}
\PPDeclareFamily{c3-graph-finish}{\CthreeGraphFinish}
\newcommand{\CthreeBudgetStart}{%
  \PPStage{cap}{Budget cap}%
  \PPStage{uncertainty}{SE and cutoff}%
  \PPStage{threshold}{Feasibility inequality}}
\newcommand{\CthreeChoiceStage}{\PPStage{choice}{Highest listed choice}}
\PPDeclareFamily{c3-budget}{\CthreeBudgetStart\CthreeChoiceStage\CthreeGeometryStage\CthreeCheckStage}
\PPDeclareFamily{c3-budget-start}{\CthreeBudgetStart}
\PPDeclareFamily{c3-budget-finish}{\CthreeChoiceStage\CthreeGeometryStage\CthreeCheckStage}
'''
s = s.replace('\\CoordinatedTermTwoPalette\n', '\\CoordinatedTermTwoPalette\n' + preamble, 1)

def interval(sigma, centre, cases, controls, conclusion, detailed=False, competing=False):
    # cases: visible name, n, nominal percentage, rounded supplied cutoff.
    contents = shared('controls', M('SD', r'\sigma='+str(sigma)) + r'\\'
                      + M('Point', r'\bar{x}='+str(centre)) + r'\\' + controls)
    for i, (name,n,c,z) in enumerate(cases,1):
        se = sigma/math.sqrt(n); moe=z*se
        content = name + r'\\' + M('Size', f'n={n}') + r'; ' + M('Confidence', f'{c}\\%') + r'\\'
        content += '$'+H('SE',r'\mathrm{SE}')+'='+H('SD',sigma)+r'/\sqrt{'+H('Size',n)+'}$'+r'\\'
        content += '$='+H('SE',f'{se:.3f}')+'$; $'+H('Critical',r'z^*='+f'{z:.3f}')+'$'
        contents += cell('uncertainty',i,content)
        contents += cell('margin',i, name+r'\\$'+H('MoE',r'\mathrm{MoE}')+'$'+r'\\$='+H('Critical',f'{z:.3f}')+'('+H('SE',f'{se:.3f}')+')$'+r'\\$='+H('MoE',f'{moe:.3f}')+'$')
    for i in range(1,len(cases)+1):
        contents += edge('controls-shared',f'uncertainty-{i}')+edge(f'uncertainty-{i}',f'margin-{i}')
    out = title('Panel 1 of 2: Inputs and controls to Margin')
    out += diagram('c3-calculation',len(cases),contents,38 if detailed else 33,'detailed' if detailed else 'compact')
    out += 'Continue with these margins in the same case order; all monetary quantities in these panels use '
    out += ('USD.\n' if sigma==80 else 'thousand COP.\n')
    out += title('Panel 2 of 2: from Margin to Endpoints and width, then Checks and context')
    contents=''
    for i,(name,n,c,z) in enumerate(cases,1):
        moe=z*sigma/math.sqrt(n)
        content=name+r'\\$'+H('MoE',f'{moe:.3f}')+'$'+r'\\$'+H('Endpoint','L')+'='+H('Point',centre)+'-'+H('MoE',f'{moe:.3f}')+'$'+r'\\$='+H('Endpoint',f'{centre-moe:.3f}')+'$'+r'\\$'+H('Endpoint','U')+'='+H('Endpoint',f'{centre+moe:.3f}')+'$'+r'\\$'+H('Width','W')+'=2('+H('MoE',f'{moe:.3f}')+')$'+r'\\$='+H('Width',f'{2*moe:.3f}')+'$'
        contents += cell('geometry',i,content)
    if competing:
        a,b=cases
        ratio=(b[3]/a[3])*math.sqrt(a[1]/b[1])
        contents += shared('compare', r'$\mathrm{MoE}_B/\mathrm{MoE}_A$\\$=(2.576/1.960)$\\$\times\sqrt{100/400}$\\$=1.314286\ldots$\\$\times0.5$\\$=0.657143\ldots<1$')
        contents += shared('check',conclusion)
        for i in range(1,len(cases)+1): contents += edge(f'geometry-{i}','compare-shared')
        contents += edge('compare-shared','check-shared')
    else:
        contents += shared('check',conclusion)
        for i in range(1,len(cases)+1): contents += edge(f'geometry-{i}','check-shared')
    out += diagram('c3-comparison-results' if competing else 'c3-results',len(cases),contents,42 if detailed else 36, 'detailed' if detailed else 'compact',22 if competing else 16)
    return out

intro1 = r'''
\phantomsection\label{diag:c3-size-detail}
\textbf{How to read the interval family.} Rectangles group reasoning stages; each horizontal lane follows one sample size. A shared input box feeds both lanes. Arrows mean ``use this output in the next calculation''; they do not mean that sample size causes confidence to change. Here $n$ counts households; $\bar{x}$ and $\sigma$ are spending amounts, while $C$ and $z^*$ are unitless. SE measures uncertainty in the mean; multiplying it by the selected cutoff gives the one-sided monetary margin. Subtract and add that margin to the centre to obtain $L$ and $U$; double it to obtain full width $W$. The linked second panel carries exactly the first panel's margins, in the same vertical order. Its arrows join the two interval results into a controlled comparison.
'''
intro1 += interval(20,60,[('100 households',100,95,1.960),('400 households',400,95,1.960)],r'Fixed confidence\\'+M('Confidence','95\\%')+r'\\Cutoff '+M('Critical','1.960'),r'$n:100\to400$\\SE and margin halve; width halves.\\The centre and nominal confidence stay fixed.',True)
intro1 += '\\clearpage\n'
s=s.replace('\\subsection{Example 2:',block('intro-size',intro1)+'\n\\subsection{Example 2:',1)
intro2=r'''
\phantomsection\label{diag:c3-confidence-detail}
\textbf{Reuse the same stages with a different control.} Now sample size and SE stay fixed: both lanes use $20/\sqrt{100}=2$ thousand COP. Confidence selects the unitless cutoff in the SE and cutoff stage. The multiplication, endpoint and width stages keep their earlier meanings. In the second panel the upper endpoint is obtained by adding the margin to 60, just as the lower endpoint subtracts it. The arrows merge the two results for a comparison with a common centre and SE.
'''
intro2 += interval(20,60,[('90 percent',100,90,1.645),('99 percent',100,99,2.576)],r'Fixed sample size\\'+M('Size','n=100')+r'\\Fixed '+M('SE',r'\mathrm{SE}=2'),r'Higher confidence selects a larger cutoff.\\The endpoints move outward; width rises and precision falls.',True)
s=s.replace('\\subsection*{Relationships and critical values}',block('intro-confidence',intro2)+'\n\\subsection*{Relationships and critical values}',1)

def graph(calculations, coordinates, plots, checks, detailed=False):
    out=title('Graphing panel 1 of 2: Calculations to Supporting coordinates')
    out+=diagram('c3-graph-start',1,cell('calculations',1,calculations)+cell('coordinates',1,coordinates)+edge('calculations-1','coordinates-1'),40 if detailed else 34,'detailed' if detailed else 'compact')
    out+='Carry these ordered pairs, with their variable names and units, into the next panel.\n'
    out+=title('Graphing panel 2 of 2: from Supporting coordinates to Numerical axes and plots, then Checks and context')
    out+=diagram('c3-graph-finish',1,cell('plots',1,plots)+cell('check',1,checks)+edge('plots-1','check-1'),40 if detailed else 34,'detailed' if detailed else 'compact')
    return out

advanced_intro = r'''
\clearpage
\subsubsection*{From interval calculations to graphs}\label{diag:c3-graph-detail}
The graphing family uses the transport calculations above. A supporting coordinate is an ordered pair $(\text{horizontal},\text{vertical})$, not a new observation. Arrows carry calculated rows into coordinates, then into numerical plots, and finally into checks and an economic interpretation. SE and margins remain in thousand COP; confidence coordinates are percentages. ``A vs B'' places A vertically. The checks use the same fixed quantities as the interval comparison.
'''
advanced_intro+=graph(r'Example 1: $n=100,400$\\SE $=2,1$; MoE $=3.920,1.960$.\\Example 2: $C=90\%,99\%$\\$z^*=1.645,2.576$; SE $=2$.',r'Example 1: $(n,\mathrm{SE})$\\$(100,2),(400,1)$; also\\$(n,\mathrm{MoE})$, $(\mathrm{SE},\mathrm{MoE})$.\\Example 2: $(\mathrm{MoE},100C)$\\$(3.290,90),(5.152,99)$; also\\$(\mathrm{MoE},z^*)$, $(z^*,100C)$.',r'Use numerical axes and actual spacing.\\For size: horizontal $n$ or SE; vertical SE or MoE as specified.\\For confidence: vertical $100C$ or $z^*$ as specified.\\Table rows give markers; models give curves.',r'Fixed $C$: MoE vs SE has slope $1.960$.\\Fixed SE: $z^*$ vs MoE has slope $1/2$.\\Confidence curves use $100[2\Phi(z^*)-1]$.\\More size improves precision; more confidence at fixed SE reduces it.',True)
advanced_intro+=r'''
The plotted confidence markers use the nominal supplied levels. Theoretical coverage from a rounded cutoff is $C_{\rm normal}=2\Phi(z^*)-1$: for $1.645$ it is about $90.00302\%$, and for $2.576$ about $99.00049\%$. These slightly different areas determine the smooth normal curve, not replacement labels for the listed choices. The shaded normal panels later use the same distinction.
\clearpage
\subsubsection*{Extension: both design inputs change}\label{diag:c3-design-detail}
The electricity data used later have $\sigma=100$ and centre 120 thousand COP. A uses $n=100$, $95\%$ and $z^*=1.960$; B uses $n=400$, $99\%$ and $z^*=2.576$. Reuse the interval stages, then insert \textbf{Compare designs} before Checks and context. Here neither single-variable comparison is sufficient. The margin ratio multiplies the cutoff ratio by the SE ratio $\sqrt{100/400}=0.5$. A ratio below 1 means B is narrower; this is an explicit extension, not a claim that higher confidence alone narrows intervals. The common inputs feed aligned A and B lanes, which merge at the ratio calculation.
'''
advanced_intro+=interval(100,120,[('Design A',100,95,1.960),('Design B',400,99,2.576)],r'Same population\\Same centre\\Both $n$ and $C$ vary',r'B has 65.7\% of A\textquotesingle s margin.\\The SE reduction dominates the larger cutoff.\\B is narrower with higher nominal confidence.',True,True)

def budget(actual=True,detailed=False):
    out=title('Budget panel 1 of 2: Budget cap to Feasibility inequality')
    if actual:
        data=[r'Budget $=6{,}000{,}000$ COP\\Cost $=15{,}000$ COP per household\\$n\le6{,}000{,}000/15{,}000$\\$n_{\max}=400$ households',r'$\sigma=40$ thousand COP\\At $n_{\max}=400$:\\$\mathrm{SE}=40/\sqrt{400}=2$\\Smallest affordable SE;\\select $z^*$ by confidence.',r'Target MoE $\le4.500$\\thousand COP\\$z^*(2)\le4.500$\\$\Longleftrightarrow z^*\le2.250$\\Apply to the listed cutoffs.']
        finish=[r'$97\%$: $z^*=2.170$\\MoE $=2.170(2)=4.340$\\$98\%$: $z^*=2.326$\\MoE $=2.326(2)=4.652$\\$4.340\le4.500<4.652$',r'At selected $97\%$:\\$\bar{x}=75$; MoE $=4.340$\\$L=75-4.340=70.660$\\$U=75+4.340=79.340$\\$W=2(4.340)=8.680$\\All amounts: thousand COP.',r'Highest listed feasible: $97\%$.\\$98\%$ fails even at $n=400$.\\Smaller affordable $n$ raises SE and margin; larger cutoffs also fail.']
    else:
        data=[r'Budget $B$; unit cost $b>0$\\Same currency; no fixed costs\\$n_{\max}=\lfloor B/b\rfloor$\\Use integer $n\le n_{\max}$.',r'At $n_{\max}$:\\$\mathrm{SE}_{\min}=\sigma/\sqrt{n_{\max}}$\\For each listed $C$,\\choose supplied $z^*(C)$.',r'Target margin $m$\\$z^*(C)\mathrm{SE}_{\min}\le m$\\$\Longleftrightarrow z^*(C)\le$\\$m/\mathrm{SE}_{\min}$']
        finish=[r'Select the largest listed $C$ satisfying the threshold.\\Verify its margin and test the next higher listed level.',r'$\mathrm{MoE}=z^*\mathrm{SE}_{\min}$\\$L=\bar{x}-\mathrm{MoE}$\\$U=\bar{x}+\mathrm{MoE}$\\$W=2\mathrm{MoE}$',r'If the next level fails at $n_{\max}$, it fails at every affordable $n$.\\Use nominal listed $C$ for the decision; report monetary precision.']
    stages=['cap','uncertainty','threshold']
    content=''.join(cell(k,1,v) for k,v in zip(stages,data))+edge('cap-1','uncertainty-1')+edge('uncertainty-1','threshold-1')
    out+=diagram('c3-budget-start',1,content,46 if detailed else 39,'detailed' if detailed else 'compact')
    out+='Continue with the cutoff threshold '+('$2.250$' if actual else '$m/\\mathrm{SE}_{\\min}$')+' and the same supplied confidence list.\n'
    out+=title('Budget panel 2 of 2: from Feasibility inequality to Highest listed choice, Endpoints and width, then Checks and context')
    stages=['choice','geometry','check']
    content=''.join(cell(k,1,v) for k,v in zip(stages,finish))+edge('choice-1','geometry-1')+edge('geometry-1','check-1')
    out+=diagram('c3-budget-finish',1,content,46 if detailed else 39,'detailed' if detailed else 'compact')
    return out

advanced_intro+=r'''
\clearpage
\subsubsection*{Distinct family: confidence under a budget}\label{diag:c3-budget-detail}
The market-survey data used later introduce an inverse decision: choose confidence subject to cost and precision. First divide the 6,000,000 COP sampling budget by 15,000 COP per household to cap the integer sample size at 400. For fixed confidence, using that cap minimizes SE and therefore margin. The target 4.500 and SD 40 are in thousand COP; the cost division uses COP throughout. Divide the target by the minimum SE to bound the unitless cutoff, then select the largest feasible \emph{listed} confidence. Arrows pass the cap, minimum SE, and cutoff bound into the decision; they do not create additional confidence choices. The second panel continues from that bound to the chosen interval and the next-level failure check.
'''
advanced_intro+=budget(True,True)
advanced_intro+='\\par\\vspace{6mm}\n\\secInicio[subsec:c3-quick-check][sec:c3-introduction]\n'
needle='\\secInicio[subsec:c3-quick-check][sec:c3-introduction]\n\\clearpage\n\\section{Notation'
s=s.replace(needle,'\\secInicio[subsec:c3-quick-check][sec:c3-introduction]\n'+block('intro-graph-design-budget',advanced_intro)+'\\clearpage\n\\section{Notation',1)

symbolic=r'''
\clearpage
\subsubsection*{Symbolic interval and graphing maps}\label{diag:c3-symbolic}
These maps follow the written steps in their original order. Step 1 is \textbf{Inputs and controls}; Step 2 is \textbf{SE and cutoff} then \textbf{Margin}. The interval's \textbf{Endpoints and width} stage supplies the geometry in the notation reference; \textbf{Checks and context} implements Step 6. See the detailed \hyperref[diag:c3-size-detail]{sample-size} and \hyperref[diag:c3-confidence-detail]{confidence} lanes. The same stages cover either control: vary $n$ at fixed $C$, or vary $C$ at fixed $n$ and SE. When both vary, add \hyperref[diag:c3-design-detail]{Compare designs} before the final check.
'''
contents=cell('controls',1,r'Known $\sigma$, centre $\bar{x}$\\Record $n$, $C$, units and assumptions.\\State the fixed quantities.')+cell('uncertainty',1,r'$\mathrm{SE}=\sigma/\sqrt{n}$\\Select supplied $z^*(C)$\\Exact model rule:\\$z^*=\Phi^{-1}((1+C)/2)$')+cell('margin',1,r'$\mathrm{MoE}=z^*\mathrm{SE}$\\Retain unrounded SE;\\report monetary results to three decimals.')+edge('controls-1','uncertainty-1')+edge('uncertainty-1','margin-1')
symbolic+=title('Interval panel 1 of 2: Inputs and controls to Margin')+diagram('c3-calculation',1,contents,38)
symbolic+='Carry the resulting monetary margin and the same centre into panel 2.\n'
symbolic+=title('Interval panel 2 of 2: from Margin to Endpoints and width, then Checks and context')
symbolic+=diagram('c3-results',1,cell('geometry',1,r'$L=\bar{x}-\mathrm{MoE}$\\$U=\bar{x}+\mathrm{MoE}$\\$W=U-L=2\mathrm{MoE}$')+cell('check',1,r'$\bar{x}$ is the midpoint; $W=2\mathrm{MoE}$.\\Compare precision using width.\\State nominal repeated-sampling coverage under the model.')+edge('geometry-1','check-1'),34)
symbolic+=r'''
\clearpage
The \hyperref[diag:c3-graph-detail]{detailed graphing map} becomes the following symbolic chain. \textbf{Calculations} is Step 2 and the unrounded calculation in Step 3; \textbf{Supporting coordinates} is the table in Step 3; \textbf{Numerical axes and plots} joins Steps 4--5; \textbf{Checks and context} is Step 6. Thus every coordinate remains traceable to a calculation.
'''
symbolic+=graph(r'$\mathrm{SE}=\sigma/\sqrt{n}$\\$z^*=z^*(C)$; $\mathrm{MoE}=z^*\mathrm{SE}$\\Use each required $n$ or listed $C$.',r'Vary $n$: $(n,\mathrm{SE})$, $(n,\mathrm{MoE})$,\\$(\mathrm{SE},\mathrm{MoE})$.\\Vary $C$: $(\mathrm{MoE},100C)$,\\$(\mathrm{MoE},z^*)$, $(z^*,100C)$.',r'Use horizontal then vertical coordinates.\\Numerical spacing; monetary units, counts or \% on axes.\\Table rows: markers; model: curves.\\Integer $n$ limits feasible designs.',r'Fixed $C$: slope $z^*$ for MoE vs SE.\\Fixed SE: slope $1/\mathrm{SE}$ for $z^*$ vs MoE.\\Curve: $100[2\Phi(z^*)-1]$.\\Nominal markers can differ slightly from rounded-cutoff coverage.')
symbolic+=r'''
\clearpage
\subsubsection*{Symbolic extensions for design decisions}
For \hyperref[diag:c3-design-detail]{competing designs}, first reuse Inputs and controls, SE and cutoff, Margin, and Endpoints and width. With the same $\sigma$, insert the following comparison before the usual check. This extends Step 6 without treating either $n$ or $C$ as fixed.
'''
symbolic+=diagram('c3-comparison-results',1,cell('geometry',1,r'For each design $i=A,B$:\\$L_i=\bar{x}-\mathrm{MoE}_i$\\$U_i=\bar{x}+\mathrm{MoE}_i$\\$W_i=2\mathrm{MoE}_i$')+cell('compare',1,r'$\mathrm{MoE}_B/\mathrm{MoE}_A$\\$=[z_B^*/z_A^*]$\\$\times\sqrt{n_A/n_B}$\\Cutoff and SE effects multiply.')+cell('check',1,r'Ratio $<1$: B is narrower.\\Ratio $>1$: A is narrower.\\Ratio $=1$: equal widths.\\Compare nominal coverage separately.')+edge('geometry-1','compare-1')+edge('compare-1','check-1'),36,heading=22)
symbolic+=r'''
For the \hyperref[diag:c3-budget-detail]{distinct budget family}, Step 1 becomes \textbf{Budget cap}; Step 2 reuses \textbf{SE and cutoff}. Next solve the \textbf{Feasibility inequality} and identify the \textbf{Highest listed choice}, before the familiar \textbf{Endpoints and width} and \textbf{Checks and context}. Here $B$ is the sampling budget, $b$ the cost per observation, and $m$ the margin target. Graph the listed $(\mathrm{MoE},100C)$ pairs at the cap using the same graphing stages; the target is a vertical line.
'''
symbolic+=budget(False)
s=s.replace('\\secInicio[][sec:notation-and-procedure]\n',block('symbolic-procedures',symbolic)+'\\secInicio[][sec:notation-and-procedure]\n',1)

def size_summary(sigma,centre,unit):
    out=interval(sigma,centre,[('Baseline',100,95,1.960),('Fourfold sample',400,95,1.960)],M('Confidence','95\\%')+r'\\Fixed '+M('Critical','z^*=1.960'),r'Quadrupling $n$ halves SE, margin and width.\\The centre and nominal coverage stay fixed; precision improves.')
    out+=graph(fr'$n=25,50,100,200,$\\$400,900,1600$; $\sigma={sigma}$.\\$\mathrm{{SE}}={sigma}/\sqrt{{n}}$;\\$\mathrm{{MoE}}=1.960\mathrm{{SE}}$.',fr'Use all seven rows for\\$(n,\mathrm{{SE}})$, $(n,\mathrm{{MoE}})$,\\$(\mathrm{{SE}},\mathrm{{MoE}})$.\\At $n=400$: SE $={sigma/20:.3f}$,\\MoE $={1.960*sigma/20:.3f}$ {unit}.',fr'Horizontal $n$: 25--1600, integer counts.\\Other coordinates: {unit}.\\Plot all seven markers on each graph;\\use the formulas for smooth guides.',r'SE and MoE fall and flatten with $n$.\\MoE vs SE: line of slope $1.960$.\\Its origin is a limiting value, not a finite sample.\\Larger samples improve monetary precision.')
    return out
def conf_summary(sigma,centre,unit):
    se=sigma/10
    out=interval(sigma,centre,[('90 percent',100,90,1.645),('99 percent',100,99,2.576)],M('Size','n=100')+r'\\Fixed '+M('SE',fr'\mathrm{{SE}}={se:g}'),r'Confidence rises; cutoff, margin and width rise.\\SE and centre stay fixed; precision falls while nominal coverage rises.')
    out+=graph(fr'$\mathrm{{SE}}={sigma}/\sqrt{{100}}={se:g}$ {unit}.\\For each of the ten supplied levels,\\select $z^*$; MoE $={se:g}z^*$.\\MoE range: ${1.282*se:.3f}$--${3.291*se:.3f}$.',fr'All ten rows supply $(\mathrm{{MoE}},100C)$,\\$(\mathrm{{MoE}},z^*)$, $(z^*,100C)$.\\At $99\%$: $({2.576*se:.3f},99)$,\\$({2.576*se:.3f},2.576)$, $(2.576,99)$.',fr'Confidence vertical: 80--100\%,\\including distinct 99\% and 99.9\%.\\MoE axes: {unit}; $z^*$: unitless.\\Ten table markers; model curves.',fr'$z^*$ vs MoE: slope $1/{se:g}$ per {unit}.\\Confidence curves are nonlinear.\\Nominal $99\%$ uses $2.576$;\\rounded-cutoff coverage $\approx99.00049\%$.')
    return out

def insert_at_solution_end(label,next_label,summary,landscape=False):
    global s
    start=s.index('\\label{'+label+'}')
    end=s.index('\\label{'+next_label+'}',start) if next_label else s.index('\\end{document}',start)
    region=s[start:end]
    navpos=region.rfind('\\secInicio')
    assert navpos>=0
    # At graph endings, finish landscape first so the summaries use readable portrait panels.
    if landscape:
        closepos=region.index('\\end{landscape}',navpos)
        region=region[:closepos]+region[closepos+len('\\end{landscape}'):]
        prefix='\\end{landscape}\n\\clearpage\n'
    else:
        prefix='\\clearpage\n'
    inserted=prefix+block(label, '\\phantomsection\\label{diag:'+label.replace('sol:','')+'}\n'+title('Procedure summary: '+label.replace('sol:c3-','Task '))+summary)
    region=region[:navpos]+inserted+region[navpos:]
    s=s[:start]+region+s[end:]

insert_at_solution_end('sol:c3-1-a','sol:c3-1-b',size_summary(30,84,'thousand COP'),True)
insert_at_solution_end('sol:c3-1-b','prob:c3-2',conf_summary(30,84,'thousand COP'))
insert_at_solution_end('sol:c3-2-a','sol:c3-2-b',size_summary(80,250,'USD'),True)
insert_at_solution_end('sol:c3-2-b','prob:c3-3',conf_summary(80,250,'USD'))
comp=interval(100,120,[('Design A',100,95,1.960),('Design B',400,99,2.576)],r'Same population\\Same centre\\Both $n$ and $C$ vary',r'B is narrower: width falls from $39.200$ to $25.760$.\\Nominal coverage rises from $95\%$ to $99\%$.',False,True)
comp+=graph(r'$\mathrm{MoE}_{95}=196/\sqrt{n}$\\$\mathrm{MoE}_{99}=257.6/\sqrt{n}$\\Thousand COP per shop per month.',r'A: $(100,19.600)$ at $95\%$.\\B: $(400,12.880)$ at $99\%$.\\Horizontal $n$ counts shops;\\vertical MoE uses thousand COP.',r'Common axes: $0\le n\le450$,\\$0\le\mathrm{MoE}\le32$.\\Plot the two curves and designs;\\reference line at A\textquotesingle s $19.600$.',r'At each fixed $n$, the $99\%$ curve is higher.\\B\textquotesingle s larger $n$ moves it rightward below A\textquotesingle s margin.\\SE halves; margin ratio $\approx0.657$.')
insert_at_solution_end('sol:c3-3','prob:c3-5',comp,True)
bud=budget(True)
bud+=graph(r'$n_{\max}=400$; SE $=2$.\\Ten listed cutoffs give margins\\$2.564$ to $6.582$ thousand COP.\\$97\%:4.340$; $98\%:4.652$.',r'Use all ten $(\mathrm{MoE},100C)$ pairs.\\Key choices: $(4.340,97)$ and $(4.652,98)$.\\Target: MoE $=4.500$.',r'Horizontal MoE: thousand COP.\\Vertical nominal confidence: \%.\\Ten listed markers; vertical target line $x=4.500$; continuous normal curve.',r'$97\%$ is left of the target; $98\%$ is right.\\The curve adds no listed choices.\\At $2.170$, theoretical coverage\\$\approx96.99932\%$; nominal label $97\%$.')
insert_at_solution_end('sol:c3-5',None,bud)

# Reuse the established semantic component roles in all new diagram mathematics.
# Only diagram blocks are touched; original mathematics remains byte-for-byte.
import re
def semanticize(match):
    text=match.group(0)
    # Existing explicit role wrappers remain intact. Plain symbolic expressions
    # in the added prose/maps receive their component roles in math mode.
    def math_roles(m):
        expr=m.group(1)
        if '\\Ctwo' in expr or '\\HL' in expr: return m.group(0)
        tokens=[(r'\\mathrm\{MoE\}(?:_\{[^}]+\}|_[AB])?', 'MoE'),
                (r'\\mathrm\{SE\}(?:_\{[^}]+\}|_[AB])?', 'SE'),
                (r'\\bar\{x\}', 'Point'), (r'\\sigma', 'SD'),
                (r'z(?:_[AB])?\^\*', 'Critical'),
                (r'(?<![A-Za-z\\])n(?:_\{[^}]+\}|_[ABi])?(?![A-Za-z])','Size'),
                (r'(?<![A-Za-z\\])C(?![A-Za-z_])','Confidence'),
                (r'(?<![A-Za-z\\])[LU](?:_i)?(?![A-Za-z])','Endpoint'),
                (r'(?<![A-Za-z\\])W(?:_i)?(?![A-Za-z])','Width')]
        # Placeholders prevent replacing letters inside inserted macro names.
        saved=[]
        for pat,role in tokens:
            def wrap(t):
                saved.append(H(role,t.group(0)))
                return f'@@{len(saved)-1}@@'
            expr=re.sub(pat,wrap,expr)
        for i,val in enumerate(saved): expr=expr.replace(f'@@{i}@@',val)
        return '$'+expr+'$'
    return re.sub(r'\$([^$]+)\$',math_roles,text)
s=re.sub(r'% BEGIN C3 DIAGRAMS:.*?% END C3 DIAGRAMS:[^\n]*',semanticize,s,flags=re.S)
# Keep each panel heading with its diagram; the body stays at normal size.
s = re.sub(r'(\\par\\medskip\\noindent\\textbf\{[^\n]+\}\\par\n)(\\begin\{PracticeProcedure\}.*?\\end\{PracticeProcedure\})',
           lambda m: '\\par\\noindent\\begin{minipage}{\\linewidth}\n' + m.group(1) + m.group(2) + '\n\\end{minipage}\\par\n', s, flags=re.S)
s = s.replace('lane height=36mm,heading height=16mm]{c3-results}',
              'lane height=42mm,heading height=16mm]{c3-results}')
# Local wrapping preserves the reference's words, symbols and four columns.
s=s.replace(r'$\CtwoSE{\mathrm{SE}}(\CtwoSize{n})$ &',
            r'$\CtwoSE{\mathrm{SE}}$\newline$(\CtwoSize{n})$ &')
s=s.replace(r'$\CtwoMoE{\mathrm{MoE}}(\CtwoSize{n},\CtwoConfidence{C})$ &',
            r'$\CtwoMoE{\mathrm{MoE}}$\newline$(\CtwoSize{n},\CtwoConfidence{C})$ &')
s=s.replace(r'$\HLCriticalValue{\Phi^{-1}}(\HLCumulativeProbability{p})$ &',
            r'$\HLCriticalValue{\Phi^{-1}}$\newline$(\HLCumulativeProbability{p})$ &')
s=s.replace(r'\HLCumulativeProbability{Left-tail input} &',
            r'\HLCumulativeProbability{Left-tail}\newline\HLCumulativeProbability{input} &')
s=s.replace('lane height=36mm,heading height=22mm]{c3-comparison-results}{2}',
            'lane height=42mm,heading height=22mm]{c3-comparison-results}{2}')
s=s.replace(r'\CtwoSE{Standard error as a function}',r'\CtwoSE{Standard error}\newline\CtwoSE{as a function}')
s=s.replace(r'\CtwoCritical{Critical-value function}',r'\CtwoCritical{Critical-value}\newline\CtwoCritical{function}')
s=s.replace(r'\HLCumulativeProbability{Normal cumulative area}',r'\HLCumulativeProbability{Normal}\newline\HLCumulativeProbability{cumulative area}')
s=s.replace(r'\HLCriticalValue{Inverse normal function}',r'\HLCriticalValue{Inverse normal}\newline\HLCriticalValue{function}')
# Relations stay outside role strokes; quantities and their values retain
# the same role. No changes to the shared highlight renderer are required.
s=re.sub(r'\\Ctwo(SD|Point|Size|Critical)\{(\\sigma|\\bar\{x\}|n|z\^\*)=([0-9.]+)\}',
         lambda m: H(m[1],m[2])+'='+H(m[1],m[3]),s)
s=s.replace(r'\CtwoMoE{\mathrm{MoE}}_i',r'\CtwoMoE{\mathrm{MoE}_i}')
s=re.sub(r'\\CtwoSE\{\\mathrm\{SE\}=([0-9.]+)\}',
         lambda m: H('SE',r'\mathrm{SE}')+'='+H('SE',m[1]),s)
target.write_text(s,encoding='utf-8',newline='\n')
print('Integrated',s.count('\\begin{PracticeProcedure}'),'diagrams; original source retained in task temporary directory.')
