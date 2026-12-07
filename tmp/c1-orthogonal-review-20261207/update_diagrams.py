from pathlib import Path
import re, shutil

root = Path(__file__).resolve().parents[2]
folder = root / 'book/grade10/term_2/1-practice_activities'
source = folder / 'G10_T2_L1_C1_practice_activity.tex'
support = folder / 'c1_support'
support.mkdir(exist_ok=True)
shutil.copyfile(root / '.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex', support / 'practice_procedure_diagrams.tex')

def roles(s):
    for short, full in [('V','Value'),('S','Second'),('T','Third'),('O','Outcome'),('P','Probability'),('K','Parameter')]:
        s = s.replace('\\'+short+'{', '\\GTenHL'+full+'{')
    return s

helper = r'''% C1-only procedure maps. Current neutral library is isolated in c1_support.
\input{c1_support/practice_procedure_diagrams.tex}
% Stage identities describe mathematics, never coordinates or example values.
\PPDeclareFamily{c1-given}{
  \PPStage{outcomes}{Identify outcomes and probabilities}
  \PPStage{mapping}{Define, map and list support}
  \PPStage{mass}{Group probabilities and check the PMF}
  \PPStage{event}{Select values, add masses and interpret}}
\PPDeclareFamily{c1-independent}{
  \PPStage{outcomes}{Multiply within each independent outcome}
  \PPStage{mapping}{Define, map and list support}
  \PPStage{mass}{Group probabilities and check the PMF}
  \PPStage{event}{Select values, add masses and interpret}}
\PPDeclareFamily{c1-normalization}{
  \PPStage{outcomes}{Identify exhaustive categories}
  \PPExtension{normalize}{Normalize the probabilities}{Solve the missing mass or common scale}
  \PPStage{mapping}{Define, map and list support}
  \PPStage{mass}{Group probabilities and check the PMF}
  \PPStage{event}{Select values, add masses and interpret}}
\PPDeclareFamily{c1-waiting}{
  \PPStage{outcomes}{Identify complete stopping sequences}
  \PPStage{mapping}{Count attempts through the first success}
  \PPStage{mass}{Check the infinite PMF by partial sums}
  \PPStage{event}{Select counts, add masses and interpret}}

% Every map is an indivisible normal-size unit including its title and link.
\newenvironment{COneMapBlock}[2]{%
  \par\medskip\noindent\begin{minipage}{\linewidth}
  \phantomsection\label{map:c1-#1}\textbf{#2}\par\smallskip
}{\end{minipage}\par\medskip}
% A marked shared trunk is a genuine information fork. All child north ports
% share a row; the channel is midway between that row and the parent south.
\newcommand{\COneFork}[4]{%
  \PPConnect{#1}{#2}{}\PPConnect{#1}{#3}{}\PPConnect{#1}{#4}{}
  \coordinate (c1fork) at ($(\PPNode{#1}.south)!.5!(\PPNode{#2}.north)$);
  \fill[gray!75] (\PPNode{#1}.south |- c1fork) circle[radius=.7pt];}

\newcommand{\COneIntroGiven}{%
\begin{COneMapBlock}{intro-given}{Example 1 summary: from payment outcomes to PMFs}
The arrows supply the same outcome probabilities to three separate groupings.
Each column retains its own variable, units and event; a dot marks the shared fork.
The detailed steps below are reused in the \hyperref[map:c1-symbolic-given]{symbolic procedure}.
\begin{PracticeMap}[mode=detailed]{c1-given}
\PPRow{\PPStageCard{outcomes}{given}{In order: \O{cash}, \O{debit}, \O{credit}, \O{wallet}.\\
Their probabilities are \P{0.1,0.2,0.3,0.4}; their sum is \P{1}.}}
\PPRow{\PPStageCard{mapping}{mapping}{Read the same four rows in the example table.\\
Fee $\V{F}$ (\V{USD}): $\V{0,1,1,2}$; electronic $\S{E}$: $\S{0,1,1,1}$; card $\T{C}$: $\T{0,1,1,0}$.\\
For each variable separately, retain distinct values and group outcomes giving that value.}}
\PPRow{
\PPCard{fee}{\textbf{Fee $\V{F}$ (\V{USD})}\\$\V{S_F}=\V{\{0,1,2\}}$\\
$\P{p_F(0)}=\P{0.1}$\\$\P{p_F(1)}=\P{0.2}+\P{0.3}$\\$=\P{0.5}$\\$\P{p_F(2)}=\P{0.4}$}
\PPCard{electronic}{\textbf{Electronic $\S{E}$}\\Unitless; $\S{S_E}=\S{\{0,1\}}$\\
$\P{p_E(0)}=\P{0.1}$\\$\P{p_E(1)}=\P{0.2}+\P{0.3}$\\$+\P{0.4}=\P{0.9}$}
\PPCard{card}{\textbf{Card $\T{C}$}\\Unitless; $\T{S_C}=\T{\{0,1\}}$\\
$\P{p_C(0)}=\P{0.1}+\P{0.4}$\\$=\P{0.5}$\\$\P{p_C(1)}=\P{0.2}+\P{0.3}$\\$=\P{0.5}$}}
\PPNote{check}{\textbf{Check each column:} all masses are non-negative and total \P{1}.\\
A \V{1 USD} fee has probability \P{0.5}; electronic payment has probability \P{0.9}; card payment has probability \P{0.5}. These are different events.}
\PPConnect{given}{mapping}{}\COneFork{mapping}{fee}{electronic}{card}
\end{PracticeMap}
\end{COneMapBlock}}

\newcommand{\COneIntroIndependent}{%
\begin{COneMapBlock}{intro-independent}{Example 2 summary: products within outcomes, sums across outcomes}
An outcome retains visitor order. Its probability is a product because the decisions
are independent; alternative complete outcomes are mutually exclusive, so their
probabilities are added when they give one value. The arrows pass these inputs
to the separate PMFs, as in the \hyperref[map:c1-symbolic-independent]{symbolic procedure}.
\begin{PracticeMap}[mode=detailed]{c1-independent}
\PPRow{\PPStageCard{outcomes}{given}{Three visitors: \O{B} with \P{0.4}, \O{N} with \P{0.6}.\\
$\P{P(\mathrm{BNN})}=\P{0.4}\times\P{0.6}\times\P{0.6}=\P{0.144}$.\\
Probabilities by buyer count: \P{0.216}; three times \P{0.144}; three times \P{0.096}; \P{0.064}.}}
\PPRow{\PPStageCard{mapping}{mapping}{$\V{X}$ counts \V{buyers}; $\S{Y}=\S{5}\V{X}$ in \S{USD}; $\T{Z}$ indicates the first visitor buys (unitless).\\
For \O{BNN}: $\V{X}=\V{1}$, $\S{Y}=\S{5}$, $\T{Z}=\T{1}$. For \O{NBN}: $\V{X}=\V{1}$, $\S{Y}=\S{5}$, $\T{Z}=\T{0}$.}}
\PPRow{
\PPCard{count}{\textbf{Count $\V{X}$ (\V{buyers})}\\$\V{S_X}=\V{\{0,1,2,3\}}$\\
$\P{p_X(0)}=\P{0.216}$\\$\P{p_X(1)}=3(\P{0.144})$\\$=\P{0.432}$\\$\P{p_X(2)}=3(\P{0.096})$\\$=\P{0.288}$\\$\P{p_X(3)}=\P{0.064}$}
\PPCard{revenue}{\textbf{Revenue $\S{Y}$ (\S{USD})}\\$\S{S_Y}=\S{\{0,5,10,15\}}$\\
At these values, in order:\\$\P{0.216,0.432},$\\$\P{0.288,0.064}$.\\
$\P{p_Y(5)}=\P{p_X(1)}$;\\scale values, retain masses.}
\PPCard{indicator}{\textbf{Indicator $\T{Z}$}\\Unitless; $\T{S_Z}=\T{\{0,1\}}$\\
$\P{p_Z(1)}=\P{0.144}$\\$+\P{0.096}+\P{0.096}$\\$+\P{0.064}=\P{0.4}$\\
$\P{p_Z(0)}=\P{0.6}$.\\Group by first position.}}
\PPNote{check}{\textbf{Check:} each PMF has non-negative masses totaling \P{1}.\\
Exactly \S{5 USD} means \V{one buyer}, with probability \P{0.432}; the first-visitor event instead has probability \P{0.4}. The graphs in the worked model visualize these same mappings and masses.}
\PPConnect{given}{mapping}{}\COneFork{mapping}{count}{revenue}{indicator}
\end{PracticeMap}
\end{COneMapBlock}}

\newcommand{\COneSymbolicMaps}{%
\begin{COneMapBlock}{symbolic-given}{Symbolic map: given outcomes and grouping}
Follow the named steps in the written procedure above; the arrows mean information
needed for the next calculation. \hyperref[map:c1-intro-given]{Return to the detailed payment example.}
\begin{PracticeMap}[mode=symbolic]{c1-given}
\PPRow{\PPStageCard{outcomes}{given}{Complete outcomes $\O{\omega}\in\O{\Omega}$ with known $\P{P(\omega)}$.\\
Probabilities are non-negative and $\sum_{\O{\omega}\in\O{\Omega}}\P{P(\omega)}=1$.}}
\PPRow{\PPStageCard{mapping}{mapping}{Define $\V{X}(\O{\omega})$ and its units.\\
$\V{S_X}=\{\V{X}(\O{\omega}):\P{P(\omega)}>0\}$ lists distinct positive-mass values.}}
\PPRow{\PPStageCard{mass}{mass}{$\P{p_X(x)}=\sum_{\O{\omega}:\V{X}(\O{\omega})=\V{x}}\P{P(\omega)}$.\\
Check $\P{p_X(x)}\geq0$ and $\sum_{\V{x}\in\V{S_X}}\P{p_X(x)}=1$.}}
\PPRow{\PPStageCard{event}{event}{Select the values in the requested event $A$; retain its endpoints.\\
$\P{P(}\V{X}\in A\P{)}=\sum_{\V{x}\in\V{S_X}\cap A}\P{p_X(x)}$; interpret in context.}}
\PPConnect{given}{mapping}{}\PPConnect{mapping}{mass}{}\PPConnect{mass}{event}{}
\end{PracticeMap}\end{COneMapBlock}

\begin{COneMapBlock}{symbolic-independent}{Symbolic extension: independent decisions}
\hyperref[map:c1-intro-independent]{Return to the detailed three-visitor example.}
Here $n$ is a fixed number of independent decisions, each \O{B} with probability
$\P{p}$ and \O{N} with probability $1-\P{p}$; $b$ is the number of purchases in one ordered sequence.
\begin{PracticeMap}[mode=symbolic]{c1-independent}
\PPRow{\PPStageCard{outcomes}{given}{List all complete ordered sequences of length $n$.\\
One sequence with $b$ purchases has probability $\P{p}^{b}(1-\P{p})^{n-b}$.}}
\PPRow{\PPStageCard{mapping}{mapping}{Define count $\V{X}$, revenue $\S{Y}$ and any indicator separately, with units.\\
Then use the \hyperref[map:c1-symbolic-given]{grouping, PMF checks and event steps} for each variable.\\
Equal variable values combine masses; equal masses alone do not combine outcomes.}}
\PPConnect{given}{mapping}{}
\end{PracticeMap}\end{COneMapBlock}

\begin{COneMapBlock}{symbolic-normalization}{Symbolic extension: missing mass or common scale}
Exhaustive mutually exclusive categories must total 1. An unknown parameter is
solved first, then substituted as a known probability.
\hyperref[map:c1-claims-1]{Detailed missing-mass example};
\hyperref[map:c1-finite-1]{common-scale example}.
\begin{PracticeMap}[mode=symbolic]{c1-normalization}
\PPRow{\PPStageCard{outcomes}{given}{Identify every category and its supplied probability or weight.}}
\PPRow{\PPStageCard{normalize}{normalize}{One missing mass: $\K{q}=1-\sum\text{known masses}$.\\
Common scale: $\K{c}\sum_i w_i=1$, so $\K{c}=1/\sum_i w_i$ for positive total weight.\\
Check every resulting probability lies in $[0,1]$; substitute and check the total.}}
\PPRow{\PPStageCard{mapping}{mapping}{With the completed probabilities, continue through the\\
\hyperref[map:c1-symbolic-given]{mapping, support, PMF and event steps}.}}
\PPConnect{given}{normalize}{}\PPConnect{normalize}{mapping}{}
\end{PracticeMap}\end{COneMapBlock}

\begin{COneMapBlock}{symbolic-waiting}{Symbolic extension: waiting for the first success}
For the activity's independent half-success trials, let $\V{T}$ count attempts
including the first success; $\V{t}$ is a possible count and $m$ a positive cutoff.
\hyperref[map:c1-infinite-1]{Return to the detailed stopping-sequence example} and
\hyperref[map:c1-infinite-2]{its infinite-PMF check}.
\begin{PracticeMap}[mode=symbolic]{c1-waiting}
\PPRow{\PPStageCard{outcomes}{given}{$\O{\mathrm{S}},\O{\mathrm{FS}},\O{\mathrm{FFS}},\ldots$:
the length-$\V{t}$ sequence has $\V{t}-1$ failures and one success.}}
\PPRow{\PPStageCard{mapping}{mapping}{That sequence maps to $\V{T}=\V{t}$ attempts; $\V{S_T}=\V{\{1,2,\ldots\}}$.\\
$\P{p_T(t)}=(\P{1/2})^{\V{t}-1}(\P{1/2})=\P{2^{-t}}$.}}
\PPRow{\PPStageCard{mass}{mass}{All masses are positive. $\sum_{\V{t}=1}^{m}\P{2^{-t}}=1-\P{2^{-m}}\longrightarrow1$.\\
For events, add the selected masses or use the complementary tail $\P{P(}\V{T}>m\P{)}=\P{2^{-m}}$.}}
\PPConnect{given}{mapping}{}\PPConnect{mapping}{mass}{}
\end{PracticeMap}\end{COneMapBlock}}

% Two or three naturally sized wide cards summarize each already worked stage.
\NewDocumentCommand{\COneStageMap}{O{compact} m m m m +m m +m}{%
\begin{COneMapBlock}{#3}{#4}
\begin{PracticeMap}[mode=#1]{#2}
\PPRow{\PPStageCard{#5}{given}{#6}}
\PPRow{\PPStageCard{#7}{result}{#8}}
\PPConnect{given}{result}{}
\end{PracticeMap}\end{COneMapBlock}}
'''

# These are summaries of existing worked reasoning only, never attempt prompts.
data = [
('grouping','c1-given',[
('outcomes',r'$\O{a,b,c,d}$ are mutually exclusive and exhaustive; masses $\P{0.1,0.2,0.3,0.4}$.', 'mapping',r'$\V{X}(\O{a,b,c,d})=\V{0,1,1,2}$; unitless score, or \V{USD} in Versions 1--3.\\Check: $\P{0.1}+\P{0.2}+\P{0.3}+\P{0.4}=\P{1}$.'),
('mapping',r'$\O{a}\mapsto\V{0}$, $\O{b,c}\mapsto\V{1}$, $\O{d}\mapsto\V{2}$; $\V{S_X}=\V{\{0,1,2\}}$ (score / \V{USD}).', 'mass',r'At $\V{0,1,2}$: $\P{0.1},\ \P{0.2}+\P{0.3}=\P{0.5},\ \P{0.4}$.\\All masses are non-negative; $\P{0.1}+\P{0.5}+\P{0.4}=\P{1}$; mass is zero outside the support.'),
('mapping',r'Select $\V{X}=\V{1}$: outcomes $\O{b}$ and $\O{c}$.','event',r'$\P{P(}\V{X}=\V{1}\P{)}=\P{p_X(1)}=\P{0.2}+\P{0.3}=\P{0.5000}$.\\A score of \V{1}, or a \V{1 USD} fee/payment, has probability \P{50\%}.')]),
('payment','c1-given',[
('outcomes',r'\O{Cash}, \O{debit}, \O{credit}: probabilities $\P{0.25,0.45,0.30}$.','mapping',r'Fee $\V{X}$ in \V{USD}: $\O{cash}\mapsto\V{0}$; $\O{debit,credit}\mapsto\V{1}$.\\Outcome check: $\P{0.25}+\P{0.45}+\P{0.30}=\P{1}$.'),
('mapping',r'Cash gives \V{0 USD}; either card gives \V{1 USD}; $\V{S_X}=\V{\{0,1\}}$ in \V{USD}.','mass',r'$\P{p_X(0)}=\P{0.25}$; $\P{p_X(1)}=\P{0.45}+\P{0.30}=\P{0.75}$.\\Both are non-negative; $\P{0.25}+\P{0.75}=\P{1}$. Three outcomes give two values.'),
('mapping',r'Positive fee: only $\V{X}=\V{1}$ \V{USD}; select both card outcomes.','event',r'$\P{P(}\V{X}>\V{0}\P{)}=\P{p_X(1)}=\P{0.45}+\P{0.30}=\P{0.7500}$.\\The shop pays a \V{1 USD} fee on \P{75\%} of payments.')]),
('claims','c1-normalization',[
('outcomes',r'\O{No claims}, \O{one claim}, \O{two claims} exhaust the outcomes for one day.\\Their probabilities are $\P{0.7},\K{q},\P{0.1}$.','normalize',r'$\P{0.7}+\K{q}+\P{0.1}=1$; $\K{q}=1-\P{0.7}-\P{0.1}=\K{0.2}$.\\Substitute: known masses $\P{0.7,0.2,0.1}$ are in $[0,1]$ and total \P{1}.\\The arrow passes the exhaustive categories to the normalization equation.'),
('mapping',r'$\O{No,one,two\ claims}\mapsto\V{0,1,2}$; $\V{X}$ counts \V{claims} in one day.\\$\V{S_X}=\V{\{0,1,2\}}$ \V{claims}; one outcome per value.','mass',r'$\P{p_X(0)}=\P{0.7}$; $\P{p_X(1)}=\P{0.2}$; $\P{p_X(2)}=\P{0.1}$.\\All are positive; $\P{0.7}+\P{0.2}+\P{0.1}=\P{1}$.'),
('mapping',r'At least one claim selects $\V{1}$ and $\V{2}$ \V{claims}.','event',r'$\P{P(}\V{X}\geq\V{1}\P{)}=\P{p_X(1)}+\P{p_X(2)}=\P{0.2}+\P{0.1}=\P{0.3000}$.\\The policy group has at least one claim on \P{30\%} of days.')]),
('investment','c1-normalization',[
('outcomes',r'\O{20 USD loss}, \O{break-even}, \O{30 USD gain}: $\P{0.2},\P{0.5},\K{q}$.\\Proposed $\K{q}=\K{0.4}$ gives $\P{0.2}+\P{0.5}+\K{0.4}=\P{1.1}\ne1$.','normalize',r'Correct $\K{q}=1-\P{0.2}-\P{0.5}=\K{0.3}$.\\Completed masses $\P{0.2,0.5,0.3}$ total \P{1}; gain $\V{G}$ maps to $\V{-20,0,30}$ \V{USD}.'),
('mapping',r'$\V{G}$ is one-month net gain in \V{USD}; loss is negative.\\The three categories map one-to-one to $\V{S_G}=\V{\{-20,0,30\}}$ \V{USD}.','mass',r'At $\V{-20,0,30}$ \V{USD}, the masses are $\P{0.2,0.5,0.3}$.\\They are non-negative and $\P{0.2}+\P{0.5}+\P{0.3}=\P{1}$.'),
('mapping',r'Non-negative gain includes break-even: select $\V{0}$ and $\V{30}$ \V{USD}.','event',r'$\P{P(}\V{G}\geq\V{0}\P{)}=\P{p_G(0)}+\P{p_G(30)}=\P{0.5}+\P{0.3}=\P{0.8000}$.\\The investment breaks even or gains money with probability \P{80\%}.')]),
('sale','c1-independent',[
('outcomes',r'Three independent decisions; \O{B}: \P{0.4}, \O{N}: \P{0.6}.\\$\P{P(\mathrm{BNN})}=\P{0.4}\times\P{0.6}\times\P{0.6}=\P{0.144}$.','mapping',r'By buyer count, the eight outcome masses are \P{0.216}; three \P{0.144}; three \P{0.096}; \P{0.064}.\\Total $\P{0.216}+3(\P{0.144})+3(\P{0.096})+\P{0.064}=\P{1}$.\\$\V{X}$: \V{buyers}; $\S{Y}=\S{5}\V{X}$: \S{USD}; $\T{Z}$: first-visitor indicator, unitless.'),
('mapping',r'$\V{S_X}=\V{\{0,1,2,3\}}$ \V{buyers}; $\S{S_Y}=\S{\{0,5,10,15\}}$ \S{USD}; $\T{S_Z}=\T{\{0,1\}}$.\\Group the same-value outcomes separately for each variable.','mass',r'Count masses: $\P{0.216},\ 3(\P{0.144})=\P{0.432},\ 3(\P{0.096})=\P{0.288},\ \P{0.064}$.\\Revenue has the same masses at $\S{0,5,10,15}$ \S{USD}.\\$\P{p_Z(1)}=\P{0.144}+\P{0.096}+\P{0.096}+\P{0.064}=\P{0.4}$; $\P{p_Z(0)}=\P{0.6}$.\\Every PMF is non-negative and totals \P{1}; count/revenue events differ from the indicator event.'),
('mapping',r'Exactly \S{5 USD}: $\S{Y}=\S{5}$, hence $\V{X}=\V{1}$; select \O{BNN, NBN, NNB}.','event',r'$\P{P(}\S{Y}=\S{5}\P{)}=\P{p_Y(5)}=3(\P{0.144})=\P{0.4320}$.\\The school earns exactly \S{5 USD} with probability \P{43.2\%}.')]),
('notebooks','c1-independent',[
('outcomes',r'Two independent visitors; \O{BB,BN,NB,NN}. Each outcome has probability $(\P{1/2})(\P{1/2})=\P{1/4}$.','mapping',r'In that order: $\V{X}=\V{2,1,1,0}$ \V{buyers}; $\S{Y}=\S{4}\V{X}=\S{8,4,4,0}$ \S{USD}.\\Outcome check: $4(\P{1/4})=\P{1}$.'),
('mapping',r'$\V{S_X}=\V{\{0,1,2\}}$ \V{buyers}; $\S{S_Y}=\S{\{0,4,8\}}$ \S{USD}.\\\O{BN} and \O{NB} give \V{one buyer} and \S{4 USD}.','mass',r'At the ordered values in either support: $\P{1/4},\ \P{1/4}+\P{1/4}=\P{1/2},\ \P{1/4}$.\\Both PMFs are non-negative and total $\P{1/4}+\P{1/2}+\P{1/4}=\P{1}$.'),
('mapping',r'Exactly \S{4 USD} means \V{one buyer}: outcomes \O{BN} or \O{NB}.','event',r'$\P{P(}\S{Y}=\S{4}\P{)}=\P{P(}\V{X}=\V{1}\P{)}=\P{1/4}+\P{1/4}=\P{0.5000}$.\\The chance of exactly \S{4 USD} revenue is \P{50\%}.')]),
('finite','c1-normalization',[
('outcomes',r'Exhaustive categories \O{zero}, \O{two}, \O{five} have masses $\K{c},\K{2c},\K{3c}$.','normalize',r'$\K{c}+\K{2c}+\K{3c}=\K{6c}=1$, so $\K{c}=\K{1/6}$.\\Substitute: $\P{1/6},\P{1/3},\P{1/2}$ are positive and sum to \P{1}.\\The same scale applies to refund, prize and maintenance-cost categories in Versions 1--3.'),
('mapping',r'The three categories map to $\V{0,2,5}$; $\V{S_X}=\V{\{0,2,5\}}$.\\Units: score in the abstract model; \V{USD} in Versions 1--3.','mass',r'$\P{p_X(0)}=\P{1/6}$; $\P{p_X(2)}=\P{1/3}$; $\P{p_X(5)}=\P{1/2}$.\\All are positive; $\P{1/6}+\P{1/3}+\P{1/2}=\P{1}$. No values between \V{2} and \V{5} are supported.'),
('mapping',r'At least \V{2}: select supported values \V{2} and \V{5} (score / \V{USD}).','event',r'$\P{P(}\V{X}\geq\V{2}\P{)}=\P{1/3}+\P{1/2}=\P{5/6}\approx\P{0.8333}$.\\A score, refund, payout or cost of at least \V{2} has probability about \P{83.33\%}.')]),
('infinite','c1-waiting',[
('outcomes',r'Independent attempts with success probability \P{1/2}; stop at the first success.\\Complete outcomes: $\O{\mathrm{S}},\O{\mathrm{FS}},\O{\mathrm{FFS}},\ldots$; length $\V{t}$ means $\V{t}-1$ failures then success.','mapping',r'Independence: $(\P{1/2})^{\V{t}-1}(\P{1/2})=\P{2^{-t}}$.\\First probabilities: $\P{1/2},\P{1/4},\P{1/8}$. The arrow maps each complete sequence to its count, including success.\\$\V{T}$ counts trials, or \V{calls}, \V{quotes}, \V{invoice draws} in Versions 1--3.'),
('mapping',r'$\O{\mathrm{S}},\O{\mathrm{FS}},\O{\mathrm{FFS}},\ldots\mapsto\V{1,2,3,\ldots}$ attempts.\\$\V{S_T}=\V{\{1,2,\ldots\}}$; one sequence per count, so $\P{p_T(t)}=\P{2^{-t}}$.','mass',r'Every mass is positive; $\sum_{\V{t}=1}^{m}\P{2^{-t}}=1-\P{2^{-m}}\longrightarrow1$.\\First eight masses total \P{255/256}; omitted tail \P{1/256}. Infinite support continues; no renormalization.'),
('mapping',r'More than \V{3} attempts excludes counts \V{1,2,3}.','event',r'$\P{P(}\V{T}>\V{3}\P{)}=1-(\P{1/2}+\P{1/4}+\P{1/8})=\P{1/8}=\P{0.1250}$.\\There is a \P{12.5\%} chance of more than three calls, quotes or invoice draws.')]),
('calls','c1-waiting',[
('outcomes',r'Complete call sequences: $\O{\mathrm{S}},\O{\mathrm{FS}},\O{\mathrm{FFS}},\ldots$; stop at the first sale.','mapping',r'Length $\V{t}$: $(\P{1/2})^{\V{t}-1}(\P{1/2})=\P{2^{-t}}$.\\First three probabilities: $\P{1/2},\P{1/4},\P{1/8}$; $\V{T}$ counts \V{calls} including the sale.'),
('mapping',r'The length-$\V{t}$ stopping sequence maps to $\V{T}=\V{t}$ \V{calls}.\\$\V{S_T}=\V{\{1,2,\ldots\}}$; $\P{p_T(t)}=\P{2^{-t}}$.','mass',r'Positive masses; partial sums $1-\P{2^{-m}}\longrightarrow1$.\\First eight total \P{255/256}; tail \P{1/256}. Exact duration $\S{D}$ in \S{minutes} is continuous; its distribution is not supplied.'),
('mapping',r'Within three calls includes the third: select $\V{1,2,3}$ \V{calls}.','event',r'$\P{P(}\V{T}\leq\V{3}\P{)}=\P{1/2}+\P{1/4}+\P{1/8}=\P{7/8}=\P{0.8750}$.\\The first sale occurs within three calls with probability \P{87.5\%}.')]),
('delivery','c1-given',[
('outcomes',r'\O{Early}, \O{on time}, \O{late}: mutually exclusive outcomes with $\P{0.2,0.5,0.3}$.','mapping',r'Bonus $\V{B}$: $\V{2,2,-3}$ \V{USD}; lateness indicator $\S{I}$: $\S{0,0,1}$ (unitless).\\Outcome check: $\P{0.2}+\P{0.5}+\P{0.3}=\P{1}$.'),
('mapping',r'$\V{S_B}=\V{\{-3,2\}}$ \V{USD}; $\S{S_I}=\S{\{0,1\}}$ (unitless).\\Early and on time give $\V{B}=\V{2}$ and $\S{I}=\S{0}$; late gives $\V{B}=\V{-3}$ and $\S{I}=\S{1}$.','mass',r'$\P{p_B(2)}=\P{p_I(0)}=\P{0.2}+\P{0.5}=\P{0.7}$; $\P{p_B(-3)}=\P{p_I(1)}=\P{0.3}$.\\Each PMF is non-negative and $\P{0.7}+\P{0.3}=\P{1}$. Exact elapsed delivery time is continuous; no duration distribution is given.'),
('mapping',r'Negative bonus: only $\V{B}=\V{-3}$ \V{USD}, the \O{late} outcome; also $\S{I}=\S{1}$.','event',r'$\P{P(}\V{B}<\V{0}\P{)}=\P{p_B(-3)}=\P{0.3000}$.\\A delivery incurs a \V{3 USD} deduction with probability \P{30\%}.')])
]

for name, family, stages in data:
    for i, (s1, content1, s2, content2) in enumerate(stages,1):
        mode = '[detailed]' if (name,i) in [('claims',1),('infinite',1)] else ''
        title = f'Task {i} summary: ' + ['outcomes and probabilities','mapping, support and PMF','requested probability'][i-1]
        helper += f'\n\\newcommand{{\\COne{name.title()}'+str(i)+'}{%\n'
        helper += '\\COneStageMap'+mode+f'{{{family}}}{{{name}-{i}}}{{{title}}}{{{s1}}}{{{content1}}}{{{s2}}}{{{content2}}}'+'}\n'

(folder/'G10_T2_L1_C1_procedure_diagrams.tex').write_text(roles(helper),encoding='utf-8')
text = source.read_text(encoding='utf-8')
assert 'COneIntroGiven' not in text, 'Do not duplicate maps on rerun'
text = text.replace('\\begin{document}', '\\input{G10_T2_L1_C1_procedure_diagrams.tex}\n\n\\begin{document}',1)
text = text.replace('\\secInicio[subsec:t2-c1-given-outcomes]', '\\COneIntroGiven\n\n\\secInicio[subsec:t2-c1-given-outcomes]',1)
text = text.replace('\\secInicio[subsec:t2-c1-independent-outcomes]', '\\COneIntroIndependent\n\n\\secInicio[subsec:t2-c1-independent-outcomes]',1)
text = text.replace('\\secInicio[subsec:t2-c1-practice-procedure]', '\\COneSymbolicMaps\n\n\\secInicio[subsec:t2-c1-practice-procedure]',1)
matches = list(re.finditer(r'\\solutiontask\{[^\n]+\}\{([123])\}',text))
assert len(matches)==30,len(matches)
for n, match in reversed(list(enumerate(matches))):
    end=text.index('\\secInicio',match.end())
    name=data[n//3][0]
    text=text[:end]+'\\COne'+name.title()+match.group(1)+'\n\n'+text[end:]
source.write_text(text,encoding='utf-8')
print('Added 2 detailed introductions, 4 symbolic maps, 30 worked-stage summaries.')
