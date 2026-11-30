from pathlib import Path
from fractions import Fraction as F
from math import comb, ceil, floor, lcm
import re, json

root = Path(__file__).resolve().parents[2]
out = root/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex'
original = (Path(__file__).parent/'original.tex').read_text(encoding='utf-8')
s = original
def block(x):
    # Keep each activity-specific panel heading with its nonbreaking picture.
    pattern=r'(\\phantomsection(?:\\label\{[^}]+\})?\\textbf\{([^}\n]*)\}\\par\n)(.*?)(\\begin\{PracticeProcedure\}\[([^]]*)\]\{[^}]+\}\{(\d+)\})'
    def reserve(m):
        h=int(re.search(r'lane height=(\d+)mm',m[5])[1])
        needed=17+4+int(m[6])*h+12+ceil(len(m[3])/110)*5
        if 'Expectation family, Panel 2' in m[2]: needed+=45
        return rf'\Needspace{{{min(245,needed)}mm}}'+'\n'+m[1]+m[3]+m[4]
    x=re.sub(pattern,reserve,x,flags=re.S)
    return '\n% BEGIN C4 PROCEDURE DIAGRAMS\n'+x.strip()+'\n% END C4 PROCEDURE DIAGRAMS\n'
def tex(x):
    x=F(x)
    return str(x.numerator) if x.denominator==1 else rf'\frac{{{x.numerator}}}{{{x.denominator}}}'
def hl(role,x): return '\\'+role+'{'+str(x)+'}'
def math(x): return '$'+x+'$'
def money(x): return hl('Money',x)
def ev(x): return hl('ExpectedValue',x)
def prob(x): return hl('HLProbability',x)
def rule(a,b,var='X'):
    return money(a)+('+' if b>0 else '-')+money(abs(b))+hl('Count',var)
def cell(stage,lane,content): return rf'\PPCell{{{stage}}}{{{lane}}}{{{content}}}'+'\n'
def shared(stage,content): return rf'\PPShared{{{stage}}}{{{content}}}'+'\n'
def edge(a,b): return rf'\PPConnect{{{a}}}{{{b}}}{{}}'+'\n'
def diagram(fam,lanes,content,height=34,detailed=False):
    return (rf'\begin{{PracticeProcedure}}[mode={"detailed" if detailed else "compact"},lane height={height}mm,heading height=17mm,column gap=9mm]{{{fam}}}{{{lanes}}}'+'\n'+content+'\\end{PracticeProcedure}\n')
def title(t,label=None,newpage=False):
    return ('\\clearpage\n' if newpage else '\\par\\medskip\n')+rf'\phantomsection'+(rf'\label{{{label}}}' if label else '')+rf'\textbf{{{t}}}\par'+'\n'

preamble=r'''
\input{practice_procedure_diagrams.tex}
% Value-independent family declarations; the expectation family uses linked panels.
\PPDeclareFamily{c4-model}{%
  \PPStage{conditions}{Binomial conditions}%
  \PPStage{count}{Indicators and count}}
\PPDeclareFamily{c4-map}{%
  \PPStage{mass}{Count masses}%
  \PPStage{money}{Monetary transformations}}
\PPDeclareFamily{c4-distribution}{%
  \PPStage{support}{Ordered support and PMF}%
  \PPStage{cdf}{Real-threshold CDF}}
\PPDeclareFamily{c4-event}{%
  \PPStage{request}{Requested event}%
  \PPStage{integer}{Integer count event}%
  \PPStage{probability}{Probability and meaning}}
\newcommand{\CfourExpectationStart}{%
  \PPStage{initial}{Initial expectations}%
  \PPStage{formula}{Expectation formula}}
\newcommand{\CfourExpectationEnd}{%
  \PPStage{zero}{Own zero and strict signs}%
  \PPStage{graph}{Individual graph checks}}
\PPDeclareFamily{c4-expectation}{\CfourExpectationStart\CfourExpectationEnd}
\PPDeclareFamily{c4-expectation-start}{\CfourExpectationStart}
\PPDeclareFamily{c4-expectation-end}{\CfourExpectationEnd}
'''
s=s.replace(r'\begin{document}',block(preamble)+r'\begin{document}',1)

# All values are source-specific inputs; no independent work is solved here.
data=[
 ('art',4,F(2,5),[-20,-40],[20,40],['small print batch','large print batch'],'high-demand slots','weekend',r'X=2',[2]),
 ('internet',3,F(1,10),[100,60],[-40,-25],['home internet alone','mobile-data backup'],'disrupted sessions','day',r'X\geq1',[1,2,3]),
 ('inventory',4,F(2,5),[-40,-20],[30,50],['basic sticker pack','premium sticker pack'],'high-demand slots','weekend',r'X\leq2',[0,1,2]),
 ('coffee',4,F(1,2),[-40,100],[35,-30],['portrait sessions','online CV workshop'],'fairs that go ahead','day',r'1\leq X\leq3',[1,2,3]),
 ('energy',4,F(1,4),[-30,-60],[30,30],['social-media graphics','short video edits'],'confirmed projects','month',r'X=1',[1]),
 ('manufacturing',3,F(3,5),[-100,-100],[100,200],['basic photo package','edited photo package'],'ceremonies that go ahead','quarter',r'X\geq2',[2,3]),
 ('restaurant',5,F(9,25),[-80,-20,-100],[36,48,100],['small hired room','student-union room','large hired room'],'groups reaching their targets','evening',r'2\leq X\leq4',[2,3,4]),
 ('agriculture',4,F(1,2),[-70,-30,-150],[40,55,75],['walking group','dance sessions','circuit sessions'],'groups reaching their enrollment targets','university term',r'X\leq1',[0,1]),
]
audit=[]
for key,n,p,aa,bb,names,countunit,period,event,ks in data:
    intro=key in ['art','internet']; lanes=len(aa)
    q=[F(comb(n,k))*p**k*(1-p)**(n-k) for k in range(n+1)]
    den=lcm(*(v.denominator for v in q)); weights=[int(v*den) for v in q]
    E=F(n)*p
    chunk=title(('Detailed' if intro else 'Compact')+' model/probability summary',f'diag:c4-{key}-model',True)
    if intro:
        chunk+=r'''Read rectangles from left to right: an arrow carries the preceding result into the next operation.
The one-lane model checks the trial assumptions before adding indicators. In the monetary panels,
lane $i$ is alternative $i$ throughout; branching arrows reuse one shared $X$ and one set of masses,
not independent draws. $B_j$ is 1 for the named trial success and 0 otherwise; $X$ counts those successes.
$n$ is the fixed number of trials, $p$ a unitless trial probability, and $q_k=P(X=k)$ a unitless mass.
Here $a_i$ is baseline USD, $b_i$ is USD per success, $f_i$ is the transformation, and $Y_i$ is total net USD for the stated period.
The count $k$ indexes a possible outcome; $t$ is any real threshold (counts for $F_X$, USD for $F_{Y_i}$).
PMF means mass at one value; CDF means the sum at or below $t$, including equality.
An empty sum is 0 and a sum of all masses is 1. Floors round down and ceilings round up.
The initial masses use $p_0$; distribution formulas below retain variable $p$.
'''
        chunk+=('These monetary rules are increasing: each extra high-demand slot increases net receipts.\n' if key=='art' else 'These monetary rules are decreasing: mathematical success is a disruption, which reduces net receipts. Dividing an inequality by a negative change reverses its direction.\n')
    else:
        chunk+=r'Follow the explained stages in \hyperref[diag:c4-art-model]{Example 1} and \hyperref[diag:c4-internet-model]{Example 2}; the same $X$ supplies every alternative. '+'\n'
    model=cell('conditions',1,rf'Fixed $\TrialCount{{n}}=\TrialCount{{{n}}}$; all observed.\\Binary success/failure.\\Assumed independent; common $\SuccessProb{{p_0}}=\SuccessProb{{{tex(p)}}}$.')
    model+=cell('count',1,rf'$\Indicator{{B_j}}=1$ on $E_j$, 0 otherwise.\\$\Count{{X}}=\sum_{{j=1}}^{{{n}}}\Indicator{{B_j}}$\\$X\sim\operatorname{{Bin}}({n},p)$\\Counts {countunit}.')+edge('conditions-1','count-1')
    chunk+=diagram('c4-model',1,model,39 if intro else 33,intro)
    # Shared masses and actual count-to-money mappings.
    chunk+=title('Count masses to monetary transformations')
    chunks=[weights[i:i+3] for i in range(0,len(weights),3)]
    vector=r'\\'.join(math(','.join(map(str,v))) for v in chunks)
    mass=shared('mass',rf'$\HLProbability{{q_k}}=\binom{{{n}}}k$\\$\SuccessProb{{({tex(p)})}}^k\FailureProb{{({tex(1-p)})}}^{{{n}-k}}$ at $p_0$.\\For $k=0,\ldots,{n}$, numerators:\\'+vector+rf'\\common denominator ${den}$.\\$\sum q_k={sum(weights)}/{den}=1$.')
    for i,(a,b,name) in enumerate(zip(aa,bb,names),1):
        vals=[a+b*k for k in range(n+1)]
        vs=r'\\'.join(math(','.join(money(v) for v in vals[j:j+3])) for j in range(0,len(vals),3))
        mass+=cell('money',i,rf'\textbf{{$Y_{i}$: {name}}}\\$\Money{{Y_{i}}}={rule(a,b)}$\\For $k=0,\ldots,{n}$ (USD):\\'+vs+rf'\\Each value $f_{i}(k)$ inherits $q_k$.')
        mass+=edge('mass-shared',f'money-{i}')
    chunk+=diagram('c4-map',lanes,mass,48 if intro else 42,intro)

    # One distribution family for count and for all monetary alternatives.
    chunk+=title('Count distribution',newpage=True)
    dist=cell('support',1,rf'$0<p<1$: $S_X=\{{0,\ldots,{n}\}}$.\\$m_X(k)=q_k$ on these integers;\\zero elsewhere, including nonintegers.\\$p=0$: $X=0$; $p=1$: $X={n}$ surely.')
    dist+=cell('cdf',1,rf'$F_X(t)=\sum_{{\substack{{0\leq j\leq {n}\\j\leq\lfloor t\rfloor}}}}q_j$\\Integer $j$ only; real $t$.\\$t<0$: 0; $t\geq {n}$: 1.\\Endpoint masses: $q_0=1$ at $p=0$;\\$q_{n}=1$ at $p=1$.')+edge('support-1','cdf-1')
    chunk+=diagram('c4-distribution',1,dist,43,intro)
    chunk+=title('Monetary distributions: retain each lane')
    if intro:
        chunk+=r'''Each left cell lists the positive-mass support in ascending USD order for $0<p<1$.
Its arrow carries the value--count association into a real-threshold CDF.
For increasing rules, smaller money means smaller counts; for decreasing rules it means larger counts.
The indexed sums restrict $j$ to $0,\ldots,n$, so they also cover thresholds below or above the support.
At $p=0$ or $p=1$, keep only the stated sure payoff: all other masses are zero.
'''
    dist=''
    for i,(a,b,name) in enumerate(zip(aa,bb,names),1):
        vals=sorted(a+b*k for k in range(n+1))
        support=r'\\'.join(math(','.join(money(v) for v in vals[j:j+3])) for j in range(0,len(vals),3))
        dist+=cell('support',i,rf'\textbf{{$Y_{i}$: {name}}}\\Ascending USD values:\\'+support+rf'\\$m_{{Y_{i}}}(f_{i}(k))=q_k$; 0 elsewhere.\\$p=0$: ${a}$; $p=1$: ${a+b*n}$ USD.')
        cut=rf'j\leq\left\lfloor\frac{{t-({a})}}{{{b}}}\right\rfloor' if b>0 else rf'j\geq\left\lceil\frac{{{a}-t}}{{{abs(b)}}}\right\rceil'
        example=vals[1]
        eligible=[k for k in range(n+1) if a+b*k<=example]
        masssum='+'.join(f'q_{k}' for k in sorted(eligible,reverse=b<0))
        dist+=cell('cdf',i,rf'\textbf{{$Y_{i}$: {"increasing" if b>0 else "decreasing"}}}\\$f_{i}(X)\leq t$ means\\${cut.replace("j", "X",1)}$.\\$F_{{Y_{i}}}(t)=\sum_{{\substack{{0\leq j\leq {n}\\{cut}}}}}q_j$\\$F_{{Y_{i}}}({example})={masssum}$.')
        dist+=edge(f'support-{i}',f'cdf-{i}')
    chunk+=diagram('c4-distribution',lanes,dist,55 if intro else 50,intro)
    chunk+=title('Requested event and strict losses',newpage=True)
    if intro:
        chunk+=r'''The first lane is the requested count event; each following lane is one monetary loss.
The first arrow translates the request into attainable integer counts; the second adds precisely those masses.
The probability is unitless: it is a chance during the stated period, not a USD amount.
For $b_i>0$, $Y_i<0$ gives $X<-a_i/b_i$; for $b_i<0$ it gives $X>-a_i/b_i$.
Use the integer restriction before summing and exclude any count giving exactly zero USD.
'''
    total=sum(q[k] for k in ks)
    if len(ks)==1: calc=f'q_{ks[0]}'
    elif ks[0]==0: calc=rf'F_X({ks[-1]})'
    elif ks[-1]==n: calc=rf'1-F_X({ks[0]-1})'
    else: calc=rf'F_X({ks[-1]})-F_X({ks[0]-1})'
    events=cell('request',1,rf'Count request\\${event}$\\{countunit.capitalize()}.')
    events+=cell('integer',1,rf'$X\in\{{{",".join(map(str,ks))}\}}$\\$P({event})$\\$={calc}$')
    events+=cell('probability',1,math('+'.join(f'q_{k}' for k in ks))+rf'\\$={prob(tex(total))}$\\$\approx{prob(f"{float(total):.4f}")}$\\Chance of the requested count.')+edge('request-1','integer-1')+edge('integer-1','probability-1')
    losses=[]
    for i,(a,b,name) in enumerate(zip(aa,bb,names),1):
        cut=F(-a,b); loss=[k for k in range(n+1) if a+b*k<0]; lossprob=sum(q[k] for k in loss); losses.append(lossprob)
        bound=ceil(cut)-1 if b>0 else floor(cut)+1
        inequality=rf'X<{tex(cut)}' if b>0 else rf'X>{tex(cut)}'
        integer=rf'X\leq {bound}' if b>0 else rf'X\geq {bound}'
        summation=rf'\sum_{{j={loss[0]}}}^{{{loss[-1]}}}q_j'
        events+=cell('request',i+1,rf'\textbf{{$Y_{i}$: {name}}}\\Strict net loss:\\${rule(a,b)}<0$.')
        events+=cell('integer',i+1,rf'${inequality}$\\$\iff {integer}$\\$X\in\{{{",".join(map(str,loss))}\}}$\\'+('Reverse the inequality.' if b<0 else r'Intersect with $0,\ldots,n$.'))
        events+=cell('probability',i+1,rf'$P(Y_{i}<0)={summation}$\\$={prob(tex(lossprob))}$\\$\approx{prob(f"{float(lossprob):.4f}")}$\\Chance of net loss.')
        events+=edge(f'request-{i+1}',f'integer-{i+1}')+edge(f'integer-{i+1}',f'probability-{i+1}')
    chunk+=diagram('c4-event',lanes+1,events,45 if intro else 40,intro)
    chunk+=rf'These are probabilities for one {period}; zero payoffs are excluded from loss. Mathematical success and financial benefit are different. All alternatives remain dependent functions of the same count. '+'\n'
    # Insert immediately before the original return navigation of the named solution.
    at=s.index(r'\label{sol:c4-'+key+'-model}'); at=s.index(r'\secInicio',at)
    s=s[:at]+block(chunk)+s[at:]

    chunk=title(('Detailed' if intro else 'Compact')+' expectation/break-even summary',f'diag:c4-{key}-decision',True)
    if intro:
        chunk+=r'''The expectation family has four stages, split into two linked panels to retain readable mathematics.
Keep lane $i$ for $Y_i$ in both panels. $\mathbb E$ means a probability-weighted long-run average;
$\mathbb E[X]=np$ has success-count units, while $\mathbb E[Y_i]$ has USD units for the period.
First substitute $p_0$ to find the initial average, then retain variable $p\in[0,1]$ with $n,a_i,b_i$ fixed.
The identity $\sum q_k=1$ preserves the baseline and $\sum kq_k=np$ gives the variable term:
\[
\sum (a_i+b_i k)q_k=a_i\sum q_k+b_i\sum kq_k=a_i+b_i np.
\]
The arrow carries each initial calculation into its general formula, not into a realized payoff.
Panel 2 continues from that formula: $p_i^*$ is this alternative's own probability making its expectation zero.
Strict sign intervals exclude the root. Graph coordinates are $(p,\mathbb E[Y_i])$; the horizontal coordinate is unitless and the vertical coordinate is USD.
The last arrow carries the zero/sign analysis into endpoint, slope and root checks of the existing individual graph.
'''
    else: chunk+=r'Same four stages as \hyperref[diag:c4-art-decision]{Example 1} and \hyperref[diag:c4-internet-decision]{Example 2}; retain the alternative lanes across both panels. '+'\n'
    chunk+=rf'\textbf{{Panel 1 of 2: continues with Own zero and strict signs.}} Shared initial count mean: $\ExpectedValue{{\mathbb E[X]}}={n}({tex(p)})={tex(E)}$ successes per {period}. '+'\n'
    start=''; finish=''; means=[]; roots=[]
    for i,(a,b,name) in enumerate(zip(aa,bb,names),1):
        mean=F(a)+b*E; rootp=F(-a,b*n); means.append(mean); roots.append(rootp)
        expr=money(a)+('+' if b>0 else '-')+money(abs(b*n))+hl('SuccessProb','p')
        start+=cell('initial',i,rf'\textbf{{$Y_{i}$: {name}}}\\$\mathbb E[Y_{i}]=\sum_{{k=0}}^{{{n}}}f_{i}(k)q_k$\\$={a}'+('+' if b>0 else '-')+rf'{abs(b)}({tex(E)})$\\$={ev(tex(mean))}$ USD\\'+('Expected net gain.' if mean>0 else 'Expected net loss.' if mean<0 else 'Expected break-even.'))
        start+=cell('formula',i,rf'\textbf{{$Y_{i}$: {name}}}\\$\ExpectedValue{{\mathbb E}}[\Money{{Y_{i}}}]$\\$={a}'+('+' if b>0 else '-')+rf'({abs(b)})({n})p$\\$={expr}$ USD\\'+('Increasing' if b>0 else 'Decreasing')+rf'; slope ${b*n}$ USD per unit $p$.')+edge(f'initial-{i}',f'formula-{i}')
        gain=rf'({tex(rootp)},1]' if b>0 else rf'[0,{tex(rootp)})'
        loss=rf'[0,{tex(rootp)})' if b>0 else rf'({tex(rootp)},1]'
        finish+=cell('zero',i,rf'\textbf{{$Y_{i}$: {name}}}\\$\mathbb E[Y_{i}]=0$\\$\iff p_{i}^*=\frac{{-({a})}}{{{b*n}}}$\\$={hl("SuccessProb",tex(rootp))}$\\Gain: $p\in {gain}$.\\Loss: $p\in {loss}$.\\Zero only at $p={tex(rootp)}$.')
        finish+=cell('graph',i,rf'\textbf{{$Y_{i}$: own line}}\\Endpoints: $(0,{a})$, $(1,{a+b*n})$.\\Root substitution:\\${a}'+('+' if b>0 else '-')+rf'{abs(b*n)}({tex(rootp)})=0$.\\'+('Rises' if b>0 else 'Falls')+rf' through $({tex(rootp)},0)$.\\Vertical units: USD per {period}.')+edge(f'zero-{i}',f'graph-{i}')
    chunk+=diagram('c4-expectation-start',lanes,start,55 if intro else 47,intro)
    chunk+=title('Panel 2 of 2: continues from the expectation formulas (USD)',newpage=True)
    chunk+=r'Use the same formula and lane from Panel 1; check each line against its own zero line. '+'\n'
    chunk+=diagram('c4-expectation-end',lanes,finish,56 if intro else 52,intro)
    chunk+=rf'At $p_0={tex(p)}$, these averages describe one {period} over repeated comparable periods. A realized payoff must be one of the mapped USD values, and may differ from its expectation. Loss probabilities from the model summary are unitless; neither a positive expectation nor zero expectation removes the possibility of a realized loss. '+'\n'
    at=s.index(r'\label{sol:c4-'+key+'-decision}'); at=s.index(r'\secInicio',at)
    s=s[:at]+block(chunk)+s[at:]
    audit.append(dict(key=key,n=n,p=str(p),q=list(map(str,q)),count_probability=str(total),loss_probabilities=list(map(str,losses)),initial_expectations=list(map(str,means)),roots=list(map(str,roots))))

# Symbolic diagrams inserted at their written step boundaries; the four-column reference is untouched.
at=s.index(r'\subsection{Reusable practice procedure}')
end=s.index(r'\secInicio',at)
procedure=s[at:end]
lead=r'''
\phantomsection\label{diag:c4-symbolic}
The five families below use the same stage names as the detailed summaries in
\hyperref[diag:c4-art-model]{Example 1 (increasing money)} and
\hyperref[diag:c4-internet-model]{Example 2 (decreasing money)} and their
\hyperref[diag:c4-art-decision]{expectation} / \hyperref[diag:c4-internet-decision]{zero and graph panels}.
Arrows carry results into the next operation; parallel lanes reuse the shared count.
An additional alternative adds a lane, including $i=3$ in the advanced problems.
All indexed sums below use integer indices; empty sums are 0, complete sums are 1.
'''
procedure=procedure.replace(r'\textbf{Task 1',block(lead)+r'\textbf{Task 1',1)
model=diagram('c4-model',1,
 cell('conditions',1,r'Fixed $\TrialCount{n}>1$, all trials observed.\\Binary $E_j,E_j^c$; independence;\\common $\SuccessProb{p}\in[0,1]$.')+
 cell('count',1,r'$\Indicator{B_j}=1$ on $E_j$, 0 otherwise.\\$B_j\sim\operatorname{Bernoulli}(p)$\\$\Count{X}=\sum_{j=1}^{n}\Indicator{B_j}$\\$X\sim\operatorname{Bin}(n,p)$.')+edge('conditions-1','count-1'),36)
mapping=diagram('c4-map',2,
 shared('mass',r'$\HLProbability{q_k}=\binom nk\SuccessProb{p}^{k}\FailureProb{(1-p)}^{n-k}$\\$k=0,\ldots,n$; $\sum q_k=1$.\\Other count masses: 0.\\Use $p=p_0$ for initial values.')+
 cell('money',1,r'Alternative 1: $a_1$ USD, $b_1$ USD/success.\\$\Money{Y_1}=\Money{a_1}+\Money{b_1}\Count{X}$\\$m_{Y_1}(f_1(k))=q_k$.')+
 cell('money',2,r'Alternative 2: $a_2$ USD, $b_2$ USD/success.\\$\Money{Y_2}=\Money{a_2}+\Money{b_2}\Count{X}$\\$m_{Y_2}(f_2(k))=q_k$.')+edge('mass-shared','money-1')+edge('mass-shared','money-2'),34)
countdist=diagram('c4-distribution',1,
 cell('support',1,r'$S_X=\{0,\ldots,n\}$ if $0<p<1$.\\$m_X(k)=q_k$; 0 elsewhere.\\$p=0$: $S_X=\{0\}$; $q_0=1$.\\$p=1$: $S_X=\{n\}$; $q_n=1$.')+
 cell('cdf',1,r'$\HLCumulativeProbability{F_X}(t)=\sum_{\substack{0\leq j\leq n\\j\leq\lfloor t\rfloor}}q_j$\\For every real $t$.\\Includes each threshold; 0 below 0,\\1 at or above $n$.')+edge('support-1','cdf-1'),40)
dist=diagram('c4-distribution',2,
 cell('support',1,r'Increasing rule $b_i>0$.\\Ascending: $f_i(0),\ldots,f_i(n)$.\\$m_{Y_i}(f_i(k))=q_k$.\\Zero at all other real values.')+
 cell('support',2,r'Decreasing rule $b_i<0$.\\Ascending: $f_i(n),\ldots,f_i(0)$.\\$m_{Y_i}(f_i(k))=q_k$.\\Zero at all other real values.')+
 cell('cdf',1,r'$Y_i\leq t\iff X\leq\lfloor(t-a_i)/b_i\rfloor$\\$F_{Y_i}(t)=\sum_{\substack{0\leq j\leq n\\j\leq\lfloor(t-a_i)/b_i\rfloor}}q_j$\\Real $t$; inclusive threshold.')+
 cell('cdf',2,r'$Y_i\leq t\iff X\geq\lceil(a_i-t)/|b_i|\rceil$\\$F_{Y_i}(t)=\sum_{\substack{0\leq j\leq n\\j\geq\lceil(a_i-t)/|b_i|\rceil}}q_j$\\Reverse count order; include equality.')+edge('support-1','cdf-1')+edge('support-2','cdf-2'),42)
dist+=r'For each alternative, at $p=0$ the support is $\{a_i\}$ and at $p=1$ it is $\{a_i+b_in\}$; the CDF is the single jump at that sure payoff. These are sign cases for a lane, not two new monetary alternatives.'+'\n'
events=''
requests=[(r'Exact $X=k$;\\at most $X\leq u$.',r'Use $\{k\}$ or $\{0,\ldots,u\}$.',r'$q_k$ or $F_X(u)$.',),(r'At least $X\geq l$;\\inclusive $l\leq X\leq u$.',r'Use $l,\ldots,n$ or $l,\ldots,u$.',r'$1-F_X(l-1)$;\\$F_X(u)-F_X(l-1)$.')]
for lane,(a,b,c) in enumerate(requests,1):
    events+=cell('request',lane,a)+cell('integer',lane,b+r'\\$l,u,k$ are integer bounds.')+cell('probability',lane,c+r'\\Evaluate at $p_0$; unitless.')+edge(f'request-{lane}',f'integer-{lane}')+edge(f'integer-{lane}',f'probability-{lane}')
events=diagram('c4-event',2,events,34)
loss=''
for i,positive in enumerate([True,False],1):
    loss+=cell('request',i,r'$\Money{Y_i}<0$, '+('$b_i>0$.' if positive else '$b_i<0$.')+r'\\Strict net loss; zero excluded.')
    loss+=cell('integer',i,(r'$X<-a_i/b_i$\\$X\leq\lceil-a_i/b_i\rceil-1$' if positive else r'$X>-a_i/b_i$\\$X\geq\lfloor-a_i/b_i\rfloor+1$')+r'\\Intersect with $0,\ldots,n$.')
    loss+=cell('probability',i,r'$\sum_{k:\,a_i+b_ik<0}q_k$\\Evaluate using $p_0$.\\Chance of net loss; no USD units.')+edge(f'request-{i}',f'integer-{i}')+edge(f'integer-{i}',f'probability-{i}')
loss=diagram('c4-event',2,loss,40)
expectstart=diagram('c4-expectation-start',2,
 shared('initial',r'$\mathbb E[X]=np_0$ initially.\\For each lane $i$:\\$\sum f_i(k)q_k=a_i+b_i np_0$\\USD per period; interpret its sign.')+
 cell('formula',1,r'$\mathbb E[B_j]=p$; $\mathbb E[X]=np$.\\$\sum q_k=1$; $\sum kq_k=np$.\\$\mathbb E[Y_1]=a_1+b_1np$.')+
 cell('formula',2,r'Same fixed $n,a_i,b_i$; vary $p$.\\$\sum(a_2+b_2k)q_k$\\$=a_2+b_2np=\mathbb E[Y_2]$.')+edge('initial-shared','formula-1')+edge('initial-shared','formula-2'),34)
zero=diagram('c4-expectation-end',2,
 cell('zero',1,r'$\mathbb E[Y_i]=0\iff p_i^*=-a_i/(b_i n)$.\\$b_i>0$: gain $(p_i^*,1]$,\\loss $[0,p_i^*)$.\\Root: zero expectation.')+
 cell('zero',2,r'Same own root $p_i^*=-a_i/(b_i n)$.\\$b_i<0$: gain $[0,p_i^*)$,\\loss $(p_i^*,1]$.\\Negative division reverses signs.')+
 cell('graph',1,r'Own line: $(0,a_i)$ to $(1,a_i+b_i n)$.\\Check $a_i+b_i n p_i^*=0$.\\Slope $b_i n>0$: rising.\\Check zero line and exact root.')+
 cell('graph',2,r'Own line: $(0,a_i)$ to $(1,a_i+b_i n)$.\\Check $a_i+b_i n p_i^*=0$.\\Slope $b_i n<0$: falling.\\Coordinates $(p,\mathbb E[Y_i])$.')+edge('zero-1','graph-1')+edge('zero-2','graph-2'),44)
zero+=r'These sign intervals use the interior roots guaranteed by the opposite-sign endpoints in these problems; always restrict $p$ to $[0,1]$. The rows show increasing/decreasing cases for any alternative lane. Check each alternative individually; vertical graph units are USD per period.'+'\n'

# Add panels after the corresponding original written stages, preserving all original prose.
items=list(re.finditer(r'\\item .*?(?=\n\\item |\n\\end\{enumerate\})',procedure,re.S))
assert len(items)==7
insertions={0:title('Binomial conditions to Indicators and count')+model,
1:title('Count masses to Monetary transformations')+mapping+title('Ordered support and PMF to Real-threshold CDF: count')+countdist,
2:title('Ordered support and PMF to Real-threshold CDF: monetary lanes')+dist,
3:title('Requested event to Integer count event to Probability and meaning')+events,
5:title('Expectation family, Panel 1 of 2: Initial expectations to Expectation formula')+expectstart+r'Panel 1 continues with each alternative\textquotesingle s expectation formula (USD) into Panel 2 after the graph step.'+'\n',
6:title('Expectation family, Panel 2 of 2: Own zero and strict signs to Individual graph checks')+zero}
for idx in sorted(insertions,reverse=True):
    pos=items[idx].end(); procedure=procedure[:pos]+block(insertions[idx])+procedure[pos:]
# Loss diagram follows the existing strict-loss explanations (outside enumerate).
anchor='Intersect these events with $0\\leq X\\leq n$. Strict inequalities exclude zero payoffs.'
procedure=procedure.replace(anchor,anchor+block(title('Strict-loss event lanes: the same event-family stages')+loss),1)
s=s[:at]+procedure+s[end:]
out.write_text(s,encoding='utf-8',newline='\n')
(Path(__file__).parent/'mathematics.json').write_text(json.dumps(audit,indent=2))
# Addition-only proof: removing marked integrations exactly recovers the original.
stripped=re.sub(r'\n% BEGIN C4 PROCEDURE DIAGRAMS\n.*?% END C4 PROCEDURE DIAGRAMS\n','',s,flags=re.S)
assert stripped==original, 'Original content was changed'
print('Integrated 16 worked summaries; original source is preserved byte-for-byte after newline normalization.')
print('Diagrams:',s.count('\\begin{PracticeProcedure}'))
