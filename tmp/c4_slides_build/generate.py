from pathlib import Path
import re, json, hashlib

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'book/grade10/term_2/3-slides/G10_T2_L1_C4_slides.tex'
WORK=Path(__file__).parent
starter=(ROOT/'.agents/skills/global-economics-slides/assets/beamer_starter.tex').read_text()
preamble=starter.split('% Resolve the practice')[0]
preamble=preamble.replace('% Define source-derived role colors here. No fixed lesson palette.','''% Resolved palette: highlights_palette.tex, HighlightBasePalette,
% HighlightRegistryPalette, CoordinatedTermTwoPalette. No new semantic colors.
\\definecolor{GTenHLValue}{HTML}{FFBB55}
\\definecolor{GTenHLSecond}{HTML}{8FD49A}
\\definecolor{GTenHLOutcome}{HTML}{BC9DE0}
\\definecolor{GTenHLProbability}{HTML}{86BFF0}
\\definecolor{MathHLComplementColor}{HTML}{D74383}
\\definecolor{MathHLCumulativeColor}{HTML}{43A5C9}
\\definecolor{G11T2C1Sample}{HTML}{173B17}
\\definecolor{ExpectedValueColor}{HTML}{D6A52A}
\\definecolor{CtwoCriticalColor}{HTML}{2648BB}
\\colorlet{MathHLSuccessColor}{GTenHLProbability!65!CtwoCriticalColor}
\\colorlet{G10T2C3FunctionColor}{GTenHLSecond!85!black}''')
roles=r'''
% All wrappers reach the one ge marker padding parameter above.
\newcommand{\Cnt}[1]{\GEHighlight{GTenHLValue}{#1}}
\newcommand{\Mon}[1]{\GEHighlight{GTenHLSecond}{#1}}
\newcommand{\Evt}[1]{\GEHighlight{GTenHLOutcome}{#1}}
\newcommand{\Prb}[1]{\GEHighlight{GTenHLProbability}{#1}}
\newcommand{\Suc}[1]{\GEHighlight{MathHLSuccessColor}{#1}}
\newcommand{\Fail}[1]{\GEHighlight{MathHLComplementColor}{#1}}
\newcommand{\Cum}[1]{\GEHighlight{MathHLCumulativeColor}{#1}}
\newcommand{\Num}[1]{\GEHighlight{G11T2C1Sample}{#1}}
\newcommand{\Exp}[1]{\GEHighlight{ExpectedValueColor}{#1}}
\newcommand{\Fun}[1]{\GEHighlight{G10T2C3FunctionColor}{#1}}
\newcommand{\qk}[1]{\Prb{q_{#1}(}\Suc{p}\Prb{)}}
\newcommand{\qinit}[1]{\Prb{q_{#1}(}\Suc{p_0}\Prb{)}}
\newcommand{\Fcnt}[1]{\Cum{F_X(}\Cnt{#1}\Cum{)}}
\newcommand{\Fmon}[2]{\Cum{F_{Y_{#1}}(}\Mon{#2}\Cum{)}}
\newcommand{\Ecount}{\Exp{\mathbb E_{p_0}[}\Cnt{X}\Exp{]}}
\newcommand{\Emoney}[1]{\Exp{\mathbb E_{p_0}[}\Mon{Y_{#1}}\Exp{]}}
\newif\ifGEInstruction
\newif\ifGEMapComplete
\GEInstructiontrue
\newcommand{\Show}[2]{\ifGEInstruction\visible<#1->{#2}\else#2\fi}
\newcommand{\Question}[1]{\textbf{#1}\par\medskip}
\newcommand{\ProbTable}[1]{\begin{tabularx}{\linewidth}{@{}c>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X@{}}\toprule #1\bottomrule\end{tabularx}}
% Native count CDF: right-continuous, count horizontal/probability vertical.
\newcommand{\CountCDF}{%
\begin{tikzpicture}[x=1.05cm,y=2.6cm]
 \path[use as bounding box] (-.5,-.28) rectangle (3.8,1.35);
 \draw[->] (-.3,0)--(3.65,0) node[right] {$\Cnt{t}$};
 \draw[->] (-.2,0)--(-.2,1.15) node[above] {$\Cum{F_{X;p_0}(}\Cnt{t}\Cum{)}$};
 \foreach \x in {0,1,2,3}{\draw (\x,0)--(\x,-.035) node[below] {$\Cnt{\x}$};}
 \node[left] at (-.2,1) {$\Cum{1}$};
 \ifGTenHighlights\colorlet{CDFInk}{MathHLCumulativeColor!65!black}\else\colorlet{CDFInk}{black}\fi
 \draw[CDFInk,thick] (-.3,0)--(0,0) (0,.296296)--(1,.296296) (1,.740741)--(2,.740741) (2,.962963)--(3,.962963) (3,1)--(3.55,1);
 \foreach \x/\y in {0/.296296,1/.740741,2/.962963,3/1}{\fill[CDFInk] (\x,\y) circle(1.5pt);}
 \foreach \x/\y in {0/0,1/.296296,2/.740741,3/.962963}{\draw[CDFInk,fill=white] (\x,\y) circle(1.5pt);}
\end{tikzpicture}}
'''
helper=(ROOT/'.agents/skills/math-summary-diagrams-slides/assets/beamer_process_maps.tex').read_text()
practice=ROOT/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex'
classroom=ROOT/'book/grade10/term_2/2-class_activities/G10_T2_L1_C4_classroom_activity.tex'
ps=practice.read_text()
local=ps.split(r'\expandafter\renewcommand\csname practicehighlightlegend@G10-T2-C4-coordinated\endcsname')[1].split('}}',1)[0]
rows=[s.strip().removesuffix(r'\\[4pt]') for s in local.splitlines() if ' & ' in s]
aliases={'HLMathEvent':'Evt','Indicator':'Cnt','Count':'Cnt','TrialCount':'Num','SuccessProb':'Suc','FailureProb':'Fail','Money':'Mon','TransformationFunction':'Fun','HLProbability':'Prb','HLCumulativeProbability':'Cum','ExpectedValue':'Exp'}
rows=[re.sub(r'\\([A-Za-z]+)',lambda m:'\\'+aliases.get(m[1],m[1]),s) for s in rows]
assert len(rows)==9
legend=''
for i in range(3):
 legend+=r'\newcommand{\Legend'+['One','Two','Three'][i]+r'Rows}[1]{%'+'\n'
 for row in rows[i*3:i*3+3]:
  n,c,b=row.split(' & '); legend+='#1{'+n+'}{'+c+'}{'+b+'}%\n'
 legend+='}\n'
legend+=r'''
\newcommand{\TeachingRow}[3]{#1 & #2 & #3\\[5pt]}
\newcommand{\RecapRow}[3]{#1 & #2\\[4pt]}
\newcommand{\TeachLegend}[1]{\begingroup\small
\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{.29\linewidth}>{\raggedright\arraybackslash}p{.24\linewidth}>{\raggedright\arraybackslash}X@{}}
\toprule\textbf{Symbol or notation}&\textbf{Concept}&\textbf{Brief meaning}\\\midrule
#1{\TeachingRow}\bottomrule\end{tabularx}\endgroup}
\newcommand{\RecapBlock}[1]{\begingroup\small
\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{.54\linewidth}>{\raggedright\arraybackslash}X@{}}
\toprule\textbf{Symbol or notation}&\textbf{Concept}\\\midrule
#1\bottomrule\end{tabularx}\endgroup}
'''
# Recap derived directly from same inventory, contiguous split after row 5.
for name,subset in [('Left',rows[:5]),('Right',rows[5:])]:
 legend+='\\newcommand{\\Recap'+name+'Rows}{%\n'
 for row in subset:
  n,c,b=row.split(' & '); legend+='\\RecapRow{'+n+'}{'+c+'}{'+b+'}%\n'
 legend+='}\n'

steps=[]
def step(id,title,question,body,source):
 steps.append(dict(id=id,title=title,question=question,body=body,source=source))

step('A1','Task 1: check the binomial conditions',
 'Which four conditions allow a binomial model for this week?',r'''
\Show{2}{\Num{Fixed count}: all \Num{three} scheduled meets are observed.\par}
\Show{3}{\Evt{Two outcomes}: each meet goes ahead or is cancelled.\par}
\Show{4}{\Evt{Independent trials}: independence is assumed in this model.\par}
\Show{5}{\Suc{Common probability}: every meet has the same \Suc{$p$}, initially \Suc{$p_0=1/3$}.\par}
\Show{6}{Separate meets alone do not prove independence. Common shocks or changing probabilities would invalidate this model.}
''','classroom:124-132,233-238')
step('A2','Task 1: one indicator, one weekly count',
 'Define the trial events, indicators and shared count.',r'''
\Show{2}{For $j=1,2,3$, \Evt{$E_j$}: meet $j$ goes ahead; \Evt{$E_j^c$}: it is cancelled.
\[\Cnt{B_j}=\begin{cases}\Cnt{1},&\Evt{E_j}\text{ occurs},\\\Cnt{0},&\Evt{E_j^c}\text{ occurs}.\end{cases}\]}
\Show{3}{\[\Cnt{X}=\Cnt{B_1}+\Cnt{B_2}+\Cnt{B_3}\sim\operatorname{Bin}(\Num{3},\Suc{p}),\qquad
\Suc{p_0}=\Suc{\tfrac13},\quad\Fail{1}-\Suc{p_0}=\Fail{\tfrac23}.\]}
\Show{4}{One \Cnt{indicator} concerns one meet; \Cnt{$X=2$} means two meets go ahead during the whole week. Mathematical success is the counted outcome, even when it reduces profit.}
''','classroom:124-141,234-238')
step('A3','Task 1: turn the same count into money',
 'Write each monetary rule and interpret its coefficients and endpoints.',r'''
\Show{2}{\[\Mon{Y_i}=\Fun{f_i(}\Cnt{X}\Fun{)}=\Mon{a_i}+\Mon{b_i}\Cnt{X}\qquad\text{(USD for the whole week).}\]}
\begin{columns}[T,onlytextwidth]
\begin{column}{.485\textwidth}
\Show{3}{\Mon{Outdoor repairs}\[\Mon{Y_1}=\Mon{-24}+\Mon{24}\Cnt{X}.\]
Start with a net loss of \Mon{USD 24}; add \Mon{USD 24} per meet.\par
\[\Fun{f_1(}\Cnt{0}\Fun{)}=\Mon{-24},\quad\Fun{f_1(}\Cnt{3}\Fun{)}=\Mon{48}.\]}
\end{column}\begin{column}{.485\textwidth}
\Show{4}{\Mon{Indoor lessons}\[\Mon{Y_2}=\Mon{54}-\Mon{27}\Cnt{X}.\]
Start with a net gain of \Mon{USD 54}; remove \Mon{USD 27} per meet.\par
\[\Fun{f_2(}\Cnt{0}\Fun{)}=\Mon{54},\quad\Fun{f_2(}\Cnt{3}\Fun{)}=\Mon{-27}.\]}
\end{column}\end{columns}
\Show{5}{Both rules use the same \Cnt{$X$}; the two monetary outcomes need not be independent.}
''','classroom:225-247; prerequisites:166-174')

step('B1','Task 2: build the binomial mass formula',
 'How do we find the probability of exactly $k$ meets going ahead?',r'''
\Show{2}{One specified order with \Cnt{$k$ successes} and \Cnt{$3-k$ failures} has probability
\[\Suc{p}^{\Cnt{k}}(\Fail{1}-\Suc{p})^{\Cnt{3}-\Cnt{k}}.\]}
\Show{3}{There are $\binom{\Num{3}}{\Cnt{k}}=\dfrac{\Num{3}!}{\Cnt{k}!(\Num{3}-\Cnt{k})!}$ such orders; $0!=1$.
\[\qk{k}=\Prb{P_p(}\Cnt{X}=\Cnt{k}\Prb{)}
=\binom{\Num{3}}{\Cnt{k}}\Suc{p}^{\Cnt{k}}(\Fail{1}-\Suc{p})^{\Num{3}-\Cnt{k}}.\]}
\Show{4}{Use this formula for $\Suc{0}<\Suc{p}<\Suc{1}$ and \Cnt{$k=0,1,2,3$}. First develop the symbolic masses, then substitute \Suc{$p_0=1/3$}.}
''','classroom:136-149,248-255')
step('B2','Task 2: initial masses for zero and one',
 'Develop $q_0(p)$ and $q_1(p)$; evaluate them at $p_0=1/3$.',r'''
\Show{2}{\[\begin{aligned}
\qk{0}&=(\Fail{1}-\Suc{p})^3,\\
\qinit{0}&=\binom30\Suc{(1/3)}^0\Fail{(2/3)}^3
=\Prb{\tfrac8{27}}\approx\Prb{0.2963}.
\end{aligned}\]}
\medskip
\Show{3}{\[\begin{aligned}
\qk{1}&=3\Suc{p}(\Fail{1}-\Suc{p})^2,\\
\qinit{1}&=\binom31\Suc{(1/3)}\Fail{(2/3)}^2
=\Prb{\tfrac{12}{27}}=\Prb{\tfrac49}\approx\Prb{0.4444}.
\end{aligned}\]}
\Show{4}{These are weekly probabilities for \Cnt{zero} and \Cnt{one} meet going ahead.}
''','classroom:251-253')
step('B3','Task 2: initial masses for two and three',
 'Develop $q_2(p)$ and $q_3(p)$, then check the total mass.',r'''
\Show{2}{\[\begin{aligned}
\qk{2}&=3\Suc{p}^2(\Fail{1}-\Suc{p}),\\
\qinit{2}&=\binom32\Suc{(1/3)}^2\Fail{(2/3)}
=\Prb{\tfrac6{27}}=\Prb{\tfrac29}\approx\Prb{0.2222}.
\end{aligned}\]}
\Show{3}{\[\begin{aligned}
\qk{3}&=\Suc{p}^3,\\
\qinit{3}&=\binom33\Suc{(1/3)}^3\Fail{(2/3)}^0
=\Prb{\tfrac1{27}}\approx\Prb{0.0370}.
\end{aligned}\]}
\Show{4}{Exact check: $\Prb{(8+12+6+1)/27}=\Prb{1}$. Keep exact fractions; final probabilities use four decimal places.}
''','classroom:254-256')
step('B4','Task 2: support, PMF and CDF',
 'What does each representation tell us, including unlisted values?',r'''
\Show{2}{The \Cnt{support} $\Cnt{S_Z}=\{z:P(Z=z)>0\}$ lists values with positive mass.
For $\Suc{0}<\Suc{p}<\Suc{1}$, $\Cnt{S_X}=\{\Cnt{0},\Cnt{1},\Cnt{2},\Cnt{3}\}$.}
\Show{3}{A \Prb{PMF} gives mass at one value; a \Cum{CDF} adds masses through a threshold.
\[\Prb{m_X(}\Cnt{x}\Prb{)}=\begin{cases}\Prb{q_k(p)},&\Cnt{x}=\Cnt{k},\ k=0,1,2,3,\\\Prb{0},&\text{otherwise}.\end{cases}
\qquad\Fcnt{t}=P_p(\Cnt{X}\leq\Cnt{t}).\]}
\Show{4}{The PMF is zero at noninteger counts too. The CDF is defined for every real threshold; it is constant between possible counts and includes the mass at its left endpoint.}
''','classroom:139-164,257-262')
step('B5','Task 2: the complete ordered count CDF',
 'Accumulate masses in ascending count order. What are all the CDF levels?',r'''
\Show{2}{Write $\Prb{q_k}=\qk{k}$. Below \Cnt{0}, $\Fcnt{t}=\Cum{0}$. At or above \Cnt{3}, it equals \Cum{1}.}
\begin{columns}[T,onlytextwidth]\begin{column}{.60\textwidth}
\Show{3}{\begin{tabular}{@{}cll@{}}\toprule
\small Threshold & \small General CDF & \small Initial CDF\\\midrule
$[\Cnt0,\Cnt1)$ & $\Cum{q_0}$ & $\Cum{8/27}\approx\Cum{0.2963}$\\
$[\Cnt1,\Cnt2)$ & $\Cum{q_0+q_1}$ & $\Cum{20/27}\approx\Cum{0.7407}$\\
$[\Cnt2,\Cnt3)$ & $\Cum{q_0+q_1+q_2}$ & $\Cum{26/27}\approx\Cum{0.9630}$\\
$[\Cnt3,\infty)$ & $\Cum{1}$ & $\Cum{1.0000}$\\\bottomrule
\end{tabular}}
\end{column}\begin{column}{.38\textwidth}\Show{4}{\CountCDF}\end{column}\end{columns}
\Show{4}{A filled point includes that threshold; an open point excludes it. Each upward jump equals the PMF mass at that count.}
''','classroom:270-279; masses:251-256')
step('B6','Task 2: map each count to both payoffs',
 'Find the monetary supports and attach the correct mass to every payoff.',r'''
\Show{2}{\begin{center}\begin{tabular}{@{}crrc@{}}\toprule
\small Count & \small Repairs (USD) & \small Lessons (USD) & \small Mass\\\midrule
$\Cnt0$ & $\Mon{-24}$ & $\Mon{54}$ & $\Prb{q_0}=\Prb{8/27}$\\
$\Cnt1$ & $\Mon0$ & $\Mon{27}$ & $\Prb{q_1}=\Prb{12/27}$\\
$\Cnt2$ & $\Mon{24}$ & $\Mon0$ & $\Prb{q_2}=\Prb{6/27}$\\
$\Cnt3$ & $\Mon{48}$ & $\Mon{-27}$ & $\Prb{q_3}=\Prb{1/27}$\\\bottomrule
\end{tabular}\end{center}}
\Show{3}{For $\Suc{0}<\Suc{p}<\Suc{1}$:
$\Mon{S_{Y_1}}=\{\Mon{-24},\Mon0,\Mon{24},\Mon{48}\}$ and
$\Mon{S_{Y_2}}=\{\Mon{-27},\Mon0,\Mon{27},\Mon{54}\}$.}
\Show{4}{\[\Prb{m_{Y_i}(}\Mon y\Prb{)}=\begin{cases}\qk{k},&\Mon y=\Fun{f_i(}\Cnt k\Fun{)},\ k=0,1,2,3,\\\Prb0,&\text{otherwise}.\end{cases}\]}
''','classroom:239-247,257-262,281-294')
step('B7','Task 2: outdoor repairs in monetary order',
 'List the complete PMF and CDF for $Y_1$ in ascending USD order.',r'''
\Show{2}{\Mon{$Y_1=-24+24X$} increases with the count. The mass stays attached to its payoff.}
\Show{3}{\begin{center}\begin{tabular}{@{}rcll@{}}\toprule
\small USD & \small PMF: general; initial & \small CDF interval & \small CDF: general; initial\\\midrule
$\Mon{-24}$ & $\Prb{q_0};\Prb{8/27}$ & $[\Mon{-24},\Mon0)$ & $\Cum{q_0};\Cum{8/27}$\\
$\Mon0$ & $\Prb{q_1};\Prb{12/27}$ & $[\Mon0,\Mon{24})$ & $\Cum{q_0+q_1};\Cum{20/27}$\\
$\Mon{24}$ & $\Prb{q_2};\Prb{6/27}$ & $[\Mon{24},\Mon{48})$ & $\Cum{q_0+q_1+q_2};\Cum{26/27}$\\
$\Mon{48}$ & $\Prb{q_3};\Prb{1/27}$ & $[\Mon{48},\infty)$ & $\Cum1;\Cum1$\\\bottomrule
\end{tabular}\end{center}}
\Show{4}{Below \Mon{USD $-24$}, the CDF is \Cum0; at or above \Mon{USD 48}, it is \Cum1. All other real PMF values have mass \Prb0.\par
Initial CDF levels: \Cum{0.2963}, \Cum{0.7407}, \Cum{0.9630}, \Cum{1.0000}.}
''','classroom:270-287,296')
step('B8','Task 2: indoor lessons reverse the order',
 'List the complete PMF and CDF for $Y_2$ in ascending USD order.',r'''
\Show{2}{\Mon{$Y_2=54-27X$} decreases with the count: use \Cnt{$k=3,2,1,0$}.}
\Show{3}{\begin{center}\begin{tabular}{@{}rcll@{}}\toprule
\small USD & \small PMF: general; initial & \small CDF interval & \small CDF: general; initial\\\midrule
$\Mon{-27}$ & $\Prb{q_3};\Prb{1/27}$ & $[\Mon{-27},\Mon0)$ & $\Cum{q_3};\Cum{1/27}$\\
$\Mon0$ & $\Prb{q_2};\Prb{6/27}$ & $[\Mon0,\Mon{27})$ & $\Cum{q_3+q_2};\Cum{7/27}$\\
$\Mon{27}$ & $\Prb{q_1};\Prb{12/27}$ & $[\Mon{27},\Mon{54})$ & $\Cum{q_3+q_2+q_1};\Cum{19/27}$\\
$\Mon{54}$ & $\Prb{q_0};\Prb{8/27}$ & $[\Mon{54},\infty)$ & $\Cum1;\Cum1$\\\bottomrule
\end{tabular}\end{center}}
\Show{4}{Below \Mon{USD $-27$}, the CDF is \Cum0; at or above \Mon{USD 54}, it is \Cum1. All other real PMF values have mass \Prb0.\par
Initial CDF levels: \Cum{0.0370}, \Cum{0.2593}, \Cum{0.7037}, \Cum{1.0000}.}
''','classroom:288-298')
step('B9','Task 2: read a decreasing-rule CDF',
 'Why does a low indoor payoff correspond to a high count?',r'''
\Show{2}{\[\begin{aligned}
\Mon{Y_2}\leq\Mon t&\iff\Mon{54}-\Mon{27}\Cnt X\leq\Mon t\\
&\iff\Cnt X\geq\left\lceil\frac{\Mon{54}-\Mon t}{\Mon{27}}\right\rceil.
\end{aligned}\]
The ceiling rounds up to the next integer; dividing by a negative number reverses the inequality.}
\Show{3}{At \Mon{USD 0}, include \Cnt{$X=3$} and \Cnt{$X=2$}:
\[\Fmon{2}{0}=\Cum{q_3+q_2}=\Cum{\tfrac7{27}}\approx\Cum{0.2593}\quad\text{initially}.\]}
\Show{4}{The CDF includes zero payoff. Its jump at zero is
$\Cum{7/27}-\Cum{1/27}=\Prb{6/27}$, the mass for \Cnt{$X=2$}. Every CDF is nondecreasing from \Cum0 to \Cum1.}
''','classroom:295-298,331-332')
step('B10','Task 2: complete the endpoint distributions',
 'What changes when $p=0$ or $p=1$?',r'''
\Show{2}{\begin{center}\begin{tabular}{@{}cccc@{}}\toprule
\small Setting & \small Count support & \small Repairs support (USD) & \small Lessons support (USD)\\\midrule
$\Suc{p}=\Suc0$ & $\Cnt{S_X}=\{\Cnt0\}$ & $\Mon{S_{Y_1}}=\{\Mon{-24}\}$ & $\Mon{S_{Y_2}}=\{\Mon{54}\}$\\
$\Suc{p}=\Suc1$ & $\Cnt{S_X}=\{\Cnt3\}$ & $\Mon{S_{Y_1}}=\{\Mon{48}\}$ & $\Mon{S_{Y_2}}=\{\Mon{-27}\}$\\\bottomrule
\end{tabular}\end{center}}
\Show{3}{At \Suc{$p=0$}, set \Prb{$q_0=1$} and other masses to \Prb0. At \Suc{$p=1$}, set \Prb{$q_3=1$} and other masses to \Prb0. These definitions avoid $0^0$.}
\Show{4}{For each variable's sole value $c$, its complete distribution is
\[m_Z(z)=\begin{cases}\Prb1,&z=c,\\\Prb0,&z\ne c,\end{cases}\qquad
F_Z(t)=\begin{cases}\Cum0,&t<c,\\\Cum1,&t\geq c.\end{cases}\]
Use the count or USD value $c$ from the table; the earlier PMF/CDF forms still apply.}
''','classroom:155-164,175-176,263-268')

step('C1','Task 3: exact and interval count events',
 r'Calculate $P_{p_0}(X=2)$ and $P_{p_0}(1\leq X\leq2)$.',r'''
\Show{2}{\[\begin{aligned}
\Prb{P_{p_0}(}\Cnt X=\Cnt2\Prb{)}
&=\binom32\Suc{(1/3)}^2\Fail{(2/3)}\\
&=\Prb{\tfrac6{27}}=\Prb{\tfrac29}\approx\Prb{0.2222}.
\end{aligned}\]}
\Show{3}{\[\begin{aligned}
\Prb{P_{p_0}(}\Cnt1\leq\Cnt X\leq\Cnt2\Prb{)}
&=\Cum{F_{X;p_0}(}\Cnt2\Cum{)}-\Cum{F_{X;p_0}(}\Cnt0\Cum{)}\\
&=\sum_{k=1}^{2}\binom3k\Suc{(1/3)}^k\Fail{(2/3)}^{3-k}\\
&=\Prb{\tfrac{12+6}{27}}=\Prb{\tfrac23}\approx\Prb{0.6667}.
\end{aligned}\]}
\Show{4}{The interval includes one or two meets going ahead during the week; counts \Cnt0 and \Cnt3 are excluded.}
''','classroom:299-309')
step('C2','Task 3: a strict loss excludes zero profit',
 'Express each strict loss as an integer-count event and find its probability.',r'''
\begin{columns}[T,onlytextwidth]\begin{column}{.485\textwidth}
\Show{2}{\Mon{Outdoor repairs}
\[\begin{aligned}\Mon{Y_1}<\Mon0&\iff\Mon{-24}+\Mon{24}\Cnt X<\Mon0\\
&\iff\Cnt X<\Cnt1\\&\iff\Cnt X=\Cnt0.\end{aligned}\]
\[P_{p_0}(\Mon{Y_1}<\Mon0)=\qinit0=\Prb{\tfrac8{27}}\approx\Prb{0.2963}.\]
At \Cnt{$X=1$}, profit is \Mon{USD 0}; exclude that count.}
\end{column}\begin{column}{.485\textwidth}
\Show{3}{\Mon{Indoor lessons}
\[\begin{aligned}\Mon{Y_2}<\Mon0&\iff\Mon{54}-\Mon{27}\Cnt X<\Mon0\\
&\iff\Cnt X>\Cnt2\\&\iff\Cnt X=\Cnt3.\end{aligned}\]
\[P_{p_0}(\Mon{Y_2}<\Mon0)=\qinit3=\Prb{\tfrac1{27}}\approx\Prb{0.0370}.\]
At \Cnt{$X=2$}, profit is \Mon{USD 0}; exclude that count.}
\end{column}\end{columns}
\Show{4}{Dividing by \Mon{$-27$} reverses the inequality. Here \Cum{$F_{Y_2}(0)$} includes zero; the strict-loss probability excludes it.}
''','classroom:310-330')
step('D1','Task 4: expectation is a weighted average',
 'How do we calculate the initial expected net profit for one week?',r'''
\Show{2}{For each indicator, $\Exp{\mathbb E_{p_0}[}\Cnt{B_j}\Exp{]}=\Suc{p_0}$.
Linearity gives
\[\Ecount=\Num3\Suc{(1/3)}=\Exp1\text{ meet}.\]}
\Show{3}{Weight each possible weekly payoff by its initial mass:
\[\Emoney i=\sum_{k=0}^{3}\Fun{f_i(}\Cnt k\Fun{)}\qinit k.\]}
\Show{4}{Because $\Mon{Y_i}=\Mon{a_i}+\Mon{b_i}\Cnt X$, an equivalent check is
\[\Emoney i=\Mon{a_i}+\Mon{b_i}\Ecount.\]
Expectation is the long-run average in USD per week across many comparable weeks.}
''','classroom:201-207,334-336')
step('D2','Task 4: initial expectation for repairs',
 'Calculate and interpret the initial expected net profit for outdoor repairs.',r'''
\Show{2}{\[\begin{aligned}
\Emoney1&=\Mon{-24}\Prb{\tfrac8{27}}+\Mon0\Prb{\tfrac{12}{27}}
+\Mon{24}\Prb{\tfrac6{27}}+\Mon{48}\Prb{\tfrac1{27}}\\
&=\frac{-24(8)+0(12)+24(6)+48(1)}{27}\\
&=\frac{-192+0+144+48}{27}=\Exp0\text{ USD per week}.
\end{aligned}\]}
\Show{3}{Check: $\Mon{-24}+\Mon{24}(\Exp1)=\Exp0$ USD per week.}
\Show{4}{Outdoor repairs have \Exp{zero average net profit} across many comparable weeks. This average does not guarantee a zero payoff in an individual week.}
''','classroom:337-341; interpretation prerequisite:207')
step('D3','Task 4: initial expectation for lessons',
 'Calculate and interpret the initial expected net profit for indoor lessons.',r'''
\Show{2}{\[\begin{aligned}
\Emoney2&=\Mon{54}\Prb{\tfrac8{27}}+\Mon{27}\Prb{\tfrac{12}{27}}
+\Mon0\Prb{\tfrac6{27}}-\Mon{27}\Prb{\tfrac1{27}}\\
&=\frac{54(8)+27(12)+0(6)-27(1)}{27}\\
&=\frac{432+324+0-27}{27}=\Exp{27}\text{ USD per week}.
\end{aligned}\]}
\Show{3}{Check: $\Mon{54}-\Mon{27}(\Exp1)=\Exp{27}$ USD per week.}
\Show{4}{Indoor lessons have an \Exp{expected net gain of USD 27 per week}, as a long-run average across many comparable weeks.}
''','classroom:337-341')


# Final full-size layout: short questions, compact representations, no scaling.
preamble=preamble.replace(r'\usepackage{lmodern}',r'\usepackage{lmodern}\hypersetup{pdfauthor={},pdfsubject={Grade 10 Term 2 Lesson 1 C4}}')
helper=helper.replace(r'\begin{minipage}{11cm}',r'\begin{minipage}{14.2cm}')
roles=roles.replace(r'\textbf{#1}\par\medskip',r'\textbf{#1}\par')
# Break long concept markers only at word boundaries, retaining exact text/roles.
for cmd,phrase in [('Cum','Cumulative probability'),('Suc','Break-even probability'),('Num','Fixed trial count'),('Prb','Probability mass'),('Evt','Trial events'),('Cnt','Indicator; count')]:
 replacement=' '.join('\\'+cmd+'{'+word+'}' for word in phrase.split())
 legend=legend.replace('\\'+cmd+'{'+phrase+'}',replacement)
legend=legend.replace(r'\Mon{Y_i},\Mon{a_i},\Mon{b_i}$;',r'\Mon{Y_i},\Mon{a_i},\Mon{b_i}$;\newline')
byid={x['id']:x for x in steps}
byid['A3']['body']=r"""
\Show{2}{Each rule has the form $\Mon{Y_i}=\Fun{f_i(}\Cnt X\Fun{)}=\Mon{a_i}+\Mon{b_i}\Cnt X$, in USD per week.}
\begin{columns}[T,onlytextwidth]\begin{column}{.485\textwidth}
\Show{3}{\Mon{Outdoor repairs}\[\Mon{Y_1}=\Mon{-24}+\Mon{24}\Cnt X.\]
Start: \Mon{USD $-24$}. Change: \Mon{USD $+24$} per meet.\par
Endpoints: $\Fun{f_1(}\Cnt0\Fun{)}=\Mon{-24}$; $\Fun{f_1(}\Cnt3\Fun{)}=\Mon{48}$.}
\end{column}\begin{column}{.485\textwidth}
\Show{4}{\Mon{Indoor lessons}\[\Mon{Y_2}=\Mon{54}-\Mon{27}\Cnt X.\]
Start: \Mon{USD 54}. Change: \Mon{USD $-27$} per meet.\par
Endpoints: $\Fun{f_2(}\Cnt0\Fun{)}=\Mon{54}$; $\Fun{f_2(}\Cnt3\Fun{)}=\Mon{-27}$.}
\end{column}\end{columns}
\Show{5}{Both rules use the same \Cnt{$X$}; monetary outcomes need not be independent.}
"""
byid['B4']['body']=r"""
\Show{2}{The \Cnt{support} lists values with positive mass:
$S_Z=\{z:P(Z=z)>0\}$. For $\Suc0<\Suc p<\Suc1$, $\Cnt{S_X}=\{\Cnt0,\Cnt1,\Cnt2,\Cnt3\}$.}
\Show{3}{A \Prb{PMF} gives mass at one value:
\[\Prb{m_X(}\Cnt x\Prb{)}=\begin{cases}\qk k,&\Cnt x=\Cnt k,\ k=0,1,2,3,\\\Prb0,&\text{otherwise}.\end{cases}\]
It is zero at noninteger counts too.}
\Show{4}{A \Cum{CDF} adds masses through a threshold:
$\Fcnt t=P_p(\Cnt X\leq\Cnt t)$. It includes the threshold and is constant between possible counts.}
"""
byid['B5']['question']='Accumulate masses in ascending count order.'
byid['B5']['body']=byid['B5']['body'].replace('Write $\\Prb{q_k}=\\qk{k}$. Below \\Cnt{0}, $\\Fcnt{t}=\\Cum{0}$. At or above \\Cnt{3}, it equals \\Cum{1}.','Below \\Cnt0 the CDF is \\Cum0; at or above \\Cnt3 it is \\Cum1. Write $q_k=q_k(p)$.')
byid['B5']['body']=byid['B5']['body'].replace('A filled point includes that threshold; an open point excludes it. Each upward jump equals the PMF mass at that count.','Filled points include the threshold; open points exclude it.')
# Remove center-environment top/bottom glue around tables throughout.
for item in steps:
 item['body']=item['body'].replace(r'\begin{center}',r'{\centering ').replace(r'\end{center}',r'\par}')
byid['B6']['body']=byid['B6']['body'].replace('For $\\Suc{0}<\\Suc{p}<\\Suc{1}$:',r'For $\Suc0<\Suc p<\Suc1$:\par')
byid['B7']['question']='Give the complete outdoor PMF and CDF in ascending USD order.'
byid['B8']['question']='Give the complete indoor PMF and CDF in ascending USD order.'
for id in ['B7','B8']:
 byid[id]['body']=byid[id]['body'].replace(r'\Mon{$Y_1=-24+24X$}',r'$\Mon{Y_1}=\Mon{-24}+\Mon{24}\Cnt X$').replace(r'\Mon{$Y_2=54-27X$}',r'$\Mon{Y_2}=\Mon{54}-\Mon{27}\Cnt X$')
 byid[id]['body']=byid[id]['body'].replace(r'}\n\Show{3}{',r'}\n\Show{3}{')
byid['B7']['body']=byid['B7']['body'].replace('increases with the count. The mass stays attached to its payoff.}',r'increases with the count.\par}')
byid['B7']['body']=byid['B7']['body'].replace(r'Below \Mon{USD $-24$}, the CDF is \Cum0; at or above \Mon{USD 48}, it is \Cum1. All other real PMF values have mass \Prb0.',r'Below \Mon{USD $-24$}: CDF \Cum0. At or above \Mon{USD 48}: CDF \Cum1. Other PMF values: \Prb0.')
byid['B8']['body']=byid['B8']['body'].replace(r'use \Cnt{$k=3,2,1,0$}.}',r'use \Cnt{$k=3,2,1,0$}.\par}')
byid['B10']['question']='Give complete distributions at the parameter endpoints.'
byid['B10']['body']=byid['B10']['body'].replace('These definitions avoid $0^0$.','Avoid $0^0$.').replace('Use the count or USD value $c$ from the table; the earlier PMF/CDF forms still apply.','Use each count or USD value $c$ in the table. The earlier forms still apply.')
byid['C1']['body']=byid['C1']['body'].replace('The interval includes one or two meets going ahead during the week; counts \\Cnt0 and \\Cnt3 are excluded.','One or two meets go ahead in the week; exclude \\Cnt0 and \\Cnt3.')
byid['C2']['question']='Find each strict-loss count event and its initial probability.'
byid['C2']['body']=byid['C2']['body'].replace(r'\[P_{p_0}(\Mon{Y_1}<\Mon0)=\qinit0=\Prb{\tfrac8{27}}\approx\Prb{0.2963}.\]',r'\[\begin{aligned}P_{p_0}(\Mon{Y_1}<\Mon0)&=\qinit0\\&=\Prb{\tfrac8{27}}\approx\Prb{0.2963}.\end{aligned}\]')
byid['C2']['body']=byid['C2']['body'].replace(r'\[P_{p_0}(\Mon{Y_2}<\Mon0)=\qinit3=\Prb{\tfrac1{27}}\approx\Prb{0.0370}.\]',r'\[\begin{aligned}P_{p_0}(\Mon{Y_2}<\Mon0)&=\qinit3\\&=\Prb{\tfrac1{27}}\approx\Prb{0.0370}.\end{aligned}\]')
byid['C2']['body']=byid['C2']['body'].replace('Dividing by \\Mon{$-27$} reverses the inequality. Here \\Cum{$F_{Y_2}(0)$} includes zero; the strict-loss probability excludes it.','The negative divisor reverses the inequality. A CDF at zero includes zero profit; a strict loss excludes it.')
# The complete monetary PMFs are already given, with zero elsewhere, in B7/B8.
# B6 concentrates on the count-to-payoff representation and its two supports.
byid['B6']['body']=byid['B6']['body'].split(r'\Show{4}')[0]
byid['B8']['body']=byid['B8']['body'].replace('All other real PMF values have mass', 'Other PMF values have mass')
byid['B8']['body']=byid['B8']['body'].replace(r'Below \Mon{USD $-27$}, the CDF is \Cum0; at or above \Mon{USD 54}, it is \Cum1. Other PMF values have mass \Prb0.',r'Below \Mon{USD $-27$}: CDF \Cum0. At or above \Mon{USD 54}: CDF \Cum1. Other PMF values: \Prb0.')
byid['B10']['body']=byid['B10']['body'].replace(r'At \Suc{$p=0$}, set \Prb{$q_0=1$} and other masses to \Prb0. At \Suc{$p=1$}, set \Prb{$q_3=1$} and other masses to \Prb0. Avoid $0^0$.',r'At \Suc{$p=0$}, \Prb{$q_0=1$}; at \Suc{$p=1$}, \Prb{$q_3=1$}. All other masses are \Prb0. Avoid $0^0$.')
byid['B10']['body']=byid['B10']['body'].replace('Use each count or USD value $c$ in the table. The earlier forms still apply.','Use each table value $c$. The earlier forms still apply.')
byid['C2']['body']=byid['C2']['body'].replace(r'&\iff\Cnt X<\Cnt1\\&\iff\Cnt X=\Cnt0.',r'&\iff\Cnt X<\Cnt1\iff\Cnt X=\Cnt0.').replace(r'&\iff\Cnt X>\Cnt2\\&\iff\Cnt X=\Cnt3.',r'&\iff\Cnt X>\Cnt2\iff\Cnt X=\Cnt3.')
byid['C2']['body']=byid['C2']['body'].replace(r'At \Cnt{$X=1$}, profit is \Mon{USD 0}; exclude that count.',r'Exclude \Cnt{$X=1$}: \Mon{zero profit}.').replace(r'At \Cnt{$X=2$}, profit is \Mon{USD 0}; exclude that count.',r'Exclude \Cnt{$X=2$}: \Mon{zero profit}.')

content=''
for s in steps:
 # csname supports numerical IDs without accidental TeX argument parsing.
 content+='\\expandafter\\newcommand\\csname Question'+s['id']+'\\endcsname{\\Question{'+s['question']+'}}\n'
 content+='\\expandafter\\newcommand\\csname Content'+s['id']+'\\endcsname{%\n\\csname Question'+s['id']+'\\endcsname\n'+s['body']+'}\n'
content+=r'''
\newcommand{\Mini}[1]{\GEInstructionfalse\ifGEMapComplete
  \csname Content#1\endcsname
\else\csname Question#1\endcsname\medskip
  \textit{Reasoning, representations and results to develop.}\fi}
'''

# Map geometry shared between opening and closing. No map frames in inventories.
maps={
 'TaskOne':(['A1','A2','A3'],[['A1','A2'],['A2','A3']]),
 'Masses':(['B1','B2','B3'],[['B1','B2'],['B1','B3']]),
 'CountDist':(['B4','B5'],[['B4','B5']]),
 'MoneyDist':(['B6','B7','B8','B9'],[['B6','B7'],['B6','B8'],['B8','B9']]),
 'TaskThree':(['C1','C2'],[]),
 'TaskFour':(['D1','D2','D3'],[['D1','D2'],['D1','D3']]),
}
def node(id,x,y,w='32mm',h='17mm',heading=None):
 return r'\GEProcessNode{'+id+'}{('+str(x)+','+str(y)+')}{'+(heading or id)+'}{'+w+'}{'+h+r'}{\Mini{'+id+'}}\n'
def edge(a,b):
 return r'\draw[ge process arrow] ('+a+r'.east) -- ('+b+r'.west);'+'\n'
maptex=''
for name,(ids,edges) in maps.items():
 maptex+='\\newcommand{\\Map'+name+'}{%\n\\begin{tikzpicture}[x=1cm,y=1cm]\n'
 if name=='MoneyDist': coords={'B6':(0,-1.25),'B7':(4.5,0),'B8':(4.5,-2.6),'B9':(9,-2.6)}
 elif name=='TaskOne': coords={id:(i*4.5,0) for i,id in enumerate(ids)}
 elif len(ids)==3: coords={ids[0]:(0,-1.25),ids[1]:(4.5,0),ids[2]:(4.5,-2.6)}
 else: coords={id:(i*5.2,0) for i,id in enumerate(ids)}
 for id in ids: maptex+=node(id,*coords[id])
 for a,b in edges: maptex+=edge(a,b)
 maptex+='\\end{tikzpicture}}\n'

# Task 2 = four groups. Ten substantive miniature fragments, one frame.
bids=[s['id'] for s in steps if s['id'].startswith('B')]
bcoords={'B1':(0,0),'B2':(3.1,0),'B3':(6.2,0),
 'B4':(0,-1.9),'B5':(3.1,-1.9),
 'B6':(0,-3.8),'B7':(3.1,-3.8),'B8':(6.2,-3.8),'B9':(9.3,-3.8),
 'B10':(9.3,0)}
maptex+='\\newcommand{\\MapTaskTwo}{%\n\\begin{tikzpicture}[x=1cm,y=1cm,ge process box/.append style={inner sep=1mm}]\n'
for id in bids: maptex+=node(id,*bcoords[id],w='24mm',h='6mm')
for a,b in [('B1','B2'),('B1','B3'),('B4','B5'),('B6','B7'),('B6','B8'),('B8','B9')]:
 if (a,b) in [('B1','B3'),('B6','B8')]:
  maptex+=r'\draw[ge process arrow] ('+a+'.south) -- ++(0,-.24) -| ('+b+'.south);\n'
 else: maptex+=edge(a,b)
for name,ids in [('Masses',['B1','B2','B3']),('Count',['B4','B5']),('Money',['B6','B7','B8','B9']),('Endpoints',['B10'])]:
 maptex+=r'\begin{scope}[on background layer]\node[ge process group,inner sep=2mm,fit='+''.join('('+i+')('+i+'-heading)' for i in ids)+'] (g'+name+') {};\\end{scope}\n'
 # no separate headings: map title and node IDs plus reading key below explain groups.
# Cross-group dependency routing, free right corridor for endpoint branch.
maptex+=r'''
% Masses feed both the count CDF and monetary distributions; the endpoint case
% instead uses the already established rules and degenerate count definition.
\coordinate (massjoin) at (4.7,-.9);
\draw[draw=GETeal,thick] (B2.south) -- (3.1,-.9) -- (massjoin);
\draw[draw=GETeal,thick] (B3.south) -- (6.2,-.9) -- (massjoin);
\draw[ge process arrow] (massjoin) -- (3.1,-.9) -- (B5-heading.north);
\draw[ge process arrow] (massjoin) -- (4.7,-2.9) -- (-1.55,-2.9) |- (B6.west);
\end{tikzpicture}}
'''

# Complete worked-example map, four padded bands retaining all 18 nodes.
groups=[('Model',['A1','A2','A3']),('Distributions',bids),('Events',['C1','C2']),('Expectations',['D1','D2','D3'])]
maptex+='\\newcommand{\\MapAll}{%\n\\begin{tikzpicture}[x=1cm,y=1cm,ge process box/.append style={inner sep=.5mm}]\n'
allcoords={}
for gi,(name,ids) in enumerate(groups):
 y=-gi*1.45
 for j,id in enumerate(ids):
  x=j*1.29
  allcoords[id]=(x,y); maptex+=node(id,x,y,w='8.7mm',h='4mm')
 maptex+=r'\begin{scope}[on background layer]\node[ge process group,inner sep=1.8mm,fit='+''.join('('+i+')('+i+'-heading)' for i in ids)+'] (all'+name+') {};\\end{scope}\n'
 maptex+=r'\node[ge process heading,anchor=west] at (4.1,'+str(y+.18)+') {'+name+'};\n' if gi!=1 else ''
# Within-band dependencies, arrows overlaid in free lower corridor for bypasses.
for a,b in [('A1','A2'),('A2','A3'),('B1','B2'),('B1','B3'),('B4','B5'),('B6','B7'),('B6','B8'),('B8','B9'),('B6','B10'),('D1','D2'),('D1','D3')]:
 xa,ya=allcoords[a]; xb,yb=allcoords[b]
 if xb-xa<1.4: maptex+=edge(a,b)
 else: maptex+=r'\draw[ge process arrow] ('+a+'.south) -- ++(0,-.26) -| ('+b+'.south);\n'
# Cross-task dependencies use the clear far-left corridor, enter west box edges.
maptex+=r'''
% Both mass branches are prerequisites of the initial CDF/payoff tables.
\coordinate (allmassjoin) at (3.1,-1.83);
\draw[draw=GETeal,thick] (B2.south) -- (1.29,-1.83) -- (allmassjoin);
\draw[draw=GETeal,thick] (B3.south) -- (2.58,-1.83) -- (allmassjoin);
\draw[ge process arrow] (allmassjoin) -- (5.16,-1.83) -- (B5.south);
\draw[ge process arrow] (allmassjoin) -- (6.45,-1.83) -- (B6.south);
% Group-level prerequisites use exterior corridors, avoiding node headings.
\draw[ge process arrow] (allModel.west) -- (-.95,0) |- (allDistributions.west);
\draw[ge process arrow] (allDistributions.west) -- (-1.13,-1.45) |- (allEvents.west);
\draw[ge process arrow] (allDistributions.west) -- (-1.43,-1.45) |- (allExpectations.west);
\end{tikzpicture}}
'''

metadata=r'''
\title{Binomial Models and Initial Expected Net Profits}
\subtitle{Grade 10 | Term 2 | Lesson 1}
\author{}\date{}
\newcommand{\GEOfficialCriterion}{\textbf{C4.} Applies the binomial distribution to fixed-trial financial situations by verifying its conditions and calculating probabilities using the binomial probability formula.}
\setbeamertemplate{title page}{\raggedright\vfill
{\color{GETeal}\usebeamerfont{subtitle}\insertsubtitle\par}\medskip
{\color{GEInk}\usebeamerfont{title}\inserttitle\par}\bigskip
{\normalsize\GEOfficialCriterion\par}\vfill}
'''
comments=r'''
% SOURCE BOUNDARIES (line numbers refer to source snapshot 2026-12-02):
% Practice: book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex
% Classroom: book/grade10/term_2/2-class_activities/G10_T2_L1_C4_classroom_activity.tex
% Selected: Worked example 1, Outdoor bicycle repairs or indoor maintenance lessons,
% statement 222-232; Tasks 1-4 and solutions 233-341. Exclude 349-end.
% Prerequisites: classroom 124-207; practice 1-127 (semantic wrappers/override),
% criterion 134; no variable-p expected-profit/break-even teaching is imported.
% LIVE LEGEND: G10-T2-C4-coordinated, registry highlights_g10_t2.tex:2783-2787.
% Eleven registered members: variable,support,second,p,q,size,mass,cum,cutoff,ops,assume.
% Shared renderer: highlights_compat_ttwo.tex:552-574, inherited concept fields
% and aliases in highlights_g10_t2.tex, highlights_roles.tex/highlights_palette.tex.
% Practice-local renderer override 110-121 REPLACES the shared row selection.
% Authoritative rendered inventory: trial events; indicator/count; fixed trial count;
% success/failure; money/rule; probability mass; cumulative probability; expectation;
% break-even probability. All nine rows copied, not the obsolete eleven-row view.
% The local override supplies notation/names/meanings; no unresolved inherited field.
% Break-even is legend-only and does not authorize a teaching extension.
% Delivered highlights ON; all semantic wrappers use inline GEHighlight.
% Palette aliases and renderer are resolved inline, with slide padding .5mm per side.
% PROCESS COVERAGE: Task 1 A1-A3; Task 2 B1-B10, nested Masses B1-B3,
% Count distribution B4-B5, Monetary distributions B6-B9, endpoint B10 single-frame;
% Task 3 C1-C2; Task 4 D1-D3. Equivalent nested pairs are not duplicated.
% Example overview/combined summary includes every instructional node, including B10.
% Each paired map uses one shared geometry and Mini content from the actual frames.
% Opening state shows questions and neutral placeholders only; closing state completes
% all fragments without replaying overlays. Map frames never map themselves.
% Graph added as a native representation of the source count CDF, no new data.
'''
frames=[]
def frame(id,title,body,src='',section=None):
 frames.append(dict(id=id,title=title,body=body,source=src,section=section))
def instruction(id):
 s=next(s for s in steps if s['id']==id)
 frame(id,s['title'],r'\GEInstructiontrue\csname Content'+id+r'\endcsname',s['source'])
def mapframe(id,title,name,complete,key=''):
 frame(id,title,('\\GEMapComplete'+('true' if complete else 'false')+'\n{\\centering \\Map'+name+'\\par}\n'+key),'process map: '+name)

frame('title','',r'\titlepage','metadata, official C4',section='Legend')
for i,name in enumerate(['One','Two','Three']):
 frame('legend'+str(i+1),'Highlight legend ('+str(i+1)+'/3)',r'\TeachLegend{\Legend'+name+'Rows}',f'practice local legend rows {i*3+1}-{i*3+3}')
# Basic content assembled below first. The one conditional recap is inserted later.
frame('context','Worked example 1: one week, two alternatives',r'''
A mechanic compares \Mon{outdoor bicycle repairs} with \Mon{indoor maintenance lessons} over one week with \Num{three} scheduled outdoor cycling meets.

Each meet independently goes ahead with initial probability \Suc{$p_0=1/3$}; otherwise it is cancelled. Observe all three outcomes.

Only one activity is chosen; both have capacity for all three meets and use the same outcomes.

\begin{center}\begin{tabular}{@{}lrr@{}}\toprule
\small Plan & \small Starting net amount (USD) & \small Change per meet (USD)\\\midrule
Outdoor repairs & $\Mon{-24}$ & $\Mon{+24}$\\
Indoor lessons & $\Mon{54}$ & $\Mon{-27}$\\\bottomrule
\end{tabular}\end{center}
All costs included. Events: \Cnt{$X=2$} and \Cnt{$1\leq X\leq2$}.
''','classroom:222-232',section='The weekly decision')
mapframe('example-open','Worked example: route through the four tasks','All',False,
 r'\small A: model and rules. B: complete distributions. C: events and losses. D: initial expectations.')
mapframe('task1-open','Task 1: binomial model and monetary rules','TaskOne',False)
for id in ['A1','A2','A3']:instruction(id)
mapframe('task1-close','Task 1 in review','TaskOne',True)
frames[-5]['section']='Task 1: model and rules'
mapframe('task2-open','Task 2: masses, supports, PMFs and CDFs','TaskTwo',False,r'\small B1--B3: masses. B4--B5: count. B6--B9: money. B10: endpoints.')
frames[-1]['section']='Task 2: distributions'
mapframe('masses-open','Masses: overview','Masses',False)
for id in ['B1','B2','B3']:instruction(id)
mapframe('masses-close','Masses: summary','Masses',True)
mapframe('count-open','Count distribution: overview','CountDist',False)
for id in ['B4','B5']:instruction(id)
mapframe('count-close','Count distribution: summary','CountDist',True)
mapframe('money-open','Monetary distributions: overview','MoneyDist',False)
for id in ['B6','B7','B8','B9']:instruction(id)
mapframe('money-close','Monetary distributions: summary','MoneyDist',True)
instruction('B10')
mapframe('task2-close','Task 2: complete combined map','TaskTwo',True,r'\small B1--B3: masses. B4--B5: count. B6--B9: money. B10: endpoints.')
mapframe('task3-open','Task 3: count probabilities and strict losses','TaskThree',False,
 'The two branches use the distributions and monetary rules already established.')
frames[-1]['section']='Task 3: events and losses'
for id in ['C1','C2']:instruction(id)
mapframe('task3-close','Task 3 in review','TaskThree',True)
mapframe('task4-open','Task 4: initial expected net profits','TaskFour',False)
frames[-1]['section']='Task 4: initial expectations'
for id in ['D1','D2','D3']:instruction(id)
mapframe('task4-close','Task 4 in review','TaskFour',True)
mapframe('example-close','Worked example: complete combined task map','All',True,
 r'\small A: model and rules. B: complete distributions. C: events and losses. D: initial expectations.')
frame('synthesis','What this weekly example shows',r'''
\Num{Three fixed trials}, \Evt{two outcomes}, independence and a \Suc{common probability} justify the binomial count model.

The same \Cnt{count} gives different \Mon{monetary outcomes}. Sort payoffs before accumulating a CDF; a decreasing rule reverses count order.

A strict loss excludes \Mon{zero profit}: repairs lose only at \Cnt{$X=0$}; lessons lose only at \Cnt{$X=3$}.

Initially, expected weekly net profits are \Exp{USD 0} for repairs and \Exp{USD 27} for lessons. These are long-run averages, not guaranteed weekly results.
''','classroom:233-341',section='Synthesis')
# FINAL ASSEMBLY: completed basic teaching legend spans 3 logical frames.
context=next(f for f in frames if f['id']=='context')
context['body']=context['body'].replace(r'\begin{center}',r'{\centering ').replace(r'\end{center}',r'\par}')
assert sum(f['id'].startswith('legend') for f in frames)==3
frames.insert(4,dict(id='ge-opening-legend-recap',title='Highlight legend recap',body=r'''
\begin{columns}[T,onlytextwidth]\begin{column}{.485\textwidth}
\RecapBlock{\RecapLeftRows}
\end{column}\begin{column}{.485\textwidth}
\RecapBlock{\RecapRightRows}
\end{column}\end{columns}
''',source='derived same nine rows, notation/concept only, no reveals',section=None))
source_map='\n% FINAL LOGICAL FRAME MAP (overlays do not increment these IDs):\n'
for i,f in enumerate(frames,1):source_map+=f'% {i:02d} [{f["id"]}] {f["source"]}\n'
body='\\begin{document}\n'
for f in frames:
 if f['section']:body+='\\section{'+f['section']+'}\n'
 body+='% '+f['id']+': '+f['source']+'\n'
 body+='\\begin{frame}[t,label='+f['id']+']{'+f['title']+'}\n'+f['body']+'\n\\end{frame}\n'
body+='\\end{document}\n'
deck=preamble+roles+helper+legend+content+maptex+metadata+comments+source_map+body
# Keep relations and binary operators outside all short semantic markers.
def math_text_atoms(m):
 role,expr=m.groups()
 parts=re.split(r'(\\leq|\\geq|=|<|>)',expr)
 return '$'+''.join(part if i%2 else '\\'+role+'{'+part.strip()+'}' for i,part in enumerate(parts))+'$'
deck=re.sub(r'\\(Cnt|Suc|Fail|Prb|Mon|Exp|Num)\{\$([^$]+)\$\}',math_text_atoms,deck)
def separate_sum(m):
 return '+'.join('\\Cum{'+x+'}' for x in m[1].split('+'))
deck=re.sub(r'\\Cum\{(q_\d(?:\+q_\d)+)\}',separate_sum,deck)
deck=deck.replace(r'\Prb{(8+12+6+1)/27}',r'(\Prb8+\Prb{12}+\Prb6+\Prb1)/\Prb{27}')
deck=deck.replace(r'\Prb{\tfrac{12+6}{27}}',r'\tfrac{\Prb{12}+\Prb6}{\Prb{27}}')
deck=deck.replace('A: model and rules. B: complete distributions. C: events and losses. D: initial expectations.','A: Model. B: Distributions. C: Events. D: Expectations.')
OUT.write_text(deck,encoding='utf-8')
(WORK/'inventory.json').write_text(json.dumps({'frames':frames,'steps':steps,'legend_rows':rows,'source_hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [practice,classroom]}},indent=2))
print(f'Wrote {OUT}; {len(frames)} frames; {len(steps)} instructional nodes; 9 legend rows.')
