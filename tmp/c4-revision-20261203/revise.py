from pathlib import Path
from decimal import Decimal as D
from math import sqrt, exp, isclose
import json

root=Path(__file__).resolve().parents[2]
target=root/'book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex'
old=target.read_text(encoding='utf-8')
header=old[:old.index(r'{\centering {\Large')]
header+=r'''\newcommand{\subtaskheading}[2]{%
    \par\Needspace{4\baselineskip}\addvspace{4pt}%
    \noindent{\color{black}\textbf{\underline{#1. #2.}}}\par
    \nopagebreak[4]\smallskip}
\newcommand{\DataTable}[3]{%
    \par\begingroup\small\setlength{\tabcolsep}{4pt}%
    \setlength{\extrarowheight}{0pt}\setlength{\parskip}{0pt}%
    \renewcommand{\arraystretch}{1.16}%
    \noindent\begin{tabularx}{\linewidth}{#1}\hline
    #2\\\hline #3\end{tabularx}\par\endgroup}
'''
def f(x):
    return format(D(str(x)), 'f').rstrip('0').rstrip('.') if '.' in str(x) else str(x)
def interval(m,e): return f'[{f(m-e)},{f(m+e)}]'
levels=[(r'C=90\%',D('1.645')),(r'C=95\%',D('1.96')),(r'\alpha=0.02',D('2.326')),(r'\alpha=0.01',D('2.576'))]
cases=[
dict(title='Solar-service monthly fees',unit='USD per household',context='A solar-service cooperative estimates the population mean monthly maintenance fee per household.',m=96,sd=24,ns=[36,64,100,144,196],a=3,b=400,e0=4,zs=[('95',1.96)],counts=[36,64,100,225],minimum=100,scale=6),
dict(title='Market-stall weekly utility charges',unit='USD per stall',context='A market association estimates the population mean weekly utility charge per stall.',m=58,sd=16,ns=[36,64,100,144,196],a=2,b=300,e0=3,zs=[('95',1.96)],counts=[49,64,144,256],minimum=100,scale=3),
dict(title='Museum monthly membership spending',unit='USD per member',context='A museum estimates the population mean monthly membership spending per member.',m=42,sd=10,ns=[49,81,121,169,225],a=2,b=300,e0=2,zs=[('90',1.645)],counts=[36,100,144,225],minimum=120,scale=9),
dict(title='Cold-room daily rental charges',unit='USD per crate',context='A produce hub estimates the population mean daily cold-room rental charge per crate.',m=135,sd=30,ns=[64,100,144,196,256],a=3,b=500,e0=5,zs=[('90',1.645),('95',1.96)],counts=[64,100,144,256],minimum=100,scale=12),
dict(title='Bicycle repair invoice amounts',unit='USD per invoice',context='A repair network estimates the population mean invoice amount for bicycle repairs completed during one month.',m=210,sd=42,ns=[81,144,225,324,441],a=2,b=550,e0=6,zs=[('95',1.96),('99',2.576)],counts=[81,100,225,400],minimum=144,scale=15)
]
solutions=[]
for c in cases:
    c['reports']=[]; c['studies']=[]; c['costs']=[]
    for i,n in enumerate(c['counts']):
        z=levels[i][1]; sig=D(int(sqrt(n))*(i+2)); m=D(c['m']+[-3,4,1,-1][i]); e=z*sig/D(int(sqrt(n)))
        assert (z*sig/e)**2==n
        c['reports'].append(dict(id=str(i+1),n=n,m=m,e=e,z=z,sd=sig,iv=interval(m,e),level=levels[i][0]))
    for i,(n,mult) in enumerate([(36,4),(36,3.5),(144,7),(144,5)]):
        z=D('1.645') if i%2==0 else D('1.96'); s=D(str(mult))*c['scale']; e=z*s/D(int(sqrt(n))); m=D(c['m']+[0,2,-2,1][i])
        assert e*D(int(sqrt(n)))/z==s
        c['studies'].append(dict(id='ABCD'[i],n=n,s=s,e=e,z=z,w=2*e,iv=interval(m,e),level=r'C=90\%' if i%2==0 else r'\alpha=0.05'))
    for lev,z in c['zs']:
        for n in c['ns']:
            e=z*c['sd']/sqrt(n); p=c['b']*(exp(e/c['e0'])-1); k=c['a']*n
            c['costs'].append(dict(n=n,level=lev,z=z,e=e,L=c['m']-e,U=c['m']+e,k=k,p=p,t=k+p))
    winner=min(c['costs'],key=lambda r:r['t']); assert winner['n'] not in [c['ns'][0],c['ns'][-1]]
    assert max(c['studies'],key=lambda r:r['s'])['id']!=max(c['studies'],key=lambda r:r['w'])['id']
    solutions.append(dict(title=c['title'],costs=c['costs'],winner=winner,reports=c['reports'],eligible=[r['id'] for r in c['reports'] if r['n']>=c['minimum']],studies=c['studies']))

def intro(c):
    return c['context']+' All samples are random, observations are independent, and the normal model for the sample mean applies. Every report and study is independent; no unknown is shared across them. All means, interval endpoints, margins and SDs are in '+c['unit']+'.\n'
def costgivens(c):
    ls=[]
    for j,(l,z) in enumerate(c['zs']):
        label=f'C={l}\\%' if j==0 else r'\alpha='+('0.05' if l=='95' else '0.01')+f'\\ (C={l}\\%)'
        ls.append('$'+label+f',\\ z^*={z}'+'$')
    return (r'\textbf{Study offers.} Keep $\bar x='+str(c['m'])+r'$ and known $\sigma='+str(c['sd'])+r'$ fixed across $n\in\{'+','.join(map(str,c['ns']))+r'\}$. Use '+ ' and '.join(ls)+'. '+
            f"The cost parameters are $a={c['a']}$ USD per observation, $b={c['b']}$ USD, and $E_0={c['e0']}$ {c['unit']}. Only these "+('five' if len(c['zs'])==1 else 'ten')+' combinations are offered.\n')
def reportgivens(c):
    rows='\n'.join(f"{r['id']} & ${r['iv']}$ & $\\sigma={f(r['sd'])}$; ${r['level']}$; $z^*={r['z']}$"+r'\\\hline' for r in c['reports'])
    return (r'\textbf{Published reports (Task 2).} The review accepts every report with $n\ge '+str(c['minimum'])+r'$, the sole eligibility rule. Each known-$\sigma$ report omits $\bar x,n$; its endpoints are exact for the supplied cutoff.'+'\n'+r'\ClassroomRuledTable{.08\linewidth}{.32\linewidth}{\textbf{Report} & \textbf{Exact interval} & \textbf{Construction information}}{'+rows+'}\n')
def studygivens(c):
    rows='\n'.join(f"{r['id']} & ${r['iv']}$ & $n={r['n']}$; ${r['level']}$; $z^*={r['z']}$"+r'\\\hline' for r in c['studies'])
    return (r'\textbf{Approximate studies (Task 3).} Four separate studies used sample SD $s$ in place of $\sigma$ in the normal formula. Their intervals are statistically approximate; the endpoints are exact for their stated construction cutoffs and sample SDs.'+'\n'+r'\ClassroomRuledTable{.08\linewidth}{.32\linewidth}{\textbf{Study} & \textbf{Approximate interval} & \textbf{Construction information}}{'+rows+'}\n')

body=r'''{\centering {\Large\bfseries Confidence intervals: study costs and report comparisons\par}
Global Economics \textbar{} Grade 11 \textbar{} Term 2 \textbar{} Lesson 1\par}
\criterionbox{C4}{Constructs confidence intervals for a population mean with known variance using the normal distribution, applying them to contexts such as average income, average investment return, or average price level.}
\stageheading{Equations and basic procedure}
All data are hypothetical. Intervals are two-sided. Tasks 1 and 2 use known population SD $\sigma$; Task 3 is an approximate sample-SD extension. Confidence describes repeated-sampling coverage of the fixed population mean $\mu$.
\NotationReferenceTable{
$\mu,\bar x,n$ & Population mean, sample mean, count & $\bar x=(L+U)/2$; $n$ counts observations in one sample.\\
$\sigma,\mathrm{SE}$ & Known population SD, standard error & $\mathrm{SE}=\sigma/\sqrt n$ (Tasks 1 and 2).\\
$C,\alpha,z^*$ & Confidence, significance, cutoff & $C=1-\alpha$; $z^*=\Phi^{-1}(1-\alpha/2)$.\\
$z^*$ & Supplied construction cutoffs & 90\%: 1.645; 95\%: 1.96; 98\%: 2.326; 99\%: 2.576.\\
$E,[L,U],W$ & Margin, interval, full width & $E=z^*\sigma/\sqrt n$; $[L,U]=[\bar x-E,\bar x+E]$; $W=U-L=2E$.\\
$E,n$ & Inverse known-SD report & $E=(U-L)/2$; $n=(z^*\sigma/E)^2$.\\
$s$ & Sample SD (Task 3 only) & $s\approx E\sqrt n/z^*$; recovers estimated spread, not true $\sigma$.\\
$a,K$ & Collection rate and cost & $a>0$: currency per observation; $K=an$.\\
$b,E_0$ & Penalty scale, reference margin & $b>0$: currency; $E_0>0$: same measurement units as $E$.\\
$P,T$ & Uncertainty penalty, total cost & $P=b(\exp(E/E_0)-1)$; $T=K+P$.\\
}
The ratio $E/E_0$ is dimensionless; $\exp(t)=e^t$ with $e\approx2.71828$. Costs $K,P,T$ use the stated currency and are distinct from the measured response. Compare unrounded costs; display currency to two decimals and calculated intervals to four decimals where needed. Recovered historical counts are integers: never round them upward. Use the supplied cutoffs, including for exact inverse endpoints.
\textbf{Basic procedure}
\begin{enumerate}[label=\arabic*.,itemsep=2pt]
\item Convert $\alpha$ to $C$ where needed; identify the construction and units.
\item Calculate intervals and costs, or recover midpoint, half-width and the required count or sample SD.
\item Compare total costs, apply the minimum-count rule, and compare sample SDs and widths separately.
\end{enumerate}
\stageheading{General tasks}
\task{Task 1 --- Choose the cheapest study.}{}
\begin{enumerate}[label=\arabic*.,itemsep=1pt]
\item Tabulate $n,C,E,[L,U],K,P,T$ for all five offers, or all ten size--confidence combinations.
\item Select the cheapest offered combination, with its total cost.
\end{enumerate}
\task{Task 2 --- Screen published reports.}{}
\begin{enumerate}[label=\arabic*.,itemsep=1pt]
\item Tabulate $E,\bar x,n$ for each of the four reports.
\item List every report satisfying the minimum sample-size rule.
\end{enumerate}
\task{Task 3 --- Compare estimated variability and interval width.}{}
\begin{enumerate}[label=\arabic*.,itemsep=1pt]
\item Tabulate $E,s,W$ for each of the four approximate studies.
\item Identify separately the study with the largest sample SD and the study with the widest interval.
\end{enumerate}
\clearpage
\stageheading{Worked example}
\problemtitle{1}{Solar-service monthly fees}{Worked}
'''
c=cases[0]
body+=intro(c)+costgivens(c)+r'''
\task{Task 1 --- Choose the cheapest study.}{}
\subtaskheading{1}{Intervals and costs}
Here $C=95\%$ gives $\alpha=0.05$. For $n=36$, $\mathrm{SE}=24/6=4$ and $E=1.96(4)=7.84$ USD per household. Thus $L=96-7.84=88.16$ and $U=96+7.84=103.84$.
\[
K=3(36)=108,\qquad P=400(e^{7.84/4}-1)\approx2439.73,\qquad T\approx2547.73\ \text{USD}.
\]
The linked tables use the same $n$ in each row; all intervals are at 95\% confidence.
'''
rows='\n'.join(f"{r['n']} & {r['e']:.4f} & $[{r['L']:.4f},{r['U']:.4f}]$"+r'\\\hline' for r in c['costs'])
body+=r'\ClassroomRuledTable{.12\linewidth}{.22\linewidth}{\textbf{$n$} & \textbf{$E$ (USD/household)} & \textbf{95\% interval (USD/household)}}{'+rows+'}\n'
rows='\n'.join(f"{r['n']} & {r['k']:.2f} & {r['p']:.2f} & {r['t']:.2f}"+r'\\\hline' for r in c['costs'])
body+=r'\DataTable{|X|X|X|X|}{\textbf{$n$} & \textbf{$K$ (USD)} & \textbf{$P$ (USD)} & \textbf{$T$ (USD)}}{'+rows+'}\n'
w=solutions[0]['winner']
body+=r'\subtaskheading{2}{Cheapest offer and interpretation}'+'\n'+f"The cheapest offer is $n={w['n']}$ households at 95\\% confidence, with $T\\approx {w['t']:.2f}$ USD. "+r'''Collection cost increases with $n$, while the margin and uncertainty penalty decrease. The total first falls, then rises: the largest offer is more precise but its extra collection cost outweighs the penalty saving. The chosen interval estimates the population mean monthly fee, not individual household fees.

For each row, the midpoint is 96 and $U-L=2E$ before display rounding. For example, $103.84-88.16=15.68=2(7.84)$. A 95\% procedure covers the fixed population mean in approximately 95\% of repeated samples under the model.
\clearpage
'''
body+=reportgivens(c)+r'''\task{Task 2 --- Screen published reports.}{}
\subtaskheading{1}{Recover the report quantities}
For report 1, $\bar x=(89.71+96.29)/2=93$, $E=(96.29-89.71)/2=3.29$, and $n=(1.645(12)/3.29)^2=36$. The same inverse construction gives:
'''
rows='\n'.join(f"{r['id']} & {f(r['e'])} & {f(r['m'])} & {r['n']}"+r'\\\hline' for r in c['reports'])
body+=r'\DataTable{|X|X|X|X|}{\textbf{Report} & \textbf{$E$ (USD/household)} & \textbf{$\bar x$ (USD/household)} & \textbf{$n$}}{'+rows+'}\n'
body+=r'''\subtaskheading{2}{Eligible reports}
Reports 3 and 4 meet $n\ge100$; reports 1 and 2 do not. The sample means play no part in this decision. These are recovered historical counts, not new design targets, so no upward rounding is used. Eligibility under this rule alone does not establish scientific validity.

Endpoint reconstruction gives $93\pm3.29$, $100\pm5.88$, $97\pm9.304$, and $95\pm12.88$, respectively, reproducing all four published intervals.
'''
body+=studygivens(c)+r'''\task{Task 3 --- Compare estimated variability and interval width.}{}
\subtaskheading{1}{Recover sample SD and full width}
For A, $E=(102.58-89.42)/2=6.58$, so $s\approx6.58\sqrt{36}/1.645=24$ and $W=102.58-89.42=13.16$ USD per household.
'''
rows='\n'.join(f"{r['id']} & {f(r['e'])} & {f(r['s'])} & {f(r['w'])}"+r'\\\hline' for r in c['studies'])
body+=r'\DataTable{|X|X|X|X|}{\textbf{Study} & \textbf{$E$} & \textbf{$s$} & \textbf{$W$}}{'+rows+'}\n'
body+=r'''All three numerical columns are in USD per household. Substitution into $E\approx z^*s/\sqrt n$ reproduces margins $6.58,6.86,5.7575,4.9$; each interval's midpoint plus/minus its margin reproduces its stated endpoints.
\subtaskheading{2}{Separate comparisons}
Study C has the largest sample SD, $s\approx42$ USD per household. Study B has the widest interval, $W=13.72$ USD per household. Width depends on $n$ and $z^*$ as well as $s$; C's larger sample reduces its width despite its greater estimated spread. These recovered SDs are sample estimates used in an approximate normal construction, not known population SDs as in Tasks 1 and 2.
\clearpage
\begingroup
\newcommand{\guidedresponsebox}[2][12mm]{%
\tikz[baseline=(answer.base)]{\node[fill=black!1,draw=black!25,line width=.3pt,
rounded corners=2mm,inner sep=0pt,outer sep=0pt,minimum width=#2,minimum height=#1]
(answer) {\phantom{0}};}}
\stageheading{Guided Example}
\problemtitle{2}{Market-stall weekly utility charges}{Guided}
'''
c=cases[1]
body+=intro(c)+costgivens(c)+r'''
\task{Task 1 --- Choose the cheapest study.}{}
\subtaskheading{1}{Intervals and costs}
Complete the two linked tables at 95\% confidence. Use $E=1.96(16)/\sqrt n$, $K=2n$ and $P=300(e^{E/3}-1)$.
\ClassroomRuledTable{.08\linewidth}{.28\linewidth}{\textbf{$n$} & \textbf{$E$ (USD/stall)} & \textbf{95\% interval (USD/stall)}}{
'''
body+='\n'.join(f"{n} & \\guidedresponsebox[15mm]{{\\dimexpr\\linewidth-1pt\\relax}} & \\guidedresponsebox[15mm]{{\\dimexpr\\linewidth-1pt\\relax}}"+r'\\\hline' for n in c['ns'])+'}\n'
body+=r'\DataTable{|p{.08\linewidth}|X|X|X|}{\textbf{$n$} & \textbf{$K$ (USD)} & \textbf{$P$ (USD)} & \textbf{$T$ (USD)}}{'
body+='\n'.join(f"{n} & "+' & '.join([r'\guidedresponsebox[19mm]{\dimexpr\linewidth-1pt\relax}']*3)+r'\\\hline' for n in c['ns'])+'}\n'
body+=r'''\subtaskheading{2}{Cheapest offer}
Record the chosen $n$, confidence level and total cost (USD).
\par\noindent\guidedresponsebox[18mm]{\dimexpr\linewidth-1pt\relax}
\clearpage
'''
body+=reportgivens(c)+r'''\task{Task 2 --- Screen published reports.}{}
\subtaskheading{1}{Recover the report quantities}
Complete $E=(U-L)/2$, $\bar x=(L+U)/2$, and $n=(z^*\sigma/E)^2$ for each report. Means and margins are in USD per stall.
\DataTable{|p{.08\linewidth}|X|X|X|}{\textbf{Report} & \textbf{$E$} & \textbf{$\bar x$} & \textbf{$n$}}{
'''
body+='\n'.join(str(i)+' & '+' & '.join([r'\guidedresponsebox[17mm]{\dimexpr\linewidth-1pt\relax}']*3)+r'\\\hline' for i in range(1,5))+'}\n'
body+=r'''\subtaskheading{2}{Eligible reports}
List all report IDs meeting the minimum count.
\par\noindent\guidedresponsebox[16mm]{\dimexpr\linewidth-1pt\relax}
\clearpage
'''
body+=studygivens(c)+r'''\task{Task 3 --- Compare estimated variability and interval width.}{}
\subtaskheading{1}{Recover sample SD and full width}
Complete $E=(U-L)/2$, $s\approx E\sqrt n/z^*$, and $W=U-L$. All three numerical columns use USD per stall.
\DataTable{|p{.08\linewidth}|X|X|X|}{\textbf{Study} & \textbf{$E$} & \textbf{$s$} & \textbf{$W$}}{
'''
body+='\n'.join(i+' & '+' & '.join([r'\guidedresponsebox[23mm]{\dimexpr\linewidth-1pt\relax}']*3)+r'\\\hline' for i in 'ABCD')+'}\n'
body+=r'''\subtaskheading{2}{Separate comparisons}
Record the study ID and sample SD for the largest estimated variability; record separately the study ID and width for the widest interval.
\par\noindent\guidedresponsebox[28mm]{\dimexpr\linewidth-1pt\relax}
\par\clearpage
\endgroup
\stageheading{Independent Practice}
'''
for i,c in enumerate(cases[2:],3):
    body+=r'\Needspace{42\baselineskip}'+'\n'+rf"\problemtitle{{{i}}}{{{c['title']}}}{{{'Core' if i==3 else 'Two confidence levels'}}}"+'\n'
    body+=intro(c)+costgivens(c)+reportgivens(c)+studygivens(c)
body+=r'\par\clearpage'+'\n'+r'\endgroup'+'\n'+r'\end{document}'+'\n'
target.write_text(header+body,encoding='utf-8')
(Path(__file__).parent/'private-mathematics.json').write_text(json.dumps(solutions,default=str,indent=2),encoding='utf-8')
for s in solutions:
    print(s['title'], 'winner',s['winner']['n'],s['winner']['level'],round(s['winner']['t'],2),'eligible',s['eligible'])

