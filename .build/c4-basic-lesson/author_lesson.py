from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'book/grade10/term_2/3-slides/G10_T2_L1_C4_slides_basic_example.tex'
starter=(ROOT/'.agents/skills/global-economics-slides/assets/beamer_starter.tex').read_text()
existing=(ROOT/'book/grade10/term_2/3-slides/G10_T2_L1_C4_slides.tex').read_text()
preamble=starter[:starter.index('% Define source-derived role colors here.')]
palette=existing[existing.index('\\definecolor{GTenHLValue}'):existing.index('% Use \\definecolor{MeaningfulRoleName}')]
renderer=starter[starter.index('\\newlength{\\GEHighlightVerticalPadding}'):starter.index('% When qualifying processes/task maps are present')]
helpers=(ROOT/'.agents/skills/math-summary-diagrams-slides/assets/beamer_process_maps.tex').read_text()
local=r'''
% Local supplement only: warm brown is distinct from inherited probability,
% event, count, green monetary and gold expectation marker families.
\definecolor{ArrangementColor}{HTML}{98502C}
\newcommand{\Arr}[1]{\GEHighlight{ArrangementColor}{#1}}
\newcommand{\Cnt}[1]{\GEHighlight{GTenHLValue}{#1}}
\newcommand{\Num}[1]{\GEHighlight{G11T2C1Sample}{#1}}
\newcommand{\Evt}[1]{\GEHighlight{GTenHLOutcome}{#1}}
\newcommand{\Suc}[1]{\GEHighlight{MathHLSuccessColor}{#1}}
\newcommand{\Fail}[1]{\GEHighlight{MathHLComplementColor}{#1}}
\newcommand{\Prb}[1]{\GEHighlight{GTenHLProbability}{#1}}
\newcommand{\Cum}[1]{\GEHighlight{MathHLCumulativeColor}{#1}}
\newcommand{\Mon}[1]{\GEHighlight{GTenHLSecond}{#1}}
\newcommand{\Fun}[1]{\GEHighlight{G10T2C3FunctionColor}{#1}}
\newcommand{\Exp}[1]{\GEHighlight{ExpectedValueColor}{#1}}
\newcommand{\Mass}[1]{\Prb{m_X(}\Cnt{#1}\Prb{)}}
\newcommand{\CDF}[1]{\Cum{F_X(}\Cnt{#1}\Cum{)}}
\newcommand{\Exact}[1]{\Prb{P(}\Cnt{X}=\Cnt{#1}\Prb{)}}
\newcommand{\AtMost}[1]{\Cum{P(}\Cnt{X}\leq\Cnt{#1}\Cum{)}}
\newcommand{\Seq}[1]{\Evt{\texttt{#1}}}
\newcommand{\Ask}[1]{\textbf{Predict:} #1\par}
\newif\ifGEInstruction
\GEInstructiontrue
\newif\ifGEMapComplete
\newcommand{\Show}[2]{\ifGEInstruction\visible<#1->{#2}\else#2\fi}
\newcommand{\GeneralMass}{\Exact{k}=\Arr{\binom{n}{k}}\,\Suc{p}^{\Cnt{k}}\,\Fail{(1}-\Suc{p}\Fail{)}^{\Num{n}-\Cnt{k}}}
\newcommand{\GeneralCDF}{\CDF{t}=\begin{cases}
 \Cum{0},&\Cnt{t}<\Cnt{0},\\[6pt]
 \displaystyle\sum_{\Cnt{j}=\Cnt{0}}^{\Cnt{\lfloor t\rfloor}}
 \Arr{\binom{n}{j}}\Suc{p}^{\Cnt{j}}\Fail{(1}-\Suc{p}\Fail{)}^{\Num{n}-\Cnt{j}},&\Cnt{0}\leq\Cnt{t}<\Num{n},\\[6pt]
 \Cum{1},&\Cnt{t}\geq\Num{n}.
 \end{cases}}
\newcommand{\NumericalCDF}{\CDF{t}=\begin{cases}
 \Cum{0.0000},&\Cnt{t}<\Cnt{0},\\[3pt]
 \Cum{81/625}=\Cum{0.1296},&\Cnt{0}\leq\Cnt{t}<\Cnt{1},\\[3pt]
 \Cum{297/625}=\Cum{0.4752},&\Cnt{1}\leq\Cnt{t}<\Cnt{2},\\[3pt]
 \Cum{513/625}=\Cum{0.8208},&\Cnt{2}\leq\Cnt{t}<\Cnt{3},\\[3pt]
 \Cum{609/625}=\Cum{0.9744},&\Cnt{3}\leq\Cnt{t}<\Cnt{4},\\[3pt]
 \Cum{1.0000},&\Cnt{t}\geq\Cnt{4}.
 \end{cases}}
% Exact graph datasets; no connecting PMF curve; no vertical CDF segments.
\newcommand{\PMFGraph}{%
 \ifGTenHighlights\colorlet{MassInk}{GTenHLProbability!60!black}\else\colorlet{MassInk}{black}\fi
 \begin{tikzpicture}[x=1.75cm,y=7cm]
 \path[use as bounding box] (-.8,-.17) rectangle (5,.55);
 \draw[->] (-.4,0)--(4.7,0) node[right] {$\Cnt{k}$};
 \draw[->] (-.4,0)--(-.4,.46) node[above] {$\Mass{k}$};
 \foreach \y in {.1,.2,.3,.4}{\draw (-.43,\y)--(-.4,\y) node[left] {\small\Prb{\y}};}
 \foreach \x/\y in {0/.1296,1/.3456,2/.3456,3/.1536,4/.0256}{
  \draw[MassInk,very thick] (\x,0)--(\x,\y);
  \fill[MassInk] (\x,\y) circle(2pt);
  \node[above] at (\x,\y) {\small\Prb{\y}};
  \draw (\x,0)--(\x,-.008) node[below] {$\Cnt{\x}$};}
 \node at (2.1,-.10) {\Cnt{Paid orders by weekend end}};
 \end{tikzpicture}}
\newcommand{\CDFGraph}{%
 \ifGTenHighlights\colorlet{CDFInk}{MathHLCumulativeColor!60!black}\else\colorlet{CDFInk}{black}\fi
 \begin{tikzpicture}[x=1.45cm,y=3.6cm]
 \path[use as bounding box] (-1,-.30) rectangle (5.8,1.34);
 \draw[->] (-.65,0)--(5.1,0) node[right] {$\Cnt{t}$};
 \draw[->] (-.65,0)--(-.65,1.16) node[above] {$\CDF{t}$};
 \draw[CDFInk,very thick,<-] (-.55,0)--(0,0);
 \draw[CDFInk,very thick] (0,.1296)--(1,.1296) (1,.4752)--(2,.4752)
  (2,.8208)--(3,.8208) (3,.9744)--(4,.9744);
 \draw[CDFInk,very thick,->] (4,1)--(5,1);
 \foreach \x/\y in {0/.1296,1/.4752,2/.8208,3/.9744,4/1}{\fill[CDFInk] (\x,\y) circle(2pt);}
 \foreach \x/\y in {0/0,1/.1296,2/.4752,3/.8208,4/.9744}{\draw[CDFInk,fill=white,thick] (\x,\y) circle(2pt);}
 \foreach \x in {0,1,2,3,4}{\draw (\x,0)--(\x,-.02) node[below] {$\Cnt{\x}$};}
 \foreach \y in {0,.5,1}{\node[left] at (-.65,\y) {\small\Cum{\y}};}
 \node at (2.1,-.23) {\Cnt{Threshold in paid orders}};
 \end{tikzpicture}}
% Faithful resolved source inventory, stored once, in rendered order.
% Origin: practice lines 120--142, document-local G10-T2-C4-coordinated
% override -> HighlightConciseTable (no filtering) -> CoordinatedTermTwoPalette.
% Palette chain: HighlightBasePalette -> HighlightRegistryPalette -> opt-in.
% The shared registry by itself does NOT reproduce this practice legend.
\newcommand{\LegendOneRows}[1]{%
 #1{$\Evt{E_j},\Evt{E_j^c}$}{\Evt{Trial events}}{Success and failure on one trial.}%
 #1{$\Cnt{B_j}$; $\Cnt{X,k}$}{\Cnt{Indicator; count}}{One binary result; total successes and a possible count.}%
 #1{$\Num{n}$}{\Num{Fixed trial count}}{Number observed, chosen beforehand.}%
}
\newcommand{\LegendTwoRows}[1]{%
 #1{$\Suc{p}$; $\Fail{1}-\Suc{p}$}{\Suc{Success}; \Fail{failure}}{Complementary probabilities for one trial.}%
 #1{$\Mon{Y_i},\Mon{a_i},\Mon{b_i}$; $\Fun{f_i}$}{\Mon{Money}; \Fun{rule}}{Net profit, starting amount, change per success; rule from count to money.}%
 #1{$\Prb{m_X(}\Cnt{k}\Prb{)},\Prb{q_k(}\Suc{p}\Prb{)}$}{\Prb{Probability mass}}{Exact-count probability; the argument $\Suc{p}$ identifies its setting.}%
}
\newcommand{\LegendThreeRows}[1]{%
 #1{$\CDF{t}$}{\Cum{Cumulative probability}}{Probability through a count or monetary threshold; the argument retains its own role.}%
 #1{$\Exp{\mathbb E[}\Mon{Y_i}\Exp{]}$}{\Exp{Expectation}}{Long-run average net payoff.}%
 #1{$\Suc{p_i^*}$}{\Suc{Break-even probability}}{Trial probability making one expectation zero.}%
}
\newcommand{\TeachRow}[3]{#1&#2&#3\\[9pt]}
\newcommand{\RecapRow}[3]{#1&#2\\[4pt]}
\newcommand{\TeachingLegend}[1]{\begingroup\small
 \begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{.28\linewidth}>{\raggedright\arraybackslash}p{.26\linewidth}>{\raggedright\arraybackslash}X@{}}
 \toprule Symbol or notation&Concept&Brief meaning\\\midrule #1{\TeachRow}\bottomrule
 \end{tabularx}\endgroup}
\newcommand{\RecapBlock}[1]{\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{.48\linewidth}>{\raggedright\arraybackslash}X@{}}
 \toprule Symbol or notation&Concept\\\midrule #1{\RecapRow}\bottomrule\end{tabularx}}
\hypersetup{pdftitle={Four sticker customers: deriving the binomial PMF and CDF},pdfauthor={}}
\title{From customer outcomes to the binomial distribution}
\author{}\date{}
'''

frames=[]
def add(id,title,prompt,body):
    frames.append(dict(id=id,title=title,prompt=prompt,body=body))

add('A1','One customer: one trial','What counts as success?',r'''
A \Num{trial} is observing one customer's decision by weekend end.
\Ask{What are the two possible results?}
\Show{2}{\begin{tabularx}{\linewidth}{@{}lXl@{}}\toprule
 Result&Meaning&Probability\\\midrule
 \Evt{S}: \Evt{success}&Customer places a paid sticker order&$\Suc{p}=\Suc{2/5}$\\[6pt]
 \Evt{F}: \Evt{failure}&Customer places no order&$\Fail{1}-\Suc{p}=\Fail{3/5}$\\\bottomrule
 \end{tabularx}}
\medskip
\Show{3}{The two probabilities add to $1$: $1-\Suc{2/5}=\Fail{3/5}$.
\par ``Success'' names the outcome we \Cnt{count}: a paid order.}
''')
add('A2','One result and the total count','How can four binary results make a count?',r'''
Record \Cnt{1} for an order and \Cnt{0} for no order.
\[
 \Cnt{B_j}=\begin{cases}\Cnt{1},&\Evt{S}\text{ for customer }j,\\[4pt]
 \Cnt{0},&\Evt{F}\text{ for customer }j.\end{cases}
\]
Here $j$ labels a customer: first, second, third or fourth.
\Ask{What total would the results 1, 0, 1, 0 give?}
\Show{2}{\[\Cnt{X}=\Cnt{B_1}+\Cnt{B_2}+\Cnt{B_3}+\Cnt{B_4}
 =\Cnt{1}+\Cnt{0}+\Cnt{1}+\Cnt{0}=\Cnt{2}.\]}
\Show{3}{$\Cnt{B_1}=\Cnt{1}$ describes one customer; $\Cnt{X}=\Cnt{2}$ describes
the total. Before observation, $\Cnt{X}$ could be $\Cnt{0,1,2,3,4}$.}
''')
add('A3','Why this model fits the four customers','Which assumptions justify the model?',r'''
\begin{tabularx}{\linewidth}{@{}p{.27\linewidth}X@{}}\toprule
 Requirement&In this weekend\\\midrule
 \Num{Fixed trial count}&Observe all \Num{4} customers, chosen beforehand.\\[7pt]
 \Evt{Two outcomes}&Paid order or no order: exactly one occurs for each customer.\\[7pt]
 \Evt{Independence}&Knowing other decisions does not change a customer's order probability.\\[7pt]
 \Suc{Common probability}&Every customer has the same chance $\Suc{p}=\Suc{2/5}$.\\\bottomrule
\end{tabularx}
\medskip
\Show{2}{Independence is an assumption in the problem. It allows us to
\textbf{multiply the four individual probabilities} for a specified sequence.}
''')
add('A4','Write the outcomes: zero, one or two orders','List sequences by their success count.',r'''
Each position refers to the same customer, in order: 1, 2, 3, 4.
Thus \Seq{SFSF} means orders from customers 1 and 3 only.
\medskip
\begin{tabularx}{\linewidth}{@{}cXc@{}}\toprule
 \Cnt{X}&Sequences&\Arr{Number}\\\midrule
 \Cnt{0}&\Seq{FFFF}&\Arr{1}\\[8pt]
 \Cnt{1}&\Seq{SFFF}, \Seq{FSFF}, \Seq{FFSF}, \Seq{FFFS}&\Arr{4}\\[8pt]
 \Cnt{2}&\Seq{SSFF}, \Seq{SFSF}, \Seq{SFFS},\newline
 \Seq{FSSF}, \Seq{FSFS}, \Seq{FFSS}&\Arr{6}\\\bottomrule
\end{tabularx}
\Show{2}{\medskip Each sequence is a different complete weekend outcome.}
''')
add('A5','Complete the outcome space','Are all sixteen sequences equally likely?',r'''
\begin{tabularx}{\linewidth}{@{}cXc@{}}\toprule
 \Cnt{X}&Remaining sequences&\Arr{Number}\\\midrule
 \Cnt{3}&\Seq{SSSF}, \Seq{SSFS}, \Seq{SFSS}, \Seq{FSSS}&\Arr{4}\\[8pt]
 \Cnt{4}&\Seq{SSSS}&\Arr{1}\\\bottomrule
\end{tabularx}
\medskip
There are $2\times2\times2\times2=16$ sequences in all.
The group sizes are $\Arr{1},\Arr{4},\Arr{6},\Arr{4},\Arr{1}$.
\Ask{Does a list of 16 outcomes make each chance $1/16$?}
\Show{2}{No. \Evt{S} has chance $\Suc{2/5}$, while \Evt{F} has chance $\Fail{3/5}$.
The 16 sequences are \textbf{not equally likely}.}
\Show{3}{\par Group size divided by 16 would therefore give the wrong probabilities.}
''')
add('B1','One specified sequence: SSFF','Multiply which four probabilities?',r'''
\Ask{How can we find the chance of exactly this sequence?}
\begin{center}\begin{tabular}{@{}lcccc@{}}\toprule
 Customer&1&2&3&4\\\midrule
 Result&\Evt{S}&\Evt{S}&\Evt{F}&\Evt{F}\\[7pt]
 Probability&$\Suc{2/5}$&$\Suc{2/5}$&$\Fail{3/5}$&$\Fail{3/5}$\\\bottomrule
\end{tabular}\end{center}
\Show{2}{Independence keeps each factor unchanged when the other results are known:
\[\Prb{P(}\Evt{\texttt{SSFF}}\Prb{)}
 =\Suc{\frac25}\times\Suc{\frac25}\times\Fail{\frac35}\times\Fail{\frac35}.\]}
\Show{3}{All four specified results must occur together: \textbf{multiply within one sequence}.}
''')
add('B2','Repeated factors become exponents','What does each exponent count?',r'''
The four factors for \Seq{SSFF} are
\[\Suc{\frac25}\times\Suc{\frac25}\times\Fail{\frac35}\times\Fail{\frac35}.
\]
\Ask{Which factor repeats twice?}
\Show{2}{\[
 \Prb{P(}\Evt{\texttt{SSFF}}\Prb{)}
 =\left(\Suc{\frac25}\right)^{\Cnt{2}}
  \left(\Fail{\frac35}\right)^{\Cnt{2}}
 =\Prb{\frac{36}{625}}=\Prb{0.0576}.
\]}
\Show{3}{The first exponent counts \Cnt{2} successes; the second counts \Cnt{2} failures.
\par Rearranging two S's and two F's only rearranges these same factors.
Independence and common probabilities make the product unchanged.}
''')
add('B3','Exactly two orders: add alternatives','Which six sequences give X = 2?',r'''
The six sequences giving $\Cnt{X}=\Cnt{2}$ are
\begin{center}\Seq{SSFF}, \Seq{SFSF}, \Seq{SFFS}, \Seq{FSSF}, \Seq{FSFS}, \Seq{FFSS}.\end{center}
Only one complete sequence can occur: these alternatives are \Evt{mutually exclusive}.
\Ask{Should we multiply or add their probabilities?}
\Show{2}{\[
 \begin{aligned}\Exact{2}
 &=\Prb{\frac{36}{625}}+\Prb{\frac{36}{625}}+\Prb{\frac{36}{625}}\\[4pt]
 &\quad+\Prb{\frac{36}{625}}+\Prb{\frac{36}{625}}+\Prb{\frac{36}{625}}.
 \end{aligned}\]}
\Show{3}{\textbf{Add across alternative sequences}: the events cannot happen together.}
''')
add('B4','Abbreviate the repeated addition','Why does a factor of six appear?',r'''
We have added \Arr{six} equal probabilities, one for each admissible sequence.
\[
 \begin{aligned}
 \Exact{2}&=\Arr{6}\times\Prb{\frac{36}{625}}\\[5pt]
 &=\Arr{6}\left(\Suc{\frac25}\right)^{\Cnt{2}}
              \left(\Fail{\frac35}\right)^{\Cnt{2}}\\[5pt]
 &=\Prb{\frac{216}{625}}=\Prb{0.3456}.
 \end{aligned}
\]
\Show{2}{\Arr{6} counts alternatives; it is not another customer's probability.
\par The powers describe one sequence; the coefficient accounts for all six.}
''')
add('C1','Count success positions before naming a formula','Why divide 4 times 3 by 2?',r'''
Choosing two success positions fixes the other two as failures.
\begin{center}\begin{tabular}{@{}ccc@{}}\toprule
 \Arr{\{1,2\}}: \Seq{SSFF}&\Arr{\{1,3\}}: \Seq{SFSF}&\Arr{\{1,4\}}: \Seq{SFFS}\\[7pt]
 \Arr{\{2,3\}}: \Seq{FSSF}&\Arr{\{2,4\}}: \Seq{FSFS}&\Arr{\{3,4\}}: \Seq{FFSS}\\\bottomrule
\end{tabular}\end{center}
\Ask{Does choosing a first position then a second overcount?}
\Show{2}{There are $4\times3=12$ ordered choices. But $(1,3)$ and $(3,1)$
select the same pair. Every pair occurs twice.}
\Show{3}{\[\text{Number of distinct pairs}=\Arr{\frac{4\times3}{2}}=\Arr{6}.\]}
''')
add('C2','Factorial notation counts orderings','What do factorials count?',r'''
\textbf{Factorial} is a short name for a descending product:
\[\Arr{4!}=4\times3\times2\times1=\Arr{24}.
\qquad \Arr{2!}=2\times1=\Arr{2}.\]
\Show{2}{For $\Num{n}$ distinct positions, $\Arr{n!}$ counts their orderings:
$n$ choices first, then $n-1$, down to one.
\par $\Arr{k!}$ counts orderings of $\Cnt{k}$ selected positions;
$\Arr{(n-k)!}$ counts orderings of the remaining $\Num{n}-\Cnt{k}$ positions.}
\Ask{How many ways can we arrange no selected positions?}
\Show{3}{Exactly one: leave the selection empty. So $\Arr{0!}=\Arr{1}$.
\par An empty product is $1$: it adds no factor to an existing product.}
''')
add('C3','A combination counts selections, not their order','Why divide by both factorials?',r'''
Order all $\Num{n}$ positions in $\Arr{n!}$ ways, then select the first $\Cnt{k}$.
\Show{2}{A fixed selection is repeated $\Arr{k!}$ times by reordering the selected
positions, and $\Arr{(n-k)!}$ times by reordering the unselected ones.}
\Show{3}{\[
 \Arr{\binom{n}{k}}=\frac{\Arr{n!}}{\Arr{k!}\,\Arr{(n-k)!}}.
 \qquad
 \Arr{\binom42}=\frac{\Arr{4!}}{\Arr{2!}\,\Arr{2!}}=\Arr{6}.
\]}
\Show{3}{Read $\Arr{\binom nk}$ as ``$n$ choose $k$'': the number of ways to
choose $\Cnt{k}$ success positions from $\Num{n}$ positions.
\par Division removes repeated orderings of the \textbf{same selection}.}
''')
add('C4','Build the general exact-count equation','How do sequence chance and sequence count combine?',r'''
For $\Num{n}$ independent trials with the same chance $\Suc{p}$:
\begin{tabularx}{\linewidth}{@{}lX@{}}\toprule
 Part&What it contributes\\\midrule
 $\Arr{\binom nk}$&Number of admissible sequences with $\Cnt{k}$ successes.\\[7pt]
 $\Suc{p}^{\Cnt{k}}$&The $\Cnt{k}$ success factors in each sequence.\\[7pt]
 $\Fail{(1}-\Suc{p}\Fail{)}^{\Num{n}-\Cnt{k}}$&The $\Num{n}-\Cnt{k}$ failure factors in each sequence.\\\bottomrule
\end{tabularx}
\Show{2}{\[\GeneralMass,\qquad \Cnt{k}=\Cnt{0},\ldots,\Num{n}.\]}
\Show{3}{The last two parts multiply within a sequence. Multiplying by the
number of sequences abbreviates adding their equal, disjoint probabilities.}
''')
add('C5','Now name the binomial distribution','Which symbols are fixed, and which can vary?',r'''
This count has a \textbf{binomial distribution}, written
\[\Cnt{X}\sim\operatorname{Bin}(\Num{n},\Suc{p}).\]
\begin{tabularx}{\linewidth}{@{}lX@{}}\toprule
 Symbol&Meaning in this weekend\\\midrule
 $\Num{n}=\Num{4}$&Fixed number of customer trials.\\[5pt]
 $\Suc{p}=\Suc{2/5}$&Fixed success chance for each customer.\\[5pt]
 $\Cnt{X}$&Random total: not known until the decisions are observed.\\[5pt]
 $\Cnt{k}$&One possible value of $\Cnt{X}$: $\Cnt{0,1,2,3,4}$.\\\bottomrule
\end{tabularx}
\Show{2}{\[\Exact{2}=\Arr{\binom42}
 \left(\Suc{\frac25}\right)^{\Cnt2}
 \left(\Fail{\frac35}\right)^{\Num4-\Cnt2}=\Prb{\frac{216}{625}}.\]}
''')
add('D1','No paid orders: develop the first mass','What is the only sequence for zero orders?',r'''
\Ask{Which customer results give $\Cnt{X}=\Cnt{0}$?}
\Show{2}{Only \Seq{FFFF}: \Arr{one} sequence, four failure factors.
\[
 \Exact{0}=\Arr{1}\times\Fail{\frac35}\times\Fail{\frac35}
 \times\Fail{\frac35}\times\Fail{\frac35}
 =\Prb{\frac{81}{625}}=\Prb{0.1296}.
\]}
\Show{3}{There are \textbf{no success factors}. Multiplying by nothing extra
leaves the product unchanged: its multiplier is $\Suc{1}$.
\par This is why $\Suc{p}^{\Cnt0}=\Suc{1}$ here, and
$\Arr{\binom40}=\Arr{1}$ counts the empty success selection.}
''')
add('D2','Exactly one paid order','How many positions can contain the success?',r'''
\Seq{SFFF}, \Seq{FSFF}, \Seq{FFSF}, \Seq{FFFS}.
\medskip
There are \Arr{4} choices for the single success position.
Each sequence has one success factor and three failure factors.
\Show{2}{\[
 \begin{aligned}\Exact{1}
 &=\Arr{4}\times\Suc{\frac25}\times\Fail{\frac35}\times\Fail{\frac35}\times\Fail{\frac35}\\[6pt]
 &=\Arr{4}\left(\Suc{\frac25}\right)^{\Cnt1}\left(\Fail{\frac35}\right)^{\Cnt3}\\[6pt]
 &=\Arr{4}\times\Prb{\frac{54}{625}}=\Prb{\frac{216}{625}}=\Prb{0.3456}.
 \end{aligned}\]}
''')
add('D3','Exactly two paid orders: reuse the derivation','Which parts of the earlier reasoning reappear?',r'''
\Seq{SSFF}, \Seq{SFSF}, \Seq{SFFS}, \Seq{FSSF}, \Seq{FSFS}, \Seq{FFSS}.
\medskip
\Arr{6} success-position choices; two success and two failure factors per sequence.
\Show{2}{\[
 \begin{aligned}\Exact{2}
 &=\Arr{6}\times\Suc{\frac25}\times\Suc{\frac25}\times\Fail{\frac35}\times\Fail{\frac35}\\[6pt]
 &=\Arr{6}\left(\Suc{\frac25}\right)^{\Cnt2}\left(\Fail{\frac35}\right)^{\Cnt2}\\[6pt]
 &=\Arr{6}\times\Prb{\frac{36}{625}}=\Prb{\frac{216}{625}}=\Prb{0.3456}.
 \end{aligned}\]}
''')
add('D4','Exactly three paid orders','Can choosing the failure position simplify counting?',r'''
\Seq{SSSF}, \Seq{SSFS}, \Seq{SFSS}, \Seq{FSSS}.
\medskip
Choose the one failure position in \Arr{4} ways. The other three are successes.
\Show{2}{\[
 \begin{aligned}\Exact{3}
 &=\Arr{4}\times\Suc{\frac25}\times\Suc{\frac25}\times\Suc{\frac25}\times\Fail{\frac35}\\[6pt]
 &=\Arr{4}\left(\Suc{\frac25}\right)^{\Cnt3}\left(\Fail{\frac35}\right)^{\Cnt1}\\[6pt]
 &=\Arr{4}\times\Prb{\frac{24}{625}}=\Prb{\frac{96}{625}}=\Prb{0.1536}.
 \end{aligned}\]}
''')
add('D5','All four customers place paid orders','What is the only sequence for four orders?',r'''
\Ask{How many arrangements have four successes?}
\Show{2}{Only \Seq{SSSS}: \Arr{one} sequence, four success factors.
\[
 \Exact{4}=\Arr{1}\times\Suc{\frac25}\times\Suc{\frac25}
 \times\Suc{\frac25}\times\Suc{\frac25}
 =\Prb{\frac{16}{625}}=\Prb{0.0256}.
\]}
\Show{3}{There are \textbf{no failure factors}, so their multiplier is $\Fail{1}$.
\par Thus $(\Fail{3/5})^{\Cnt0}=\Fail{1}$ here, and
$\Arr{\binom44}=\Arr{1}$ counts the single choice of all four positions.
\par Compare: \Seq{FFFF} has probability $\Prb{81/625}$, so these sequences are not equally likely.}
''')
add('D6','Assemble the complete probability mass function','Collect the five masses already developed.',r'''
The \Prb{probability mass function (PMF)} gives the chance of each exact count:
$\Mass{k}=\Exact{k}$.
\begin{center}\begin{tabular}{@{}ccccc@{}}\toprule
 $\Cnt{k}$&\Arr{Sequences}&Probability product&Exact mass&Decimal\\\midrule
 \Cnt0&\Arr1&$\Arr1(\Fail{3/5})^{\Cnt4}$&$\Prb{81/625}$&\Prb{0.1296}\\[5pt]
 \Cnt1&\Arr4&$\Arr4(\Suc{2/5})(\Fail{3/5})^{\Cnt3}$&$\Prb{216/625}$&\Prb{0.3456}\\[5pt]
 \Cnt2&\Arr6&$\Arr6(\Suc{2/5})^{\Cnt2}(\Fail{3/5})^{\Cnt2}$&$\Prb{216/625}$&\Prb{0.3456}\\[5pt]
 \Cnt3&\Arr4&$\Arr4(\Suc{2/5})^{\Cnt3}(\Fail{3/5})$&$\Prb{96/625}$&\Prb{0.1536}\\[5pt]
 \Cnt4&\Arr1&$\Arr1(\Suc{2/5})^{\Cnt4}$&$\Prb{16/625}$&\Prb{0.0256}\\\bottomrule
 \end{tabular}\end{center}
\Show{2}{$\Mass{x}=\Prb0$ for every other real $\Cnt{x}$, including nonintegers.
For example, $\Mass{2.5}=\Prb{0.0000}$: a count cannot be 2.5.}
''')
add('D7','Check that no probability is missing','Why must the masses add to one?',r'''
The five count events are disjoint, and every sequence belongs to one of them.
\Ask{What must the probability of their union be?}
\Show{2}{\[
 \begin{aligned}
 \Exact0+\Exact1+\Exact2+\Exact3+\Exact4
 &=\frac{\Prb{81}+\Prb{216}+\Prb{216}+\Prb{96}+\Prb{16}}{625}\\[7pt]
 &=\Prb{\frac{625}{625}}=\Prb{1}.
 \end{aligned}\]}
\Show{3}{Exactly one of the counts $\Cnt{0,1,2,3,4}$ must occur.
Total probability $\Prb1$ means the PMF covers every possible weekend.}
''')
add('D8','The PMF as a discrete graph','How high is each exact-count mass?',r'''
\begin{center}\PMFGraph\end{center}
Each filled dot shows the chance of \textbf{exactly} that number of paid orders.
The stems are guides; possible counts are the five integers only.
''')
add('E1','From exact counts to accumulated probability','What is the probability of at most t orders?',r'''
\Ask{What is the probability of at most $\Cnt{t}$ orders?}
\Show{2}{The \Cum{cumulative distribution function (CDF)} is
\[\CDF{t}=\AtMost{t}.\]
``At most'' includes the threshold: use $\leq$, not $<$.
For threshold $\Cnt0$, include only count $\Cnt0$:
\[\CDF0=\Exact0=\Cum{\frac{81}{625}}=\Cum{0.1296}.\]}
\Show{3}{At threshold $\Cnt1$, include counts $\Cnt0$ and $\Cnt1$:
\[\CDF1=\Exact0+\Exact1
 =\Cum{\frac{81+216}{625}}=\Cum{0.4752}.\]}
''')
add('E2','Build the cumulative table one mass at a time','Which new mass enters at each integer?',r'''
Different exact counts cannot occur together, so we can add their probabilities.
\begin{center}\begin{tabular}{@{}clll@{}}\toprule
 \Cnt{Threshold}&Included counts&Accumulation&\Cum{CDF value}\\\midrule
 \Cnt0&\Cnt0&$\Prb{81}/625$&$\Cum{81/625}=\Cum{0.1296}$\\[8pt]
 \Cnt1&\Cnt{0,1}&$(\Prb{81}+\Prb{216})/625$&$\Cum{297/625}=\Cum{0.4752}$\\[8pt]
 \Cnt2&\Show{2}{\Cnt{0,1,2}}&\Show{2}{$\Cum{297/625}+\Prb{216/625}$}&\Show{2}{$\Cum{513/625}=\Cum{0.8208}$}\\[8pt]
 \Cnt3&\Show{3}{\Cnt{0,1,2,3}}&\Show{3}{$\Cum{513/625}+\Prb{96/625}$}&\Show{3}{$\Cum{609/625}=\Cum{0.9744}$}\\[8pt]
 \Cnt4&\Show{4}{\Cnt{0,1,2,3,4}}&\Show{4}{$\Cum{609/625}+\Prb{16/625}$}&\Show{4}{$\Cum{625/625}=\Cum{1.0000}$}\\\bottomrule
 \end{tabular}\end{center}
\Show{4}{The cumulative value never falls: each new mass is nonnegative.}
''')
add('E3','Between integers, the included counts do not change','Do thresholds 2 and 2.5 include different counts?',r'''
\Ask{Can a new count enter between $\Cnt2$ and $\Cnt{2.5}$?}
\Show{2}{Both thresholds include exactly $\Cnt{0,1,2}$:
\[
 \begin{aligned}\CDF2&=\AtMost2=\Cum{\frac{513}{625}}=\Cum{0.8208},\\[6pt]
 \CDF{2.5}&=\AtMost{2.5}=\Cum{\frac{513}{625}}=\Cum{0.8208}.
 \end{aligned}\]}
\Show{3}{No integer count lies between them. The CDF stays constant for
$\Cnt2\leq\Cnt t<\Cnt3$.
\par At $\Cnt2$, the mass for count $\Cnt2$ is already included.
At $\Cnt3$, the mass for count $\Cnt3$ enters.}
''')
add('E4','A complete CDF for every real threshold','State all intervals, including the tails.',r'''
\[\NumericalCDF\]
Below zero, no count is included. At or above four, every count is included.
The left endpoint belongs to each new height.
''')
add('E5','The CDF is a right-continuous step graph','How does each PMF mass become a jump?',r'''
\begin{columns}[T,onlytextwidth]
\begin{column}{.67\textwidth}\CDFGraph\end{column}
\begin{column}{.30\textwidth}\small
\textbf{Jump at count}\\[4pt]
$\Cnt0:\ \Prb{81/625}$\\[6pt]
$\Cnt1:\ \Prb{216/625}$\\[6pt]
$\Cnt2:\ \Prb{216/625}$\\[6pt]
$\Cnt3:\ \Prb{96/625}$\\[6pt]
$\Cnt4:\ \Prb{16/625}$
\end{column}\end{columns}
\small Filled dot: included endpoint. Open dot: excluded endpoint.
\par\normalsize The value at each integer is the height to its right:
the CDF is \textbf{right-continuous}. Each jump equals the PMF mass at that count.
''')
add('F1','Write the additions as a finite sum','What does the summation sign abbreviate?',r'''
For threshold $\Cnt{2.5}$, we added masses for counts $\Cnt{0,1,2}$:
\[\CDF{2.5}=\Mass0+\Mass1+\Mass2.\]
\Show{2}{A \textbf{summation sign} abbreviates that finite addition:
\[\CDF{2.5}=\sum_{\Cnt j=\Cnt0}^{\Cnt2}\Mass{j}.\]}
\Show{3}{$\Cnt j$ is the running count: use $\Cnt0$, then $\Cnt1$, then $\Cnt2$.
It is different from the threshold $\Cnt t=\Cnt{2.5}$.
\par $\Cnt{\lfloor t\rfloor}$ means the greatest integer at or below $\Cnt t$.
Thus $\Cnt{\lfloor2.5\rfloor}=\Cnt2$ and $\Cnt{\lfloor2\rfloor}=\Cnt2$.}
''')
add('F2','Generalize the CDF after doing the additions','Replace each accumulated mass by its three parts.',r'''
For $\Cnt0\leq\Cnt t<\Num n$, the included counts run from
$\Cnt0$ through $\Cnt{\lfloor t\rfloor}$.
\Show{2}{\[\GeneralCDF\]}
\Show{3}{Here $0<\Suc p<1$ and $\Num n$ is a positive integer.
\par For each $\Cnt j$, the summand is one exact-count mass.
The lower bound starts at zero orders; the upper bound includes every count
allowed by the threshold. Below zero include none; at $\Num n$ include all.}
''')
add('F3','If success is impossible or certain','What happens at p = 0 and p = 1?',r'''
Use the outcomes directly when a trial is deterministic.
\begin{columns}[T,onlytextwidth]
\begin{column}{.485\textwidth}
$\Suc p=\Suc0$: every result is \Evt F.
\par Only $\Cnt X=\Cnt0$ can occur.
\Show{2}{\[\Mass0=\Prb1,\quad\Mass x=\Prb0\ (\Cnt x\ne\Cnt0).\]
\[\CDF t=\begin{cases}\Cum0,&\Cnt t<\Cnt0,\\\Cum1,&\Cnt t\geq\Cnt0.\end{cases}\]}
\end{column}
\begin{column}{.485\textwidth}
$\Suc p=\Suc1$: every result is \Evt S.
\par Only $\Cnt X=\Num n$ can occur.
\Show{2}{\[\Mass n=\Prb1,\quad\Mass x=\Prb0\ (\Cnt x\ne\Num n).\]
\[\CDF t=\begin{cases}\Cum0,&\Cnt t<\Num n,\\\Cum1,&\Cnt t\geq\Num n.\end{cases}\]}
\end{column}\end{columns}
\Show{3}{For four customers, the certain counts are respectively $\Cnt0$ and $\Cnt4$.
These direct descriptions require no evaluation of $0^0$.}
''')
add('G1','Answer the weekend question','Translate at most two customers before calculating.',r'''
\textbf{What is the probability that at most two customers place paid sticker orders?}
\Show{2}{``At most two'' means $\Cnt X\leq\Cnt2$: include counts $\Cnt{0,1,2}$.
\[
 \begin{aligned}\AtMost2&=\Mass0+\Mass1+\Mass2\\[4pt]
 &=\Prb{\frac{81}{625}}+\Prb{\frac{216}{625}}+\Prb{\frac{216}{625}}
 =\Cum{\frac{513}{625}}=\Cum{0.8208}.\end{aligned}
\]
The matching CDF lookup is $\CDF2=\Cum{513/625}=\Cum{0.8208}$.}
\Show{3}{\par There is a probability of \Cum{0.8208} that at most two of the four
customers place paid sticker orders by weekend end.
\par $\Exact2=\Prb{0.3456}$ answers \textbf{exactly two}, excluding zero and one.}
''')

groups=[('A','Observe and model',5),('B','Sequences to one mass',4),('C','Count and generalize',5),('D','Complete the PMF',8),('E','Accumulate the PMF',5),('F','Generalize the CDF',3)]
byid={f['id']:f for f in frames}
parts=[preamble,palette,renderer,local,helpers]
parts.append(r'''
% SOURCE MAP (scope narrowed explicitly by the user).
% Practice: book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex
% Selected: General Worked Problems, prob:c4-inventory, lines 856--878;
% count-only Task 1 / sol:c4-inventory-model, lines 880--885, 904--949,
% numerical count PMF/CDF lines 976--1005 and event lines 1055--1060.
% Prerequisites: introductory binary result / four conditions, lines 185--207.
% Classroom: book/grade10/term_2/2-class_activities/G10_T2_L1_C4_classroom_activity.tex
% inspected for paired context only; its other worked problem is excluded by
% the explicit single-example selection. No money, expectation or plan analysis.
% Visual conventions: existing G10_T2_L1_C4_slides.tex, not a content source.
% New factorial/combinatorial derivation and enumeration are authorized in brief.
% Every instructional body is defined once below and reused natively in maps.
% A: trial/indicator/conditions/outcome space; B: product -> disjoint addition;
% C: position counting -> factorials -> combination -> PMF -> model name;
% D: five parallel mass cases -> table -> {normalization, graph};
% E: accumulation -> threshold intervals -> numerical CDF -> step graph;
% F: finite sum -> general CDF -> deterministic endpoints. G: contextual lookup.
% Each A--F group has an immediate overview/summary pair. The whole task has
% the same full topology at entry and in the combined closing map, including G1.
% Map frames never include themselves; synthesis is outside the task inventory.
''')
for f in frames:
    parts.append('\n\\expandafter\\newcommand\\csname Body'+f['id']+'\\endcsname{%\n'+f['body']+'}\n')

# Maps share the full instructional bodies (including actual tables and graphs).
# All opening node interiors are neutral prompts; no hidden numerical/formula
# answers are present in an opening miniature. Identical viewport and edges.
parts.append(r'''
\newcommand{\MapContent}[2]{\begingroup\GEInstructionfalse
 \ifGEMapComplete\csname Body#1\endcsname\else
 \textbf{#2}\par Work from customer outcomes.\par [Reasoning and result pending.]
 \fi\endgroup}
''')
for prefix,title,n in groups:
    # Individual maps: at most four columns, two rows; independent mass cases
    # are shown parallel with no spurious case-to-case edges.
    coords={}
    if prefix=='D':
        coords={1:(0,3.0),2:(2.65,3.0),3:(5.3,3.0),4:(7.95,3.0),5:(10.6,3.0),6:(5.3,.9),7:(2.65,-1.15),8:(7.95,-1.15)}
        edges=[(i,6) for i in range(1,6)]+[(6,7),(6,8)]
        vw,vh='20mm','8mm'
    else:
        cols=min(n,3)
        for i in range(1,n+1):
            row=(i-1)//cols; col=(i-1)%cols
            coords[i]=(col*4.1,(1-row)*2.8)
        edges=[(i,i+1) for i in range(1,n)]
        vw,vh='33mm','15mm'
    code='\n\\newcommand{\\Map'+prefix+'}{%\n\\begin{tikzpicture}[x=1cm,y=1cm]\n'
    for i,(x,y) in coords.items():
        fid=prefix+str(i)
        code+=f'\\GEProcessNode{{{fid}}}{{({x},{y})}}{{{fid}}}{{{vw}}}{{{vh}}}{{\\MapContent{{{fid}}}{{{byid[fid]["prompt"]}}}}}\n'
    for a,b in edges:
        if prefix=='D':
            # Route lower level joins using the free corridor under each node.
            code+=f'\\draw[ge process arrow] ({prefix}{a}.south) -- ++(0,-.35) -| ({prefix}{b}-heading.north);\n'
        elif coords[a][1]==coords[b][1]:
            code+=f'\\draw[ge process arrow] ({prefix}{a}.east)--({prefix}{b}.west);\n'
        else:
            code+=f'\\draw[ge process arrow] ({prefix}{a}.south)--++(0,-.45)-|({prefix}{b}-heading.north);\n'
    code+='\\end{tikzpicture}}\n'
    parts.append(code)

# Full task map: all 31 instructional frames, in contiguous groups, with IDs
# readable at \small. Miniature interiors alone use the scaling exception.
# Two rows for D; all groups get fill opacity .20 exactly via canonical style.
parts.append('\n\\newcommand{\\WholeTaskMap}{%\n\\begin{tikzpicture}[x=1cm,y=1cm]\n')
positions={}
row_y={'A':5.05,'B':4.05,'C':3.05,'D':2.05,'E':.05,'F':-.95,'G':-.95}
for prefix,title,n in groups+[('G','Answer the question',1)]:
    for i in range(1,n+1):
        # 8 D nodes fit a single row; 5 columns for other groups, plus G at end.
        x=(i-1)*1.48+.8
        if prefix=='G':x=10.8
        if prefix=='D':x=(i-1)*1.48+.8
        y=row_y[prefix]
        fid=prefix+str(i);positions[fid]=(x,y)
        parts.append(f'\\GEProcessNode{{{fid}}}{{({x},{y})}}{{{fid}}}{{10mm}}{{2.8mm}}{{\\MapContent{{{fid}}}{{{byid[fid]["prompt"]}}}}}\n')
    # All backgrounds include headings. Headings on left in reserved corridor.
    fit=''.join(f'({prefix}{i})({prefix}{i}-heading)' for i in range(1,n+1))
    parts.append(f'\\begin{{scope}}[on background layer]\\node[ge process group,inner sep=1.2mm,fit={fit}] (group{prefix}) {{}};\\end{{scope}}\n')
# Only true dependency edges, not every consecutive teaching frame. Distinct
# little group rows remain visible; inter-group transitions use free right edge.
for prefix,title,n in groups:
    if prefix=='D':
        # D1--D5 independent cases all feed D6. Corridor below group D is reserved.
        for a in range(1,6):
            parts.append(f'\\draw[ge process arrow] (D{a}.south)--++(0,-.33)-|(D6.south);\n')
        for b in (7,8):
            parts.append(f'\\draw[ge process arrow] (D6.east)--++(.12,0)|-(D{b}.south);\n')
    else:
        for i in range(1,n):parts.append(f'\\draw[ge process arrow] ({prefix}{i}.east)--({prefix}{i+1}.west);\n')
for a,b in [('A5','B1'),('B4','C1'),('C5','D1'),('D6','E1'),('E5','F1'),('F2','G1')]:
    # Outer right corridor, then enter next group's heading from above.
    if b=='G1':parts.append(f'\\draw[ge process arrow] ({a}.east)--({b}.west);\n')
    else:parts.append(f'\\draw[ge process arrow] ({a}.south)--++(0,-.26)-|({b}-heading.north);\n')
parts.append('\\end{tikzpicture}}\n')

document=r'''
\begin{document}
\section{The weekend problem}
% USER OVERRIDE: actual problem is logical frame 1; no title-only frame.
\begin{frame}[t,label=problem]{Four sticker customers, one weekend}
\textcolor{GETeal}{\textbf{Grade 10 · Term 2 · Lesson 1 · C4}}
\medskip
A student has four potential sticker customers for one weekend. Each customer
independently places a paid order by weekend end with probability $2/5$;
otherwise, that customer places no order.
\par Let $X$ count paid orders.
\medskip
\begin{enumerate}
\item Find the probability of each possible number of paid orders.
\item Construct the cumulative distribution.
\item Find the probability of at most two paid orders.
\end{enumerate}
\end{frame}
\section{Notation reference}
\begin{frame}[t,label=legend-one]{Source highlight legend · 1 of 3}
\TeachingLegend{\LegendOneRows}
\medskip
These are reference names. We will explain each needed idea in the example.
\end{frame}
\begin{frame}[t,label=legend-two]{Source highlight legend · 2 of 3}
\TeachingLegend{\LegendTwoRows}
\end{frame}
\begin{frame}[t,label=legend-three]{Source highlight legend · 3 of 3}
\TeachingLegend{\LegendThreeRows}
\medskip
Money, rules, expectation and break-even probability remain source reference
entries; our example develops the count distribution.
\end{frame}
% FINAL ASSEMBLY: three logical teaching-legend frames -> exactly one recap.
\begin{frame}[t,label=ge-opening-legend-recap]{Complete source legend · quick reference}
\small
\begin{columns}[T,onlytextwidth]
\begin{column}{.485\textwidth}\RecapBlock{\LegendOneRows}\medskip\RecapBlock{\LegendTwoRows}\end{column}
\begin{column}{.485\textwidth}\RecapBlock{\LegendThreeRows}\end{column}
\end{columns}
\end{frame}
\begin{frame}[t,label=local-supplement]{Document-local supplement · counting arrangements}
\small
\begin{tabularx}{\linewidth}{@{}p{.28\linewidth}p{.28\linewidth}X@{}}\toprule
Symbol or notation&Concept&Brief meaning\\\midrule
$\Arr{\binom nk}$; $\Arr6$&\Arr{Admissible sequences};\newline\Arr{combination coefficient}&Number of success-position selections for an exact count.\\\bottomrule
\end{tabularx}
\normalsize\medskip
The brown treatment is a local addition. Its notation will be developed
from actual customer outcomes before it is used in an equation.
\par Related probability shades distinguish success, failure, exact mass and
cumulative probability. A function and its parentheses use the function role;
its argument keeps the role of a count, money value or success probability.
\par Labels and notation keep their meaning in grayscale and with highlights off.
\end{frame}
\begin{frame}[t,label=criterion]{Criterion C4 · lesson focus}
\textbf{C4.} Applies the binomial distribution to fixed-trial financial situations
by verifying its conditions and calculating probabilities using the binomial
probability formula.
\medskip
We will build the equation by reasoning about the four customers, then use
the resulting masses to construct cumulative probabilities.
\end{frame}
\section{Route through the example}
\begin{frame}[t,label=task-overview]{Route through the example · results pending}
\centering\GEMapCompletefalse\WholeTaskMap
\end{frame}
'''
parts.append(document)
frame_map=[]
logical=8
for prefix,title,n in groups:
    logical+=1
    parts.append(f'\\section{{{title}}}\n\\begin{{frame}}[t,label=overview-{prefix}]{{{title} · route}}\n\\centering\\GEMapCompletefalse\\Map{prefix}\n\\end{{frame}}\n')
    for i in range(1,n+1):
        f=byid[prefix+str(i)];logical+=1
        frame_map.append((logical,f['id'],f['title']))
        parts.append(f'% Logical frame {logical}; source process {f["id"]}.\n\\begin{{frame}}[t,label={f["id"]}]{{{f["title"]}}}\n\\csname Body{f["id"]}\\endcsname\n\\end{{frame}}\n')
    logical+=1
    parts.append(f'\\begin{{frame}}[t,label=summary-{prefix}]{{{title} · in review}}\n\\centering\\GEMapCompletetrue\\Map{prefix}\n\\end{{frame}}\n')
f=byid['G1'];logical+=1;frame_map.append((logical,'G1',f['title']))
parts.append(f'\\section{{Answer the question}}\n\\begin{{frame}}[t,label=G1]{{{f["title"]}}}\n\\csname BodyG1\\endcsname\n\\end{{frame}}\n')
logical+=1
parts.append(r'''
\begin{frame}[t,label=task-summary]{Complete route · from outcomes to the answer}
\centering\GEMapCompletetrue\WholeTaskMap
\end{frame}
\section{Synthesis}
\begin{frame}[t,label=synthesis]{Reconstruct the reasoning}
\textbf{One sequence} $\longrightarrow$ \textbf{all sequences with one count}
$\longrightarrow$ \Prb{PMF} $\longrightarrow$ \textbf{accumulated PMF}
$\longrightarrow$ \Cum{CDF}.
\medskip
\[\GeneralMass\]
\Arr{How many sequences} $\times$ \Suc{success factors} $\times$ \Fail{failure factors}.
\medskip
\[\CDF t=\sum_{\Cnt j=\Cnt0}^{\Cnt{\lfloor t\rfloor}}\Mass j
\qquad(\Cnt0\leq\Cnt t<\Num n).\]
Add exact-count chances through the threshold. Below zero the CDF is zero;
at or above $\Num n$ it is one.
\par For the four customers, ``at most two'' includes $\Cnt{0,1,2}$:
$\CDF2=\Cum{513/625}=\Cum{0.8208}$.
\end{frame}
\end{document}
''')
logical+=1
parts.insert(0,'% Standalone lesson. All styles, semantic roles, maps and drawings inline.\n')
parts.append('\n% LOGICAL INSTRUCTIONAL FRAME MAP (maps/legend excluded here):\n')
parts.extend(f'% {num}: {id} -- {title}\n' for num,id,title in frame_map)
parts.append(f'% Expected settled logical frame total: {logical}.\n')
tex=''.join(parts)
def repair(old,new):
 global tex
 assert old in tex, old[:100]
 tex=tex.replace(old,new)
repair(r'\begin{minipage}{11cm}',r'\begin{minipage}{14.2cm}')
repair(r'\Cum{Cumulative probability}',r'\Cum{Cumulative} \Cum{probability}')
repair(r'\Suc{Break-even probability}',r'\Suc{Break-even} \Suc{probability}')
repair(r'''\begin{columns}[T,onlytextwidth]
\begin{column}{.485\textwidth}\RecapBlock{\LegendOneRows}\medskip\RecapBlock{\LegendTwoRows}\end{column}
\begin{column}{.485\textwidth}\RecapBlock{\LegendThreeRows}\end{column}
\end{columns}''',r'\RecapBlock{\AllLegendRows}')
repair(r'\newcommand{\TeachRow}',r'\newcommand{\AllLegendRows}[1]{\LegendOneRows{#1}\LegendTwoRows{#1}\LegendThreeRows{#1}}'+'\n'+r'\newcommand{\TeachRow}')
repair(r'\textbf{Grade 10 · Term 2 · Lesson 1 · C4}}',r'\textbf{Grade 10 · Term 2 · Lesson 1 · C4}}\par')
repair(r'\begin{tikzpicture}[x=1.45cm,y=3.6cm]',r'\begin{tikzpicture}[x=1.3cm,y=3cm]')
repair(r'(-1,-.30) rectangle (5.8,1.34)',r'(-1,-.25) rectangle (5.8,1.23)')
# Small endpoint dots keep the distinct heights .9744 and 1 visibly separate.
repair(r'\fill[CDFInk] (\x,\y) circle(2pt)',r'\fill[CDFInk] (\x,\y) circle(.85pt)')
repair(r'\draw[CDFInk,fill=white,thick] (\x,\y) circle(2pt)',r'\draw[CDFInk,fill=white,line width=.35pt] (\x,\y) circle(.85pt)')
repair('Independence is an assumption in the problem. It allows us to','Independence is assumed. It allows us to')
repair('\\medskip\n\\Show{2}{Independence','\\Show{2}{Independence')
repair(r'''\Show{2}{\[\Exact{2}=\Arr{\binom42}
 \left(\Suc{\frac25}\right)^{\Cnt2}
 \left(\Fail{\frac35}\right)^{\Num4-\Cnt2}=\Prb{\frac{216}{625}}.\]}''',r'\Show{2}{Here $\Cnt X\sim\operatorname{Bin}(\Num4,\Suc{2/5})$ describes the four customers.}')
repair(r'''\par Compare: \Seq{FFFF} has probability $\Prb{81/625}$, so these sequences are not equally likely.''','')
repair('Assemble the complete probability mass function','The complete numerical PMF')
repair(r'''The \Prb{probability mass function (PMF)} gives the chance of each exact count:
$\Mass{k}=\Exact{k}$.''',r'The \Prb{PMF} assigns one mass per count: $\Mass{k}=\Exact{k}$.')
# PMF entries have already been developed individually. Compact collection table.
start=tex.index('\\expandafter\\newcommand\\csname BodyD6')
end=tex.index('\\expandafter\\newcommand\\csname BodyD7')
tex=tex[:start]+tex[start:end].replace('\\\\[5pt]','\\\\[2pt]')+tex[end:]
repair(r'''\Exact0+\Exact1+\Exact2+\Exact3+\Exact4
 &=\frac''',r'''\text{Total probability}
 &=\frac''')
repair(r'''Each filled dot shows the chance of \textbf{exactly} that number of paid orders.
The stems are guides; possible counts are the five integers only.''',r'''Each dot gives an exact-count chance; stems guide the eye.
\par The five integer counts are possible; all other masses are zero.''')
start=tex.index('\\expandafter\\newcommand\\csname BodyE2')
end=tex.index('\\expandafter\\newcommand\\csname BodyE3')
tex=tex[:start]+tex[start:end].replace('\\\\[8pt]','\\\\[5pt]')+tex[end:]
repair(r'\Mass0=\Prb1,\quad\Mass x=\Prb0\ (\Cnt x\ne\Cnt0).',r'\Mass0=\Prb1.')
repair(r'\Mass n=\Prb1,\quad\Mass x=\Prb0\ (\Cnt x\ne\Num n).',r'\Prb{m_X(}\Num n\Prb{)}=\Prb1.')
repair(r'''For four customers, the certain counts are respectively $\Cnt0$ and $\Cnt4$.
These direct descriptions require no evaluation of $0^0$.''',r'''All other masses are zero. For four customers, the certain counts are $\Cnt0$
and $\Cnt4$, respectively. No evaluation of $0^0$ is needed.''')
repair(r'''\par For the four customers, ``at most two'' includes $\Cnt{0,1,2}$:
$\CDF2=\Cum{513/625}=\Cum{0.8208}$.''','')
# Shared task-map y coordinates, same in both states, leave footer clear.
for old,new in [(5.05,4.3),(4.05,3.4),(3.05,2.5),(2.05,1.6),(.05,.2),(-.95,-.7)]:
 tex=tex.replace(','+str(old)+')',','+str(new)+')')
# Final fit refinements keep text at the established normal/small sizes.
repair(r'\newcommand{\RecapRow}[3]{#1&#2\\[4pt]}',r'\newcommand{\RecapRow}[3]{#1&#2\\[1pt]}')
repair(r'\newcommand{\RecapBlock}[1]{\begin{tabularx}',r'\newcommand{\RecapBlock}[1]{\renewcommand{\arraystretch}{1.05}\begin{tabularx}')
start=tex.index('\\expandafter\\newcommand\\csname BodyD6')
end=tex.index('\\expandafter\\newcommand\\csname BodyD7')
tex=tex[:start]+tex[start:end].replace('\\\\[2pt]','\\\\[0pt]')+tex[end:]
repair(r'(-.8,-.17) rectangle (5,.55)',r'(-.8,-.14) rectangle (5,.51)')
repair(r'''\foreach \y in {.1,.2,.3,.4}{\draw (-.43,\y)--(-.4,\y) node[left] {\small\Prb{\y}};}''',r'''\foreach \y/\lab in {.1/0.1000,.2/0.2000,.3/0.3000,.4/0.4000}{\draw (-.43,\y)--(-.4,\y) node[left] {\small\Prb{\lab}};}''')
repair(r'\node[above] at (\x,\y) {\small\Prb{\y}};',r'\node[above] at (\x,\y) {\small\Prb{0\y}};')
repair(r'\foreach \y in {0,.5,1}',r'\foreach \y in {0,1}')
repair(r'\node at (2.1,-.23)',r'\node at (2.1,-.32)')
repair(r'\begin{tikzpicture}[x=1.3cm,y=3cm]',r'\begin{tikzpicture}[x=1.3cm,y=2.7cm]')
repair(r'\node at (2.1,-.32) {\Cnt{Threshold in paid orders}};','')
repair(r'\small Filled dot: included endpoint. Open dot: excluded endpoint.',r'\small Horizontal axis: \Cnt{threshold in paid orders}.\par Filled dot: included endpoint. Open dot: excluded endpoint.')
repair(r'For $\Num{n}$ independent trials with the same chance $\Suc{p}$:',r'For $\Num{n}$ independent trials with common chance $\Suc{p}$, $0<\Suc p<1$:')
repair(r'\setbeamertemplate{footline}',r'\newcommand{\GECurrentStep}{}'+'\n'+r'\setbeamertemplate{footline}')
repair(r'\insertsectionhead\hfill',r'\insertsectionhead\hspace{.6em}\GECurrentStep\hfill')
repair(r'\AtBeginEnvironment{frame}{\raggedright}',r'\AtBeginEnvironment{frame}{\raggedright\gdef\GECurrentStep{}}')
for f in frames:
 repair('\\csname Body'+f['id']+'\\endcsname\n\\end{frame}', '\\gdef\\GECurrentStep{'+f['id']+'}\\csname Body'+f['id']+'\\endcsname\n\\end{frame}')
start=tex.index('\\newcommand{\\WholeTaskMap}')
end=tex.index('\\begin{document}',start)
task=tex[start:end]
task=task.replace('\\begin{tikzpicture}[x=1cm,y=1cm]',r'''\begin{tikzpicture}[x=1cm,y=1cm,
 ge process box/.append style={inner sep=.45mm},
 ge process heading/.append style={yshift=.35mm}]''')
task=task.replace('inner sep=1.2mm','inner sep=.6mm')
task=task.replace('{2.8mm}','{2.6mm}')
task=task.replace(',4.3)',',4.5)').replace(',3.4)',',3.55)').replace(',2.5)',',2.6)').replace(',1.6)',',1.65)')
titles=r'''
\node[anchor=west,font=\small,text=GEInk] at (7.7,4.5) {A · Observe and model};
\node[anchor=west,font=\small,text=GEInk] at (7.7,3.55) {B · One sequence to one mass};
\node[anchor=west,font=\small,text=GEInk] at (7.7,2.6) {C · Explain the coefficient};
\node[anchor=west,font=\small,text=GEInk] at (7.7,.75) {D · Complete the PMF};
\node[anchor=west,font=\small,text=GEInk] at (7.7,.2) {E · Accumulate masses};
\node[anchor=west,font=\small,text=GEInk] at (4.8,-.7) {F · General CDF};
'''
task=task.replace('\\end{tikzpicture}}',titles+'\\end{tikzpicture}}')
task=task.replace('--++(0,-.26)-|','--++(0,-.10)-|')
task=task.replace(r'\draw[ge process arrow] (F2.east)--(G1.west);',r'\draw[ge process arrow] (F2.south)--(2.28,-1.07)--(10.8,-1.07)--(G1.south);')
task=task.replace(r'\draw[ge process arrow] (D6.south)--++(0,-.10)-|(E1-heading.north);',r'\draw[ge process arrow] (D6.east)--(8.85,1.65)--(8.85,1.03)--(-.2,1.03)--(-.2,.85)--(.8,.85)--(E1-heading.north);')
tex=tex[:start]+task+tex[end:]
OUT.write_text(tex,encoding='utf-8')
(Path(__file__).parent/'instruction_map.json').write_text(json.dumps(frame_map,indent=2))
print(f'Wrote {OUT}; {logical} logical frames; {len(frames)} instructional bodies.')

