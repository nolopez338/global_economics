from pathlib import Path
import re
root=Path.cwd()
out=root/'book/grade11/term_2/3-slides/G11_T2_L1_C4_slides.tex'
starter=(root/'.agents/skills/global-economics-slides/assets/beamer_starter.tex').read_text()
pre=starter.split('% Define source-derived role colors')[0]
renderer=starter[starter.index('\\newlength{\\GEHighlightVerticalPadding}'):starter.index('% When qualifying processes')]
colors={'PopulationMean':'FF765C','SampleMean':'9BDD36','PopulationSD':'E42134','SampleSD':'189338','ObservationCount':'173B17','Confidence':'55C8F0','CriticalValue':'2648BB','StandardError':'F4D94B','MarginOfError':'F28A18','ModelControl':'ED9DAA','Value':'FFBB55','Second':'8FD49A','Third':'F1DA55'}
pre+=renderer
for name,c in colors.items():
    macro='GTenHL'+name if name in ['Value','Second','Third'] else 'HL'+name
    pre+=f'\\definecolor{{Role{name}}}{{HTML}}{{{c}}}\n\\newcommand{{\\{macro}}}[1]{{\\GEHighlight{{Role{name}}}{{#1}}}}\n'
pre+=r'''
\colorlet{RoleBounds}{RoleMarginOfError!45!white}
\colorlet{RoleWidth}{RoleMarginOfError!45!black}
\colorlet{RoleTail}{RoleConfidence!55!RoleCriticalValue}
\newcommand{\HLIntervalBounds}[1]{\GEHighlight{RoleBounds}{#1}}
\newcommand{\HLIntervalWidth}[1]{\GEHighlight{RoleWidth}{#1}}
\newcommand{\HLTailArea}[1]{\GEHighlight{RoleTail}{#1}}
\newcommand{\M}{\HLMarginOfError{\mathrm{MoE}}}
\newcommand{\R}{\HLMarginOfError{\mathrm{MoE}_0}}
\newcommand{\N}{\HLObservationCount{n}}
\newcommand{\Z}{\HLCriticalValue{z^*}}
\newcommand{\Samp}{\HLSampleSD{s}}
\newcommand{\Width}{\HLIntervalWidth{W}}
\newcommand{\Mean}{\HLSampleMean{\bar x}}
\newcommand{\Pop}{\HLPopulationSD{\sigma}}
\newcommand{\Penalty}{\GTenHLThird{b}(e^{\M/\R}-1)}
\newcommand{\Cost}{\GTenHLValue{T}=\GTenHLSecond{a}\N+\Penalty}
\newif\ifGEMapComplete
\newif\ifGEInMap
\newcommand{\Reveal}[2]{\ifGEInMap #2\else\visible<#1->{#2}\fi}
'''
pre+=(root/'.agents/skills/math-summary-diagrams-slides/assets/beamer_process_maps.tex').read_text()
practice=(root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex').read_text()
table=practice.split('Symbol or notation & Concept & Brief meaning\\\\\\midrule')[1].split('\\bottomrule')[0]
rows=[x.strip() for x in table.split('\\\\') if x.strip()]
assert len(rows)==16
rows=[x.replace('{E_0}',r'{\mathrm{MoE}_0}').replace('{E}',r'{\mathrm{MoE}}').replace('Known variability in Stages 1 and 2.','Known variability in Task 1.').replace(r'$\GTenHLThird{P}$; $\GTenHLThird{b}$',r'$\GTenHLThird{b}(e^{\M/\R}-1)$; $\GTenHLThird{b}$') for x in rows]
rows[9]=rows[9].replace(r'$\HLIntervalBounds{L},\HLIntervalBounds{U}$',r'$\HLIntervalBounds{\mathrm{CI}}=[\HLIntervalBounds{L},\HLIntervalBounds{U}]$')
pre+='\n% Resolved local opening legend: practice lines 125--149, 16 rows, no filtering.\n% Registry G11-T2-C4 provides role dependencies; actual renderer is the local tabularx.\n% Dependencies: graphs/highlights -> highlights/{palette,renderer,roles};\n% graphs/specific_highlights -> registry roles; CoordinatedTermTwoPalette aliases.\n% Adaptations: E/E_0 -> MoE/MoE_0; penalty shorthand -> direct expression,\n% retaining tertiary b/cost treatment and margin-colored ratio; known SD Task 1 only.\n% CI notation added to bounds; original row order, concepts and meanings retained.\n'
for i,row in enumerate(rows):
    a,b,c=row.split(' & ')
    pre+='\\newcommand{\\LegendRow'+chr(65+i)+'}[1]{#1{'+a+'}{'+b+'}{'+c+'}}\n'
pre+=r'''
\newcommand{\TeachRow}[3]{#1&#2&#3\\[2pt]}
\newcommand{\RecapRow}[3]{#1&#2\\[1pt]}
\newcommand{\TeachTable}[1]{\small\begin{tabularx}{\linewidth}{@{}p{.29\linewidth}p{.26\linewidth}X@{}}\toprule
\textbf{Symbol or notation}&\textbf{Concept}&\textbf{Brief meaning}\\\midrule #1\bottomrule\end{tabularx}}
\newcommand{\RecapTable}[1]{\small\begin{tabularx}{\linewidth}{@{}p{.48\linewidth}X@{}}\toprule
\textbf{Symbol or notation}&\textbf{Concept}\\\midrule #1\bottomrule\end{tabularx}}
'''
frames=[]; content={}
def frame(id,title,body): frames.append((id,title,body))
def lesson(id,title,body):
    content[id]=(title,body)
    frame(id,title,'\\Content'+id)
def mapframe(id,title,ids,groups=None):
    macro='Map'+id.replace('Open','').replace('Close','')
    if macro not in maps:
        maps[macro]=(ids,groups)
    frame(id,title,('\\GEMapCompletefalse' if 'Open' in id else '\\GEMapCompletetrue')+'\\GEInMaptrue\\'+macro)
maps={}
frame('Title','',r'\titlepage')
for i in range(4): frame('Legend'+str(i),'Highlight legend '+str(i+1)+' / 4',r'\TeachTable{'+''.join('\\LegendRow'+chr(65+j)+r'{\TeachRow}' for j in range(i*4,i*4+4))+'}')
frame('Recap','Highlight legend recap',r'\begin{columns}[T]\begin{column}{.485\textwidth}\RecapTable{'+''.join('\\LegendRow'+chr(65+j)+r'{\RecapRow}' for j in range(8))+r'}\end{column}\begin{column}{.485\textwidth}\RecapTable{'+''.join('\\LegendRow'+chr(65+j)+r'{\RecapRow}' for j in range(8,16))+r'}\end{column}\end{columns}')
frame('Context','Worked example 1: Solar-service monthly fees',r'''A solar-service cooperative estimates the \HLPopulationMean{population mean} monthly maintenance fee per household.
\medskip
Samples are random with independent observations; the normal model for the sample mean applies. All data are hypothetical; intervals are two-sided.
\medskip
All means, endpoints, margins and SDs are in USD per household. Study costs are in USD.
\medskip
Task 1 uses known $\Pop$. Task 2 is an approximate sample-SD extension; its four studies are independent of one another and of the offered studies.''')
frame('QuestionOne','Task 1: Choose the cheapest offered study',r'''Keep $\Mean=\HLSampleMean{96}$ and known $\Pop=\HLPopulationSD{24}$ fixed.
\[\N\in\{\HLObservationCount{36},\HLObservationCount{100},\HLObservationCount{144},\HLObservationCount{196}\},\qquad
\HLConfidence{C}=\HLConfidence{95\%},\quad \Z=\HLCriticalValue{1.96}.\]
Only these four combinations are offered.
\medskip
Tabulate $\N$, confidence, $\M$, $\mathrm{CI}=[L,U]$, collection cost, uncertainty penalty and total cost. Then give the cheapest offered sample size, confidence level and total cost.''')
one=['Model','Interval','AllIntervals','CostStep','AllCosts','Choose']
mapframe('TaskOneOpen','Task 1: route through the decision',one,[5,1])
mapframe('ComputeOpen','Intervals and costs: overview',one[:5])
lesson('Model','1. Set up the interval and cost model',r'''How do measurement uncertainty and monetary cost connect?
\Reveal{2}{\[\HLStandardError{\mathrm{SE}}=\frac{\Pop}{\sqrt{\N}},\qquad \M=\Z\,\HLStandardError{\mathrm{SE}}.\]
\[\HLIntervalBounds{\mathrm{CI}}=[\Mean-\M,\Mean+\M].\]}
\Reveal{3}{\[\Cost.\]
$\GTenHLSecond{a}=\GTenHLSecond{3}$ USD per observation; $\GTenHLThird{b}=\GTenHLThird{400}$ USD;
$\R=\HLMarginOfError{4}$ USD per household. All three parameters are positive.}
\Reveal{4}{\medskip $\M/\R$ is dimensionless: both margins have units USD per household, which cancel. Thus $e^{\M/\R}$ is valid; $e\approx2.71828$. Both cost terms and $\GTenHLValue{T}$ are in USD.}''')
lesson('Interval','2. Construct the interval for 36 households',r'''What are the standard error, margin and endpoints for $\N=\HLObservationCount{36}$?
\Reveal{2}{\[\HLTailArea{\alpha}=1-\HLConfidence{0.95}=\HLTailArea{0.05},\qquad
\HLStandardError{\mathrm{SE}}=\frac{\HLPopulationSD{24}}{\sqrt{\HLObservationCount{36}}}=\frac{\HLPopulationSD{24}}{6}=\HLStandardError{4}.\]}
\Reveal{3}{\[\M=\HLCriticalValue{1.96}(\HLStandardError{4})=\HLMarginOfError{7.84}.\]}
\Reveal{4}{\[\begin{aligned} \HLIntervalBounds{L}&=\HLSampleMean{96}-\HLMarginOfError{7.84}=\HLIntervalBounds{88.16},\\
\HLIntervalBounds{U}&=\HLSampleMean{96}+\HLMarginOfError{7.84}=\HLIntervalBounds{103.84}.\end{aligned}\]
The interval is $\HLIntervalBounds{\mathrm{CI}}=[\HLIntervalBounds{88.16},\HLIntervalBounds{103.84}]$ USD per household.}''')
lesson('AllIntervals','3. Compare all four intervals',r'''Apply $\M=\Z\Pop/\sqrt{\N}$ and $\mathrm{CI}=[\Mean-\M,\Mean+\M]$ to each offer.
\Reveal{2}{\begin{center}\begin{tabular}{rrrr}\toprule
$\N$&$\HLConfidence{C}$&$\M$&$\HLIntervalBounds{\mathrm{CI}=[L,U]}$\\\midrule
\HLObservationCount{36}&\HLConfidence{95\%}&\HLMarginOfError{7.8400}&$[\HLIntervalBounds{88.1600},\HLIntervalBounds{103.8400}]$\\
\HLObservationCount{100}&\HLConfidence{95\%}&\HLMarginOfError{4.7040}&$[\HLIntervalBounds{91.2960},\HLIntervalBounds{100.7040}]$\\
\HLObservationCount{144}&\HLConfidence{95\%}&\HLMarginOfError{3.9200}&$[\HLIntervalBounds{92.0800},\HLIntervalBounds{99.9200}]$\\
\HLObservationCount{196}&\HLConfidence{95\%}&\HLMarginOfError{3.3600}&$[\HLIntervalBounds{92.6400},\HLIntervalBounds{99.3600}]$\\\bottomrule
\end{tabular}\end{center}
Margins and endpoints are in USD per household.}
\Reveal{3}{\medskip The center remains $\Mean=\HLSampleMean{96}$; larger samples reduce the margin. Use the supplied construction cutoff and show calculated intervals to four decimals where needed.}''')
lesson('CostStep','4. Calculate the cost for 36 households',r'''How much does the first offered study cost?
\Reveal{2}{\[\GTenHLSecond{a}\N=\GTenHLSecond{3}(\HLObservationCount{36})=\GTenHLSecond{108}\ \text{USD}.\]}
\Reveal{3}{\[\Penalty=\GTenHLThird{400}(e^{\HLMarginOfError{7.84}/\HLMarginOfError{4}}-1)
\approx\GTenHLThird{2439.73}\ \text{USD}.\]}
\Reveal{4}{\[\begin{aligned}\GTenHLValue{T}&=\GTenHLSecond{3}(\HLObservationCount{36})+\GTenHLThird{400}(e^{\HLMarginOfError{7.84}/\HLMarginOfError{4}}-1)\\
&\approx\GTenHLSecond{108}+\GTenHLThird{2439.73}=\GTenHLValue{2547.73}\ \text{USD}.\end{aligned}\]
Use unrounded values for comparisons; display costs to two decimals.}''')
lesson('AllCosts','5. Compare the complete costs',r'''Repeat the full model $\Cost$ for all four offers.
\Reveal{2}{\begin{center}\begin{tabular}{rrrr}\toprule
$\N$&$\GTenHLSecond{a}\N$&$\Penalty$&$\GTenHLValue{T}$\\\midrule
\HLObservationCount{36}&\GTenHLSecond{108.00}&\GTenHLThird{2439.73}&\GTenHLValue{2547.73}\\
\HLObservationCount{100}&\GTenHLSecond{300.00}&\GTenHLThird{896.55}&\GTenHLValue{1196.55}\\
\HLObservationCount{144}&\GTenHLSecond{432.00}&\GTenHLThird{665.78}&\GTenHLValue{1097.78}\\
\HLObservationCount{196}&\GTenHLSecond{588.00}&\GTenHLThird{526.55}&\GTenHLValue{1114.55}\\\bottomrule
\end{tabular}\end{center}
All cost columns are in USD; all offers use $\HLConfidence{95\%}$ confidence.}
\Reveal{3}{\medskip Collection cost rises with sample size; the uncertainty penalty falls as the margin decreases. Compare the totals to make the decision.}''')
mapframe('ComputeClose','Intervals and costs: summary',one[:5])
lesson('Choose','6. Choose the cheapest offer',r'''Which of the four offered studies has the lowest total cost?
\Reveal{2}{\medskip Choose $\N=\HLObservationCount{144}$ households at $\HLConfidence{95\%}$ confidence,
with $\GTenHLValue{T}\approx\GTenHLValue{1097.78}$ USD.}
\Reveal{3}{\medskip Its interval is $\HLIntervalBounds{\mathrm{CI}}=[\HLIntervalBounds{92.0800},\HLIntervalBounds{99.9200}]$ USD per household.
\medskip
This is the cheapest of the four offered combinations.}''')
mapframe('TaskOneClose','Task 1: combined decision map',one,[5,1])
frame('QuestionTwo','Task 2: Compare estimated variability and width',r'''Four independent studies use $\Samp$ in place of $\Pop$ in an approximate normal construction. Endpoints are exact for the supplied cutoffs and sample SDs.
\begin{center}\begin{tabular}{clll}\toprule
Study&$\HLIntervalBounds{\mathrm{CI}=[L,U]}$&$\N$&Construction information\\\midrule
A&$[\HLIntervalBounds{89.42},\HLIntervalBounds{102.58}]$&\HLObservationCount{36}&$\HLConfidence{C}=\HLConfidence{90\%}$; $\Z=\HLCriticalValue{1.645}$\\
B&$[\HLIntervalBounds{91.14},\HLIntervalBounds{104.86}]$&\HLObservationCount{36}&$\HLTailArea{\alpha}=\HLTailArea{0.05}$; $\Z=\HLCriticalValue{1.96}$\\
C&$[\HLIntervalBounds{88.2425},\HLIntervalBounds{99.7575}]$&\HLObservationCount{144}&$\HLConfidence{C}=\HLConfidence{90\%}$; $\Z=\HLCriticalValue{1.645}$\\
D&$[\HLIntervalBounds{92.1},\HLIntervalBounds{101.9}]$&\HLObservationCount{144}&$\HLTailArea{\alpha}=\HLTailArea{0.05}$; $\Z=\HLCriticalValue{1.96}$\\\bottomrule
\end{tabular}\end{center}
Intervals are in USD per household. Tabulate $\M,\Samp,\Width$; identify the largest estimated variability and, separately, the widest interval.''')
two=['Recover','StudyA','AllStudies','Compare']
mapframe('TaskTwoOpen','Task 2: route through the comparisons',two,[3,1])
mapframe('RecoverOpen','Recover sample SD and width: overview',two[:3])
lesson('Recover','1. Recover the two different quantities',r'''How can the endpoints recover estimated spread and full interval width?
\Reveal{2}{\[\M=\frac{\HLIntervalBounds{U}-\HLIntervalBounds{L}}{2},\qquad
\M\approx\frac{\Z\Samp}{\sqrt{\N}}.\]}
\Reveal{3}{\[\Samp\approx\frac{\M\sqrt{\N}}{\Z},\qquad
\Width=\HLIntervalBounds{U}-\HLIntervalBounds{L}=2\M.\]}
\Reveal{4}{\medskip $\Samp$ estimates sample variability; $\Width$ measures the full distance between the interval endpoints. Both use USD per household. These recovered sample SDs are distinct from the known population SD in Task 1.}''')
lesson('StudyA','2. Work through study A',r'''For A: $\mathrm{CI}=[\HLIntervalBounds{89.42},\HLIntervalBounds{102.58}]$,
$\N=\HLObservationCount{36}$ and $\Z=\HLCriticalValue{1.645}$. What are $\M,\Samp,\Width$?
\Reveal{2}{\[\M=\frac{\HLIntervalBounds{102.58}-\HLIntervalBounds{89.42}}{2}=\HLMarginOfError{6.58}.\]}
\Reveal{3}{\[\Samp\approx\frac{\HLMarginOfError{6.58}\sqrt{\HLObservationCount{36}}}{\HLCriticalValue{1.645}}=\HLSampleSD{24}.\]}
\Reveal{4}{\[\Width=\HLIntervalBounds{102.58}-\HLIntervalBounds{89.42}=\HLIntervalWidth{13.16}.\]
All three results are in USD per household.}''')
lesson('AllStudies','3. Recover all four studies',r'''Apply the same endpoint and construction formulas independently to A--D.
\Reveal{2}{\begin{center}\begin{tabular}{crrr}\toprule
Study&$\M$&$\Samp\approx\M\sqrt{\N}/\Z$&$\Width$\\\midrule
A&\HLMarginOfError{6.58}&\HLSampleSD{24}&\HLIntervalWidth{13.16}\\
B&\HLMarginOfError{6.86}&\HLSampleSD{21}&\HLIntervalWidth{13.72}\\
C&\HLMarginOfError{5.7575}&\HLSampleSD{42}&\HLIntervalWidth{11.515}\\
D&\HLMarginOfError{4.9}&\HLSampleSD{30}&\HLIntervalWidth{9.8}\\\bottomrule
\end{tabular}\end{center}
All calculated columns are in USD per household.}
\Reveal{3}{\medskip Each estimate uses its own sample size and supplied cutoff. Compare the sample-SD column and width column separately.}''')
mapframe('RecoverClose','Recover sample SD and width: summary',two[:3])
lesson('Compare','4. Make the two comparisons separately',r'''Which study has the largest estimated sample variability? Which has the widest interval?
\Reveal{2}{\medskip Study C has the largest sample SD: $\Samp\approx\HLSampleSD{42}$ USD per household.}
\Reveal{3}{\medskip Study B has the widest interval: $\Width=\HLIntervalWidth{13.72}$ USD per household.}
\Reveal{4}{\medskip The answers measure different features:
\[\Width\approx\frac{2\Z\Samp}{\sqrt{\N}}.\]
Width reflects sample size and the construction cutoff as well as estimated sample spread.}''')
mapframe('TaskTwoClose','Task 2: combined comparison map',two,[3,1])
frame('Synthesis','What the solar-service example shows',r'''At fixed confidence and known population SD, compare the full cost model across the offered sample sizes.
\[\Cost.\]
The cheapest offer is $\N=\HLObservationCount{144}$ households at $\HLConfidence{95\%}$ confidence, costing about $\GTenHLValue{1097.78}$ USD.
\medskip
Estimated sample variability and interval width answer different questions: C has the largest $\Samp$ ($\HLSampleSD{42}$); B has the largest $\Width$ ($\HLIntervalWidth{13.72}$), both in USD per household.''')
for id,(title,body) in content.items(): pre+='\\newcommand{\\Content'+id+'}{'+body+'}\n'
for macro,(ids,groups) in maps.items():
    # Six nodes in two rows at most; fixed geometry shared by both states.
    pre+='\\newcommand{\\'+macro+'}{\\centering\\begin{tikzpicture}[x=1cm,y=1cm]\n'
    for i,id in enumerate(ids):
        x=(i%3)*4.65; y=-(i//3)*3.05
        title=content[id][0].split('. ',1)[-1]
        short={'Model':'Model','Interval':'36 households','AllIntervals':'All intervals','CostStep':'First cost','AllCosts':'All costs','Choose':'Cheapest offer','Recover':'Formulas','StudyA':'Study A','AllStudies':'All studies','Compare':'Compare'}[id]
        pre+=f'\\GEProcessNode{{n{i}}}{{({x},{y})}}{{{i+1}. {short}}}{{37mm}}{{16mm}}{{\\ifGEMapComplete\\Content{id}\\else {title}.\\par [Calculation and result pending]\\fi}}\n'
    if ids[0]=='Model':
        pre+=r'''\draw[ge process arrow] (n0.east)--(n1.west);
\draw[ge process arrow] (n1.east)--(n2.west);
\draw[ge process arrow] (n1.south)--++(0,-.35)-| (n3-heading.north);
\draw[ge process arrow] (n2.south)--++(0,-.65)-| (n4-heading.north);
\draw[ge process arrow] (n3.east)--(n4.west);
'''
        if len(ids)==6: pre+=r'\draw[ge process arrow] (n4.east)--(n5.west);'+'\n'
    else:
        for i in range(len(ids)-1):
            if i%3!=2: pre+=f'\\draw[ge process arrow] (n{i}.east)--(n{i+1}.west);\n'
            else: pre+=f'\\draw[ge process arrow] (n{i}.south)--++(0,-.5)-| (n{i+1}-heading.north);\n'
    if groups:
        pre+='\\begin{scope}[on background layer]\n'
        start=0
        for j,num in enumerate(groups):
            fit=''.join(f'(n{k})(n{k}-heading)' for k in range(start,start+num))
            # One L-shaped rounded background for the five-node first subtask.
            if num==5:
                pre+=r'\path[ge process group] (-2.2,1.5)--(11.5,1.5)--(11.5,-1.15)--(6.85,-1.15)--(6.85,-4.2)--(-2.2,-4.2)--cycle;'+'\n'
                start+=num
                continue
            indices=list(range(start,start+num))
            for row in sorted(set(k//3 for k in indices)):
                f=''.join(f'(n{k})(n{k}-heading)' for k in indices if k//3==row)
                pre+=f'\\node[ge process group,inner sep=2mm,fit={f}] {{}};\n'
            start+=num
        pre+='\\end{scope}\n'
    pre+='\\end{tikzpicture}\n}\n'
criterion='Constructs confidence intervals for a population mean with known variance using the normal distribution, applying them to contexts such as average income, average investment return, or average price level.'
pre+=r'\title{Confidence intervals:\\study costs and variability}'+'\n'+r'\subtitle{Global Economics | Grade 11 | Term 2 | Lesson 1 | 2026--2027}'+'\n'+r'\author{}\date{}'+'\n'+r'\newcommand{\GEOfficialCriterion}{\textbf{C4} '+criterion+'}\n'
pre+=starter[starter.index('\\setbeamertemplate{title page}'):starter.index('\\begin{document}')]
pre+='''
% SOURCE MAP: classroom .../2-class_activities/G11_T2_L1_C4_classroom_activity.tex
% selected boundary: Worked example 1, Solar-service monthly fees, before Guided Example.
% Practice .../1-practice_activities/G11_T2_L1_C4_practice.tex: opening legend only.
% Prerequisites: classroom Equations and basic procedure; all selected solutions inline.
% No guided/independent/practice example or removed report task is imported.
% Process membership (teaching order): Model, Interval, AllIntervals, CostStep, AllCosts, Choose.
% Dependencies: Model->Interval; Interval->{AllIntervals,CostStep};
% {AllIntervals,CostStep}->AllCosts->Choose. Tables and first-cost branch join.
% Intervals/costs subtask: first five frames; choice subtask: Choose (single frame).
% TaskTwo Recover->StudyA->AllStudies->Compare; recovery subtask first three,
% separate-comparisons subtask Compare (single frame). Known-entry values appear in
% preceding question frames. Overview placeholders conceal every computed result.
% Same Content fragments render full instruction and completed native miniatures.
% Each whole-task overview matches its combined closing map; subtask pair brackets
% instruction immediately. Combined backgrounds have exactly .20 fill opacity.
% Final assembly: four teaching legend frames -> exactly one two-block recap.
\\begin{document}
'''
for i,(id,title,body) in enumerate(frames,1):
    section='Legend' if i<=6 else ('Synthesis' if id=='Synthesis' else ('Task 2' if i>=next(k for k,x in enumerate(frames,1) if x[0]=='QuestionTwo') else 'Task 1'))
    pre+=f'% Logical frame {i}: {id}; source '+('practice local legend' if i<=6 else 'classroom worked example 1')+'\n'
    pre+='\\section{'+section+'}\n\\begin{frame}[t,label='+id+']{'+title+'}\n'+body+'\n\\end{frame}\n'
pre+='\\end{document}\n'
out.write_text(pre,encoding='utf-8')
print(out, len(frames),'logical frames')
