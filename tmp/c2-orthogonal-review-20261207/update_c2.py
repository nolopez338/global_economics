"""Task-specific source integration; expectations belong to this C2 activity."""
from pathlib import Path
import re, json, hashlib

ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'book/grade10/term_2/1-practice_activities'
SOURCE=DIR/'G10_T2_L1_C2_practice_activity.tex'
original=(Path(__file__).parent/'original.tex').read_text(encoding='utf-8-sig')
# Keep every pre-existing file's hash, including user edits, before this task.
manifest={str(p.relative_to(DIR)):hashlib.sha256(p.read_bytes()).hexdigest()
          for p in DIR.iterdir() if p.is_file() and not p.name.startswith('G10_T2_L1_C2')}
(Path(__file__).parent/'neighbor-hashes.json').write_text(json.dumps(manifest,indent=2))

helper=r'''% C2-only maps. The separately named v2.1 snapshot isolates other activities.
\input{G10_T2_L1_C2_diagram_support.tex}
\PPDeclareFamily{ctwo-pmf}{
 \PPStage{given}{Define outcomes and values}
 \PPStage{model}{Apply the model}
 \PPStage{mass}{Group equal values}
 \PPStage{check}{PMF check}}
\PPDeclareFamily{ctwo-cdf}{
 \PPStage{given}{Sort the support}
 \PPStage{sum}{Accumulate masses}
 \PPStage{intervals}{Assign cutoff intervals}
 \PPStage{check}{CDF check}}
\PPDeclareFamily{ctwo-link}{
 \PPStage{mass}{Point mass}
 \PPStage{jump}{Cumulative jump}}
% All map edges mean calculation/dependence, not temporal causation.
\newcommand{\CTwoMapBlock}[2]{\par\medskip\noindent
 \begin{minipage}{\linewidth}\textbf{#1}\par #2\end{minipage}\par\medskip}
\newcommand{\CTwoPMFMap}[3]{%
 \begin{PracticeMap}{ctwo-pmf}
  \PPRow{\PPStageCard{model}{model}{#1}}
  \PPRow{\PPStageCard{mass}{mass}{#2}}
  \PPRow{\PPStageCard{check}{check}{#3}}
  \PPConnect{model}{mass}{}\PPConnect{mass}{check}{}
 \end{PracticeMap}}
\newcommand{\CTwoCDFMap}[4]{%
 \begin{PracticeMap}{ctwo-cdf}
  \PPRow{\PPStageCard{given}{given}{#1}}
  \PPRow{\PPStageCard{sum}{sum}{#2}}
  \PPRow{\PPStageCard{intervals}{intervals}{#3\\#4}}
  \PPConnect{given}{sum}{}\PPConnect{sum}{intervals}{}
 \end{PracticeMap}}
\newcommand{\CTwoPMFSummary}[1]{\csname CTwoPMF-#1\endcsname}
\newcommand{\CTwoCDFSummary}[1]{\csname CTwoCDF-#1\endcsname}
\newcommand{\CTwoJumpSummary}[3]{%
 \CTwoMapBlock{Correspondence summary: #1}{%
 \begin{PracticeMap}{ctwo-link}
  \PPRow{\PPStageCard[width=fit]{mass}{mass}{$\cTwoMassHL{p_X(#2)}=\cTwoMassHL{#3}$}}
  \PPRow{\PPStageCard[width=fit]{jump}{jump}{$\cTwoCDFHL{F_X(#2)}-\cTwoCDFHL{F_X(#2^-)}=\cTwoMassHL{#3}$}}
  \PPConnect{mass}{jump}{}
 \end{PracticeMap}}}
\newcommand{\CTwoIntroPMF}{%
\CTwoMapBlock{Detailed map: payment-fee PMF\label{map:ctwo-pmf-intro}}{%
Arrows carry the stated outcome probabilities into grouping and verification.
Cash, debit and credit are mutually exclusive complete outcomes; $X$ is a fee in USD.
\begin{PracticeMap}[mode=detailed]{ctwo-pmf}
 \PPRow{\PPCard{cash}{\cTwoOutcome{Cash}: $\cTwoMassHL{0.25}$\\$\cTwoValue{X=0\text{ USD}}$}
  \PPCard{cards}{\cTwoOutcome{Debit, credit}: $\cTwoMassHL{0.45},\ \cTwoMassHL{0.30}$\\Both give $\cTwoValue{X=1\text{ USD}}$}}
 \PPRow{\PPStageCard{mass}{cashmass}{$\cTwoMassHL{p_X(0)}=\cTwoMassHL{0.25}$}
  \PPStageCard{mass}{cardmass}{$\cTwoMassHL{p_X(1)}=\cTwoMassHL{0.45}+\cTwoMassHL{0.30}=\cTwoMassHL{0.75}$}}
 \PPRow{\PPStageCard{check}{check}{$\cTwoValue{S_X}=\cTwoValue{\{0,1\}}$; $\cTwoMassHL{p_X(x)}=\cTwoMassHL{0}$ elsewhere.\\
  $0.25\geq0$, $0.75\geq0$; $0.25+0.75=1$. Plot isolated masses at 0 and 1 USD.}}
 \PPConnect{cash}{cashmass}{}\PPConnect{cards}{cardmass}{}
 \PPConnect{cashmass}{check}{}\PPConnect{cardmass}{check}{}
\end{PracticeMap}
The two contributions combine only in the total-mass check.
\hyperref[map:ctwo-pmf-rule]{Reusable PMF procedure}.}}
\newcommand{\CTwoIntroCDF}{%
\CTwoMapBlock{Detailed map: refund-request CDF\label{map:ctwo-cdf-intro}}{%
Here $x$ is a real cutoff in requests. Each arrow supplies the next calculation;
$H_i$ denotes the accumulated probability after the $i$th supported count.
\begin{PracticeMap}[mode=detailed]{ctwo-cdf}
 \PPRow{\PPStageCard{given}{given}{$\cTwoValue{(x_1,x_2,x_3)}=\cTwoValue{(0,1,2)}$ requests\\
 $\cTwoMassHL{(p_1,p_2,p_3)}=\cTwoMassHL{(0.20,0.50,0.30)}$; probabilities are unitless.}}
 \PPRow{\PPStageCard{sum}{sum}{$H_1=0.20$; $H_2=0.20+0.50=0.70$; $H_3=0.70+0.30=1$.}}
 \PPRow{\PPStageCard{intervals}{intervals}{$\cTwoCDFHL{F_X(x)}=\begin{cases}0,&x<0,\\0.20,&0\leq x<1,\\0.70,&1\leq x<2,\\1,&x\geq2.\end{cases}$}}
 \PPRow{\PPStageCard{check}{check}{Heights $0,0.20,0.70,1$ do not decrease.\\
 Filled left endpoints include each new mass; open right endpoints exclude it.\\
 Jumps $0.20,0.50,0.30$ reproduce the PMF; the tails have limits 0 and 1.}}
 \PPConnect{given}{sum}{}\PPConnect{sum}{intervals}{}\PPConnect{intervals}{check}{}
\end{PracticeMap}
For example, $\cTwoCDFHL{F_X(1.5)}=\cTwoCDFHL{0.70}$ includes zero or one request.
\hyperref[map:ctwo-cdf-rule]{Reusable CDF procedure}.}}
\newcommand{\CTwoSymbolicMaps}{%
\CTwoMapBlock{Symbolic map: constructing the PMF\label{map:ctwo-pmf-rule}}{%
The stages below restate Task 1; see the \hyperref[map:ctwo-pmf-intro]{detailed payment-fee map}.
\begin{PracticeMap}[mode=symbolic]{ctwo-pmf}
 \PPRow{\PPStageCard{given}{given}{Complete outcomes $\cTwoOutcome{\omega}$; probabilities $P(\omega)$;\\
 numerical rule $\cTwoValue{X(\omega)}$ and units.}}
 \PPRow{\PPStageCard{model}{model}{Find $P(\omega)$ using justified independence, counting, conditioning or a recurrence.\\
 Apply the full value rule, including any fixed cost, bonus, waiver or cap.}}
 \PPRow{\PPStageCard{mass}{mass}{$\cTwoMassHL{p_X(a)}=\sum_{\omega:\,X(\omega)=a}P(\omega)$; sort distinct $\cTwoValue{a\in S_X}$.}}
 \PPRow{\PPStageCard{check}{check}{$p_X(a)\geq0$; $\sum_{a\in S_X}p_X(a)=1$; zero elsewhere.\\
 Table and isolated bars/stems use actual support spacing.}}
 \PPConnect{given}{model}{}\PPConnect{model}{mass}{}\PPConnect{mass}{check}{}
\end{PracticeMap}
Counting, \hyperref[prob:maintenance]{conditional mixtures}, \hyperref[prob:calls]{memory-state recurrences}
and \hyperref[prob:reserve]{reflection counting} change the model stage, not the grouping rule.}
\CTwoMapBlock{Symbolic map: constructing the CDF\label{map:ctwo-cdf-rule}}{%
The stages below restate Task 2; see the \hyperref[map:ctwo-cdf-intro]{detailed refund-request map}.
\begin{PracticeMap}[mode=symbolic]{ctwo-cdf}
 \PPRow{\PPStageCard{given}{given}{$\cTwoValue{x_1<x_2<\cdots<x_m}$; $p_i=p_X(x_i)$.}}
 \PPRow{\PPStageCard{sum}{sum}{$H_0=0$; $H_i=H_{i-1}+p_i$ for $i=1,\ldots,m$.}}
 \PPRow{\PPStageCard{intervals}{intervals}{$F_X(x)=0$ for $x<x_1$; $F_X(x)=H_i$ on $[x_i,x_{i+1})$;\\
 $F_X(x)=1$ for $x\geq x_m$. Filled left/open right endpoints.}}
 \PPRow{\PPStageCard{check}{check}{$H_i-H_{i-1}=p_i$; nondecreasing and right-continuous; limits 0 and 1.\\
 For infinite support, use $F_X(x)=\sum_{a\leq x}p_X(a)$ and verify the limit;\\
 a finite preview is not a terminal tail.}}
 \PPConnect{given}{sum}{}\PPConnect{sum}{intervals}{}\PPConnect{intervals}{check}{}
\end{PracticeMap}}}
'''

# Model-stage content is deliberately specific to each already-worked case.
cases=[
('payment-intro','Payment fee','0,1','0.25,0.75','0.25,1',
 r'Cash gives 0 USD; debit and credit give 1 USD.\\$p_X(1)=0.45+0.30=0.75$; $p_X(0)=0.25$.','USD'),
('fees','School shop fees','0,1,2','0.1,0.5,0.4','0.1,0.6,1',
 r'Cash, debit, credit, wallet: probabilities $0.1,0.2,0.3,0.4$.\\Fees $0,1,1,2$ USD; $p_X(1)=0.2+0.3=0.5$.','USD'),
('bike','Bike late fees','0,1,2','0.1,0.5,0.4','0.1,0.6,1',
 r'The four delay categories have probabilities $0.1,0.2,0.3,0.4$.\\Fees $0,1,1,2$ USD; the two shorter late categories give $p_X(1)=0.2+0.3=0.5$.','USD'),
('recycling','Recycling payments','0,2,5,9','0.1,0.35,0.35,0.2','0.1,0.45,0.8,1',
 r'Non-recyclable, paper, cardboard, plastic, steel, aluminium: $0.10,0.15,0.20,0.25,0.10,0.20$.\\Payments $0,2,2,5,5,9$ USD; $p_X(2)=0.15+0.20=0.35$; $p_X(5)=0.25+0.10=0.35$.','USD'),
('claims','Daily claims','0,2,4,6','0.25,0.20,0.30,0.25','0.25,0.45,0.75,1',
 r'Missing probability $=1-(0.25+0.20+0.15+0.10)=0.30$.\\For $k=0,1,2,3,4$ claims, $X=\min(2k,6)$ gives $0,2,4,6,6$ USD.\\$p_X(6)=0.15+0.10=0.25$.','USD'),
('notebooks','Notebook revenue','0,5,10,12','0.125,0.375,0.375,0.125','0.125,0.5,0.875,1',
 r'Three independent decisions: each complete B/N string has probability $(0.5)^3=0.125$.\\For $0,1,2,3$ buyers there are $1,3,3,1$ strings; revenue is $0,5,10,3(5)-3=12$ USD.','USD'),
('investment','Signed investment','-4,0,4,6,10','0.12,0.38,0.20,0.18,0.12','0.12,0.5,0.7,0.88,1',
 r'Ordered return pairs use products: $(10,0):0.18$, $(10,4):0.12$, $(0,0):0.12$,\\$(0,4):0.08$, $(4,0):0.30$, $(4,4):0.20$.\\$X=u+v-4$ USD; $p_X(0)=0.08+0.30=0.38$.','USD'),
('refund','Promotional refund','0,2,5','1/6,1/3,1/2','1/6,1/2,1',
 r'Probabilities $a,2a,3a$ correspond to $0,2,5$ USD.\\$a+2a+3a=1$ gives $a=1/6$, $2a=1/3$, $3a=1/2$.','USD'),
('prize','Fundraising payout','0,2,4,5,10','1/35,6/35,3/35,6/35,19/35','1/35,7/35,10/35,16/35,1',
 r'$\binom{7}{3}=35$ equally likely selections; composition weight $\binom{3}{a}\binom{2}{b}\binom{2}{c}$.\\$X=\min\{10,2b+5c+3\mathbf1_{\{b\geq1,\,c\geq1\}}\}$ USD.\\Cap group: $12+2+3+2=19$ selections; other counts $1,6,3,6$.','USD'),
('maintenance','Maintenance charge','0,1,3,4,5,6','28/128,27/128,9/128,9/128,1/128,54/128','28/128,55/128,64/128,73/128,74/128,1',
 r'$w(q-1/4)=1/4$ and $w(q-1/4)(q+1/4)=1/4$ give $q=3/4$, $w=1/2$.\\For $k=0,1,2,3$, routine counts have probabilities $(27,27,9,1)/64$; harsh: $(1,9,27,27)/64$.\\$X=\min\{6,\max(ck-1,0)\}$ USD, with $c=2$ routine or $c=5$ harsh.\\Mix with weights $1/2,1/2$: $p_X(0)=(27+1)/128$; $p_X(6)=(27+27)/128$.','USD'),
('reserve','Opening reserve','0,1,2,3,4,5','42/252,90/252,75/252,35/252,9/252,1/252','42/252,132/252,207/252,242/252,251/252,1',
 r'$X=-\min_{0\leq j\leq10}b_j$ USD; $\binom{10}{5}=252$ equally likely R/P strings.\\First-visit swaps count $N_k=\binom{10}{5-k}$ for $1\leq k\leq5$; $N_0=252$, $N_6=0$.\\$(N_0,\ldots,N_6)=(252,210,120,45,10,1,0)$; $p_X(k)=(N_k-N_{k+1})/252$.','USD'),
]
def colored_tuple(values,macro):
    # Split long rows so normal-sized mathematics never needs scaling.
    return '$\\'+macro+'{('+values+')}$'
for key,title,support,masses,heights,model,unit in cases:
    result=colored_tuple(support,'cTwoValue')+' '+unit+r'\\'+colored_tuple(masses,'cTwoMassHL')+r' (matching masses); zero elsewhere.'
    check=r'All masses are nonnegative; $'+masses.replace(',','+')+r'=1$.\\Table and isolated bars/stems use these values and their actual numerical gaps.'
    helper+='\n\\expandafter\\newcommand\\csname CTwoPMF-'+key+r'\endcsname{\CTwoMapBlock{Task 1 summary: '+title+r'}{\CTwoPMFMap{'+model+'}{'+result+'}{'+check+'}}}\n'
    ms=masses.split(','); hs=heights.split(',')
    terms=['$H_1='+ms[0]+'$']+['$H_'+str(i+1)+'='+hs[i-1]+'+'+ms[i]+'='+hs[i]+'$' for i in range(1,len(ms))]
    cumulative=r'; '.join(terms[:2])+''.join(r'\\'+r'; '.join(terms[i:i+2]) for i in range(2,len(terms),2))
    intervals=r'Height $H_i$ applies from the $i$th supported value up to, but excluding, the next.\\$F_X(x)=0$ below '+support.split(',')[0]+'; $F_X(x)=1$ from '+support.split(',')[-1]+r' '+unit+r' onward.'
    interpretation=r'Filled left/open right endpoints; each jump equals its PMF mass.'
    if key=='maintenance': interpretation+=r' No jump at 2 USD; $F_X(3)=64/128=1/2$.'
    if key=='reserve': interpretation+=r' $F_X(2.5)=207/252=23/28$.'
    helper+='\\expandafter\\newcommand\\csname CTwoCDF-'+key+r'\endcsname{\CTwoMapBlock{Task 2 summary: '+title+r'}{\CTwoCDFMap{'+colored_tuple(support,'cTwoValue')+' '+unit+r'\\'+colored_tuple(masses,'cTwoMassHL')+' (matching masses)}{'+cumulative+'}{'+intervals+'}{'+interpretation+'}}}\n'

helper+=r'''
\expandafter\newcommand\csname CTwoPMF-calls\endcsname{%
\CTwoMapBlock{Task 1 summary: waiting for SNS}{\CTwoPMFMap
 {Independent S/N calls have probabilities $1/2,1/2$; states A: none, B: S, C: SN.\\
 $(a_0,b_0,c_0)=(1,0,0)$; $a_{n+1}=a_n+c_n$, $b_{n+1}=a_n+b_n$, $c_{n+1}=b_n$.}
 {$\cTwoValue{S_X}=\cTwoValue{\{3,4,5,\ldots\}}$ calls; $\cTwoMassHL{p_X(n)}=c_{n-1}/2^n$ for integer $n\geq3$.\\
 $p_X(3)=1/8$, $p_X(4)=2/16=1/8$, $p_X(5)=3/32$; zero otherwise.}
 {$R_n=(a_n+b_n+c_n)/2^n$; $R_n-R_{n+1}=p_X(n+1)$.\\
 $0\leq R_{3m}\leq(7/8)^m\to0$, so total mass is 1.\\
 Preview through 10: $673/1024$; omitted mass $351/1024$, without rescaling.}}}
\expandafter\newcommand\csname CTwoCDF-calls\endcsname{%
\CTwoMapBlock{Task 2 summary: waiting for SNS}{\CTwoCDFMap
 {$\cTwoValue{S_X}=\cTwoValue{\{3,4,5,\ldots\}}$ calls; $m=\lfloor x\rfloor$.}
 {$\cTwoCDFHL{F_X(x)}=1-R_m$ for $x\geq3$; $F_X(x)=0$ for $x<3$.\\
 $(a_{10},b_{10},c_{10})=(114,151,86)$; $F_X(10)=1-351/1024=673/1024$.}
 {For $m=3,\ldots,10$, heights are\\$1/8,1/4,11/32,27/64,63/128,71/128,39/64,673/1024$ on $[m,m+1)$.}
 {$F_X(5.8)=11/32$; jumps $R_{m-1}-R_m=p_X(m)$.\\
 Right-continuous; limit 1, never attained at a finite cutoff.}}}
\newcommand{\CTwoCallsContinuation}{%
\CTwoMapBlock{Task 1 intermediate summary: memory and first completion}{\CTwoPMFMap
 {A remembers none; B remembers S; C remembers SN. Each next symbol has probability $1/2$.}
 {$a_{n+1}=a_n+c_n$, $b_{n+1}=a_n+b_n$, $c_{n+1}=b_n$; $(a_0,b_0,c_0)=(1,0,0)$.}
 {Only C followed by S stops: $p_X(n)=c_{n-1}/2^n$ for $n\geq3$ calls.\\
 The continuation below computes masses and proves their sum is 1.}}}
\newcommand{\CTwoReserveContinuation}{%
\CTwoMapBlock{Task 1 intermediate summary: reflection correspondence}{\CTwoPMFMap
 {$X=-\min_j b_j$ USD; five R and five P; $252$ equally likely type strings.}
 {For $X\geq k$, swap R/P through the first visit to $-k$.\\
 The image ends at $2k$; the inverse swaps through its first visit to $+k$.}
 {Images contain $5+k$ R and $5-k$ P.\\
 The next part counts these images and subtracts nested tail counts.}}}
\newcommand{\CTwoStemSummary}{%
\CTwoMapBlock{Representation summary: the same two masses}{%
\begin{PracticeMap}{ctwo-link}
 \PPRow{\PPCard{bars}{Bars: $(0,0.25)$ and $(1,0.75)$; fee in USD.}}
 \PPRow{\PPCard{stems}{Stems retain $p_X(0)=0.25$, $p_X(1)=0.75$ and the same axis scales.}}
 \PPConnect{bars}{stems}{}
\end{PracticeMap}}}
'''
helper=helper.replace(r'\label{map:',r'\phantomsection\label{map:')
(DIR/'G10_T2_L1_C2_practice_maps.tex').write_text(helper,encoding='utf-8')

s=original.replace(r'\input{graphs/G10_T2_bar_graphs.tex}',r'\input{graphs/G10_T2_bar_graphs.tex}'+'\n'+r'\input{G10_T2_L1_C2_practice_maps.tex}',1)
start=s.index(r'\newcommand{\cTwoCorrespondence}[1]')
end=s.index(r'\newcommand{\cTwoPhantom}',start)
s=s[:start]+r'''\newcommand{\cTwoCorrespondence}[1]{%
% Reserve the lane 4mm to the right of this support value. Horizontal
% exits/entries meet stem midpoints; the full shaft has exactly three segments.
\begin{pgfonlayer}{background}
\draw[cTwoCorrespondence,sharp corners,line join=miter,line cap=butt]
 (cTwoMassMid-#1) -- ([xshift=4mm]cTwoMassMid-#1)
 -- ([xshift=4mm]cTwoShadowMid-#1) -- (cTwoShadowMid-#1);
\end{pgfonlayer}}
'''+s[end:]
s=s.replace('Thin upward, parabolically curved arrows show correspondence','Thin orthogonal arrows show correspondence')
s=s.replace('Their curved paths indicate correspondence, not additional probability values.',
 r'The horizontal departures and arrivals link midpoints through separate vertical lanes; they do not plot additional probability values. Axis crossings have no junction dots.')
s=s.replace(r'\tikzset{cTwoCorrespondence/.style={gray!70,line width=.25pt,',r'\tikzset{cTwoCorrespondence/.style={gray!75,line width=.25pt,sharp corners,line join=miter,')
# Move top tick labels and the top horizontal-axis title out of arrow lanes.
s=s.replace(r'xticklabel style={fill=white,inner sep=1pt},xlabel style={fill=white,inner sep=2pt},',
 r'xticklabel pos=upper,xlabel style={at={(axis description cs:1,1)},anchor=south east,yshift=7mm,fill=white,inner sep=2pt},'+'\n'+r'xticklabel style={fill=white,inner sep=1pt},')
# Existing jump leaders are horizontal by construction; make the anchor and
# sharp-corner requirement explicit without changing their mathematical target.
s=re.sub(r'\\draw\[gray,thin\] \(jumpLabel\.(east|west)\) -- \(axis cs:([^;]+)\);',
 r'\\draw[gray!75,thin,sharp corners] (jumpLabel.\1) -| (axis cs:\2);',s)
# Detailed actual-data maps immediately follow their introductory explanations.
s=s.replace(r'\subsection{Introductory example 2:',r'\CTwoIntroPMF'+'\n\n'+r'\subsection{Introductory example 2:',1)
anchor=r'\subsection*{Representations of Example 1}'
s=s.replace(r'\clearpage'+'\n'+anchor,r'\CTwoIntroCDF'+'\n\n'+r'\clearpage'+'\n'+anchor,1)
s=s.replace(r'\subsection{Common errors to avoid}',r'\CTwoSymbolicMaps'+'\n\n'+r'\subsection{Common errors to avoid}',1)

# Insert once at every completed worked-stage or follow-up return, leaving
# question-list navigation inside its macro untouched.
jumps={'payment-intro':('1','0.75'),'fees':('1','0.5'),'bike':('1','0.5'),
       'recycling':('5','0.35'),'claims':('4','0.30'),'notebooks':('10','0.375'),
       'investment':('0','0.38'),'refund':('2','1/3'),'prize':('10','19/35'),
       'maintenance':('6','54/128'),'calls':('5','3/32'),'reserve':('2','75/252')}
counts={}
def insert(m):
    key,section=m.group(1),m.group(2)
    idx=counts.get(key,0);counts[key]=idx+1
    if key=='payment-intro': actions=[r'\CTwoPMFSummary{payment-intro}',r'\CTwoCDFSummary{payment-intro}',r'\CTwoStemSummary','jump']
    elif key in ('calls','reserve'): actions=[r'\CTwo'+('Calls' if key=='calls' else 'Reserve')+'Continuation',r'\CTwoPMFSummary{'+key+'}',r'\CTwoCDFSummary{'+key+'}','jump']
    else: actions=[r'\CTwoPMFSummary{'+key+'}',r'\CTwoCDFSummary{'+key+'}','jump']
    action=actions[idx]
    if action=='jump':
        x,p=jumps[key];action=r'\CTwoJumpSummary{'+key.replace('-',' ')+r'}{'+x+'}{'+p+'}'
    return '\n'+action+'\n'+m.group(0)+'\n'
s=re.sub(r'\\secInicio\[prob:([^\]]+)\]\[([^\]]+)\]',insert,s)
assert sum(counts.values())==39,counts
assert s.count(r'\CTwoIntroPMF')==1 and s.count(r'\CTwoIntroCDF')==1
SOURCE.write_text(s,encoding='utf-8')
print('Integrated',counts,'; total return summaries',sum(counts.values()))
