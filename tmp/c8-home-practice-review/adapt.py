from pathlib import Path

root = Path(__file__).resolve().parents[2]
target = root / 'book/grade11/term_2/1-practice_activities/G11_T2_L3_C8_practice.tex'
original = (Path(__file__).parent / 'original.tex').read_text(encoding='utf-8')
preamble, body = original.split('\\begin{document}', 1)
preamble = preamble.replace('\\input{graphs/highlights.tex}', '\\input{highlights/highlights.tex}')
preamble = preamble.replace('\\input{graphs/specific_highlights.tex}', '\\input{highlights/specific_highlights.tex}')
preamble += r'''
% Local v2 snapshot: the directory-wide v1 snapshot serves other activities.
\input{c8_support/practice_procedure_diagrams.tex}
\PPDeclareFamily{c8-mean-interval}{%
  \PPStage{conditions}{Population and conditions}%
  \PPStage{cutoff}{Select the reference cutoff}%
  \PPStage{se}{Estimate the standard error}%
  \PPStage{margin}{Calculate the margin}%
  \PPStage{limits}{Construct and interpret the limits}}
% Same family in detailed, symbolic and actual-value renderings.
% Arrows indicate which information each calculation uses.
\newcommand{\CEightSummary}[7]{%
  \begin{PracticeMap}[mode=compact]{c8-mean-interval}
    \PPRow{\PPStageCard{conditions}{data}{#1\\#2}}
    \PPRow{\PPStageCard{cutoff}{critical}{#3}%
           \PPStageCard{se}{error}{#4}}
    \PPRow{\PPStageCard{margin}{margin}{#5}}
    \PPRow{\PPStageCard{limits}{limits}{#6\\#7}}
    \PPConnect{data}{critical}{}\PPConnect{data}{error}{}
    \PPConnect{critical}{margin}{}\PPConnect{error}{margin}{}
    \PPConnect{margin}{limits}{}
  \end{PracticeMap}}
\newcommand{\CEightExample}[2]{\textbullet\ \hyperref[#1]{#2}: }
'''

front, worked = body.split('\\subsection*{Highlight legend}', 1)
front = front.replace('\\phantomsection\n\t\\label{toc}', '\\phantomsection\\label{toc}')
front = front.replace('\\begin{enumerate}[label=\\textbf{C\\arabic*},start=8]', '\\begin{description}')
front = front.replace('\\item Constructs', '\\item[\\textbf{C8}] Constructs')
front = front.replace('\\end{enumerate}', '\\end{description}')
front = front.replace('The arrows return', 'Use the notation reference to check symbols, show the conditions and units, and compare each changed case before checking the worked solution. The arrows return')
legend, worked = worked.split('\\section{Worked Solution Examples}', 1)
# Retain the authoritative registry entry, mapping and table anchor.
introduction = r'''
\clearpage
\section{Introduction}\label{sec:introduction}
\subsection*{Highlight legend}
''' + legend + r'''
\textbf{Scope.} Here Student's $t$ estimates a population \emph{mean} when the population standard deviation is unknown. The exact C8 wording above is retained; proportions require a different model. In composite formulas each quantity keeps its own role: the sample mean, cutoff, standard error, margin and endpoints remain distinct.

\clearpage
\subsection{Introductory example 1: invoice checking costs}
\label{ex:intro-one}
A finance team randomly selects \HLObservationCount{16} invoices from \HLObservationCount{500} invoices issued last quarter. The checking costs are roughly symmetric with no unusual values. The \HLSampleMean{sample mean} is $\HLSampleMean{\bar x}=\HLSampleMean{24.00}$ dollars per invoice and the \HLSampleSD{sample SD} is $\HLSampleSD{s}=\HLSampleSD{4.00}$ dollars. The \HLPopulationMean{population mean} $\HLPopulationMean{\mu}$ is the unknown average checking cost of all 500 invoices; the \HLPopulationSD{population SD} $\HLPopulationSD{\sigma}$ is also unknown.

Choose \HLConfidence{95\% confidence}, or $\HLConfidence{C}=\HLConfidence{0.95}$. The \HLObservationCount{sample size} $\HLObservationCount{n}=\HLObservationCount{16}$ gives \HLModelControl{degrees of freedom} $\HLModelControl{df}=\HLObservationCount{16}-1=\HLModelControl{15}$. A supplied Student's $t$ table gives the \HLCriticalValue{cutoff} $\HLCriticalValue{t^*}=\HLCriticalValue{2.131}$. The \HLStandardError{estimated standard error} is $\HLStandardError{\widehat{SE}}=\HLSampleSD{4}/\sqrt{\HLObservationCount{16}}=\HLStandardError{1.00}$ dollar; it estimates how much the sample mean varies across repeated samples. The \HLMarginOfError{margin} is $\HLMarginOfError{E}=\HLCriticalValue{2.131}\times\HLStandardError{1}=\HLMarginOfError{2.131}$ dollars. Thus $\HLSampleMean{24.00}\pm\HLMarginOfError{2.131}$ gives $[\HLIntervalBounds{21.87},\HLIntervalBounds{26.13}]$ dollars after rounding.

We are \HLConfidence{95\% confident} that the population's average checking cost lies between these limits. Over repeated random samples under the model, about \HLConfidence{95\%} of intervals made this way would cover the fixed $\HLPopulationMean{\mu}$. This does not say that 95\% of individual invoices cost between the limits.

\textbf{Example 1 procedure map.} Read downward; arrows carry inputs into calculations. The two middle cards use the same sample but describe different quantities. Costs, standard error, margin and limits are in dollars per invoice; confidence, cutoffs and degrees of freedom are unitless.
\begin{PracticeMap}[mode=detailed]{c8-mean-interval}
  \PPRow{\PPStageCard{conditions}{data}{Random sample: $\HLObservationCount{n}=\HLObservationCount{16}$, $\HLObservationCount{N}=\HLObservationCount{500}$; $16/500=3.2\%<10\%$.\\Roughly symmetric, no outliers; $\HLPopulationSD{\sigma}$ unknown.\\$\HLSampleMean{\bar x}=\HLSampleMean{24.00}$; $\HLSampleSD{s}=\HLSampleSD{4.00}$ dollars.}}
  \PPRow{\PPStageCard{cutoff}{critical}{$\HLModelControl{df}=\HLObservationCount{16}-1=\HLModelControl{15}$\\$\HLConfidence{C}=\HLConfidence{0.95}$; each tail $\HLTailArea{0.025}$\\Table: $\HLCriticalValue{t^*}=\HLCriticalValue{2.131}$}%
         \PPStageCard{se}{error}{Rule: $\HLStandardError{\widehat{SE}}=\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$\\Substitute: $\HLSampleSD{4.00}/\sqrt{\HLObservationCount{16}}$\\Result: $\HLStandardError{1.00}$ dollar}}
  \PPRow{\PPStageCard{margin}{margin}{Rule: $\HLMarginOfError{E}=\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$\\$\HLMarginOfError{E}=\HLCriticalValue{2.131}\times\HLStandardError{1.00}=\HLMarginOfError{2.131}$ dollars}}
  \PPRow{\PPStageCard{limits}{limits}{$\HLIntervalBounds{L}=\HLSampleMean{24.00}-\HLMarginOfError{2.131}$; $\HLIntervalBounds{U}=\HLSampleMean{24.00}+\HLMarginOfError{2.131}$\\$[\HLIntervalBounds{21.87},\HLIntervalBounds{26.13}]$ dollars estimates the average cost of all 500 invoices.}}
  \PPConnect{data}{critical}{}\PPConnect{data}{error}{}
  \PPConnect{critical}{margin}{}\PPConnect{error}{margin}{}\PPConnect{margin}{limits}{}
\end{PracticeMap}

\clearpage
\subsection{Introductory example 2: payment settlement delays}
\label{ex:intro-two}
A retailer randomly samples \HLObservationCount{9} payments from \HLObservationCount{300} payments processed last month. Settlement delays are roughly symmetric with no outliers. Here $\HLPopulationMean{\mu}$ is the mean delay of all 300 payments, $\HLSampleMean{\bar x}=\HLSampleMean{18.00}$ hours, and $\HLSampleSD{s}=\HLSampleSD{3.00}$ hours estimates the unknown $\HLPopulationSD{\sigma}$. At $\HLConfidence{C}=\HLConfidence{90\%}=\HLConfidence{0.90}$, $\HLModelControl{df}=\HLObservationCount{9}-1=\HLModelControl{8}$ and the supplied cutoff is $\HLCriticalValue{t^*}=\HLCriticalValue{1.860}$. Each excluded tail has area $\HLTailArea{(1-C)/2}=\HLTailArea{0.05}$, where the $C$ inside this tail-area expression denotes the separately highlighted confidence level.

The standard error is $\HLStandardError{1.00}$ hour, so the margin is $\HLMarginOfError{1.860}$ hours and the interval is $[\HLIntervalBounds{16.14},\HLIntervalBounds{19.86}]$ hours. We are \HLConfidence{90\% confident} that the population mean delay is within these limits. Since the upper limit is below the retailer's 20-hour benchmark, this interval supports a mean below 20 hours. It does not promise settlement within 20 hours for every payment.

\textbf{Example 2 procedure map.} Follow the same dependence arrows as in \hyperref[ex:intro-one]{Example 1}; the response units are now hours. The sampling fraction supports approximate independence when sampling without replacement.
\begin{PracticeMap}[mode=detailed]{c8-mean-interval}
  \PPRow{\PPStageCard{conditions}{data}{Random sample: $\HLObservationCount{n}=\HLObservationCount{9}$, $\HLObservationCount{N}=\HLObservationCount{300}$; $9/300=3\%<10\%$.\\Roughly symmetric, no outliers; $\HLPopulationSD{\sigma}$ unknown.\\$\HLSampleMean{\bar x}=\HLSampleMean{18.00}$ h; $\HLSampleSD{s}=\HLSampleSD{3.00}$ h.}}
  \PPRow{\PPStageCard{cutoff}{critical}{$\HLModelControl{df}=\HLObservationCount{9}-1=\HLModelControl{8}$\\$\HLConfidence{C}=\HLConfidence{0.90}$; each tail $\HLTailArea{0.05}$\\Table: $\HLCriticalValue{t^*}=\HLCriticalValue{1.860}$}%
         \PPStageCard{se}{error}{Rule: $\HLStandardError{\widehat{SE}}=\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$\\$\HLSampleSD{3.00}/\sqrt{\HLObservationCount{9}}=\HLStandardError{1.00}$ h\\Spread of sample means, estimated}}
  \PPRow{\PPStageCard{margin}{margin}{$\HLMarginOfError{E}=\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$\\$\HLMarginOfError{E}=\HLCriticalValue{1.860}\times\HLStandardError{1.00}=\HLMarginOfError{1.860}$ h}}
  \PPRow{\PPStageCard{limits}{limits}{$\HLIntervalBounds{L}=\HLSampleMean{18.00}-\HLMarginOfError{1.860}$; $\HLIntervalBounds{U}=\HLSampleMean{18.00}+\HLMarginOfError{1.860}$\\$[\HLIntervalBounds{16.14},\HLIntervalBounds{19.86}]$ h: mean delay; upper limit below 20 h.}}
  \PPConnect{data}{critical}{}\PPConnect{data}{error}{}
  \PPConnect{critical}{margin}{}\PPConnect{error}{margin}{}\PPConnect{margin}{limits}{}
\end{PracticeMap}

\textbf{Quick check.} Why is $s=3$ h larger than $\widehat{SE}=1$ h? The first describes individual delays; the second estimates the variability of an average of nine delays. Increasing confidence with the same data increases the cutoff and widens the interval.

\clearpage
\section{Notation Reference and Practice Procedure}
\label{sec:notation-and-procedure}
\subsection{Notation reference}\label{tab:notation-reference}
Use the \hyperref[tab:highlight-legend]{opening legend} for a quick role check. In the formulas below, each symbol keeps its own highlight; operators and relation signs connect the roles.
\begingroup
\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.15}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{.17\linewidth}>{\raggedright\arraybackslash}p{.19\linewidth}>{\raggedright\arraybackslash}p{.29\linewidth}>{\raggedright\arraybackslash}p{\dimexpr.35\linewidth-6\tabcolsep\relax}@{}}
\toprule\textbf{Symbol or notation} & \textbf{Concept} & \textbf{Definition} & \textbf{Meaning in the introductory examples}\\\midrule\endfirsthead
\toprule\textbf{Symbol or notation} & \textbf{Concept} & \textbf{Definition} & \textbf{Meaning in the introductory examples}\\\midrule\endhead
\midrule\multicolumn{4}{r}{Continued on the next page}\\\endfoot
\bottomrule\endlastfoot
$\HLPopulationMean{\mu}$ & \HLPopulationMean{Population mean} & Fixed average of the quantitative response over the defined population. & \CEightExample{ex:intro-one}{Example 1} Average invoice checking cost.\par\CEightExample{ex:intro-two}{Example 2} Average settlement delay.\\[4pt]
$\HLSampleMean{\bar x}$ & \HLSampleMean{Sample mean} & Average of the sampled observations; estimates $\HLPopulationMean{\mu}$ in the response units. & \CEightExample{ex:intro-one}{Example 1} $\HLSampleMean{24.00}$ dollars.\par\CEightExample{ex:intro-two}{Example 2} $\HLSampleMean{18.00}$ h.\\[4pt]
$\HLPopulationSD{\sigma}$ & \HLPopulationSD{Population SD} & Spread of individual population values, in the response units. & \CEightExample{ex:intro-one}{Example 1}\hyperref[ex:intro-two]{and Example 2}: unknown.\\[4pt]
$\HLSampleSD{s}$ & \HLSampleSD{Sample SD} & Sample spread of individual observations; estimates $\HLPopulationSD{\sigma}$, using divisor $n-1$ in its squared form. & \CEightExample{ex:intro-one}{Example 1} $\HLSampleSD{4.00}$ dollars.\par\CEightExample{ex:intro-two}{Example 2} $\HLSampleSD{3.00}$ h.\\[4pt]
$\HLObservationCount{n}$, $\HLObservationCount{N}$ & \HLObservationCount{Sample and population sizes} & Number sampled and total eligible number, respectively; positive integer counts. & \CEightExample{ex:intro-one}{Example 1} $\HLObservationCount{16}$ of $\HLObservationCount{500}$.\par\CEightExample{ex:intro-two}{Example 2} $\HLObservationCount{9}$ of $\HLObservationCount{300}$.\\[4pt]
\HLPopulationGroup{Population} & \HLPopulationGroup{Target group} & All units in the stated time, place and eligibility scope. & \CEightExample{ex:intro-one}{Example 1} Last quarter's invoices.\par\CEightExample{ex:intro-two}{Example 2} Last month's payments.\\[4pt]
$\HLObservationCount{n}/\HLObservationCount{N}$ & Sampling fraction & Share selected without replacement; at most 10\% supports approximate independence. & \CEightExample{ex:intro-one}{Example 1} $16/500=3.2\%$.\par\CEightExample{ex:intro-two}{Example 2} $9/300=3\%$.\\[4pt]
$\HLModelControl{df}=\HLObservationCount{n}-1$ & \HLModelControl{Degrees of freedom} & Index selecting the one-sample Student's $t$ reference distribution. & \CEightExample{ex:intro-one}{Example 1} $\HLModelControl{15}$.\par\CEightExample{ex:intro-two}{Example 2} $\HLModelControl{8}$.\\[4pt]
$\HLConfidence{C}$ & \HLConfidence{Confidence level} & Chosen long-run coverage of the interval procedure under its assumptions; unitless. & \CEightExample{ex:intro-one}{Example 1} $\HLConfidence{95\%}=\HLConfidence{0.95}$.\par\CEightExample{ex:intro-two}{Example 2} $\HLConfidence{90\%}=\HLConfidence{0.90}$.\\[4pt]
$\HLTailArea{\alpha}$, $\HLTailArea{\alpha/2}$ & \HLTailArea{Excluded tail areas} & $\HLTailArea{\alpha}=1-\HLConfidence{C}$; half lies in each tail of a two-sided reference distribution. & \CEightExample{ex:intro-one}{Example 1} $\HLTailArea{0.025}$ per tail.\par\CEightExample{ex:intro-two}{Example 2} $\HLTailArea{0.05}$ per tail.\\[4pt]
$\HLCriticalValue{t^*}$, $\HLCriticalValue{z^*}$ & \HLCriticalValue{Reference cutoff} & Positive unitless boundary enclosing central area $\HLConfidence{C}$; $t^*$ also depends on $df$. The normal cutoff $z^*$ assumes a different reference model. & \CEightExample{ex:intro-one}{Example 1} $\HLCriticalValue{t^*}=\HLCriticalValue{2.131}$.\par\CEightExample{ex:intro-two}{Example 2} $\HLCriticalValue{t^*}=\HLCriticalValue{1.860}$; use $t$ since $\sigma$ is unknown.\\[4pt]
$\HLStandardError{\widehat{SE}}$ & \HLStandardError{Estimated standard error} & $\HLStandardError{\widehat{SE}}=\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$ estimates the spread of sample means. It has the response units. & \CEightExample{ex:intro-one}{Example 1} $\HLStandardError{1.00}$ dollar.\par\CEightExample{ex:intro-two}{Example 2} $\HLStandardError{1.00}$ h.\\[4pt]
$\HLMarginOfError{E}$ & \HLMarginOfError{Margin of error} & Centre-to-limit distance: $\HLMarginOfError{E}=\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$. & \CEightExample{ex:intro-one}{Example 1} $\HLMarginOfError{2.131}$ dollars.\par\CEightExample{ex:intro-two}{Example 2} $\HLMarginOfError{1.860}$ h.\\[4pt]
$\HLIntervalBounds{L}$, $\HLIntervalBounds{U}$ & \HLIntervalBounds{Interval limits} & $\HLIntervalBounds{L}=\HLSampleMean{\bar x}-\HLMarginOfError{E}$; $\HLIntervalBounds{U}=\HLSampleMean{\bar x}+\HLMarginOfError{E}$. The interval estimates the population mean, in its units. & \CEightExample{ex:intro-one}{Example 1} $[\HLIntervalBounds{21.87},\HLIntervalBounds{26.13}]$ dollars.\par\CEightExample{ex:intro-two}{Example 2} $[\HLIntervalBounds{16.14},\HLIntervalBounds{19.86}]$ h.\\[4pt]
Randomness, shape, outliers & Conditions & Check sampling design and approximate independence; small samples need roughly normal population shape, supported by symmetry and no strong outliers. & \CEightExample{ex:intro-one}{Example 1}\hyperref[ex:intro-two]{and Example 2}: random samples; roughly symmetric observations, no outliers.\\[4pt]
Cost, budget, benchmark & Economic reference & A stated planning value against which the mean or interval is compared; retain its units. & \CEightExample{ex:intro-two}{Example 2} Compare the upper limit with 20 h.\\
\end{longtable}
\endgroup

\subsection{Reusable practice procedure}\label{subsec:c8-procedure}
\begin{enumerate}
\item \textbf{Define and check.} State the population, the quantitative response, its units and $\HLPopulationMean{\mu}$. Check random selection, independence (for sampling without replacement, $n/N\leq0.10$) and shape/outliers, especially for small samples. Confirm that $\HLPopulationSD{\sigma}$ is unknown and that $\HLSampleSD{s}$ is available. Strong skew or outliers can make a small-sample $t$ interval unreliable; more arithmetic does not repair an unsuitable model.
\item \textbf{Select $t^*$.} Compute $\HLModelControl{df}=\HLObservationCount{n}-1$. Use the supplied $t$ table at central confidence $\HLConfidence{C}$, leaving $\HLTailArea{\alpha}=1-\HLConfidence{C}$ outside and half in each tail. Do not use the row for $n$ or substitute a normal cutoff just because it is available.
\item \textbf{Estimate and construct.} Calculate $\HLStandardError{\widehat{SE}}=\HLSampleSD{s}/\sqrt{\HLObservationCount{n}}$, then $\HLMarginOfError{E}=\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$ and the limits $\HLSampleMean{\bar x}\pm\HLMarginOfError{E}$. Keep extra digits until the final limits; check that the interval is centred at $\HLSampleMean{\bar x}$ and has the response units.
\item \textbf{Interpret and compare.} Name the population mean and confidence level. Compare both limits with the relevant benchmark; inclusion of a value means the interval has not ruled it out. At fixed $n,s$, higher confidence widens the interval. At fixed confidence and $s$, larger $n$ decreases both the estimated standard error and the $t$ cutoff. New samples may also change $\bar x$ and $s$. An interval for a mean does not give limits for individual observations.
\end{enumerate}

\textbf{Symbolic procedure map.} This is the same family introduced in \hyperref[ex:intro-one]{Example 1} and \hyperref[ex:intro-two]{Example 2}. Follow the arrows from the checked data to the interval, then interpret its limits.
\begin{PracticeMap}[mode=symbolic]{c8-mean-interval}
\PPRow{\PPStageCard{conditions}{data}{Define $\HLPopulationMean{\mu}$ and response units; observe $\HLSampleMean{\bar x}$, $\HLSampleSD{s}$, $\HLObservationCount{n}$.\\Random, approximately independent; suitable shape, $\HLPopulationSD{\sigma}$ unknown.}}
\PPRow{\PPStageCard{cutoff}{critical}{$\HLModelControl{df}=\HLObservationCount{n}-1$; choose $\HLConfidence{C}$\\Each tail: $\HLTailArea{\alpha/2}=(1-\HLConfidence{C})/2$\\Read $\HLCriticalValue{t^*}$ from the $t$ table}%
       \PPStageCard{se}{error}{$\HLStandardError{\widehat{SE}}=\dfrac{\HLSampleSD{s}}{\sqrt{\HLObservationCount{n}}}$\\Response units; estimated spread of sample means}}
\PPRow{\PPStageCard{margin}{margin}{$\HLMarginOfError{E}=\HLCriticalValue{t^*}\times\HLStandardError{\widehat{SE}}$; response units}}
\PPRow{\PPStageCard{limits}{limits}{$[\HLIntervalBounds{L},\HLIntervalBounds{U}]=[\HLSampleMean{\bar x}-\HLMarginOfError{E},\HLSampleMean{\bar x}+\HLMarginOfError{E}]$\\Interpret confidence about $\HLPopulationMean{\mu}$; compare limits with the benchmark.}}
\PPConnect{data}{critical}{}\PPConnect{data}{error}{}
\PPConnect{critical}{margin}{}\PPConnect{error}{margin}{}\PPConnect{margin}{limits}{}
\end{PracticeMap}
\hyperref[tab:notation-reference]{Return to notation reference.}
\secInicio[][sec:notation-and-procedure]

\clearpage
\section{General Worked Problems}\label{sec:general-worked}
'''

worked = worked.replace('\\label{sec:worked-solution-examples}', '\\label{sec:worked-solution-examples}') # compatibility target on this section
worked = worked.replace('\\end{document}', '')
# Original correct scenarios, tasks, data and worked reasoning remain intact.
# Put solution labels AFTER their starred headings to target the visible heading.
import re
worked = re.sub(r'\\phantomsection\s*\\label\{(sol:[^}]+)\}\s*(\\subsubsection\*\{[^}]+\})', r'\2\n\t\\label{\1}', worked)
worked = worked.replace('\\Needspace{5\\baselineskip}', '\\Needspace{8\\baselineskip}')
# Add a genuinely changed-confidence task to the loading-time problem.
worked = worked.replace("{Compute the standard error, margin of error and endpoints. Explain the result for the centre's labour planning.}", "{Compute the standard error, margin of error and endpoints. Explain the result for the centre's labour planning.},\n\t\t{8}/{sol:c8-1-c}/{Using the same sample, construct a 90\\% interval with the supplied cutoff. Compare its margin and limits with the 95\\% interval, and explain the planning trade-off.}")

summaries = [
r'''\begin{PracticeMap}[mode=compact]{c8-mean-interval}
\PPRow{\PPStageCard{conditions}{data}{$\HLObservationCount{n}=\HLObservationCount{12}$ of $\HLObservationCount{400}$; $12/400=3\%$.\\Random, symmetric, no unusual values; $\HLPopulationSD{\sigma}$ unknown.}}
\PPRow{\PPStageCard{cutoff}{critical}{$\HLModelControl{df}=\HLObservationCount{12}-1=\HLModelControl{11}$; $\HLConfidence{C}=\HLConfidence{95\%}$.\\$\HLTailArea{\alpha/2}=\HLTailArea{0.025}$; table gives $\HLCriticalValue{t^*}=\HLCriticalValue{2.201}$.}}
\PPConnect{data}{critical}{}
\end{PracticeMap}
''',
r'''\CEightSummary
{$\HLObservationCount{n}=\HLObservationCount{12}$; $\HLSampleMean{\bar x}=\HLSampleMean{84.60}$ min; $\HLSampleSD{s}=\HLSampleSD{6.80}$ min}
{Random $12/400=3\%$; symmetric, no unusual values; $\sigma$ unknown.}
{$\HLModelControl{df}=\HLModelControl{11}$; $\HLConfidence{C}=\HLConfidence{95\%}$\\$\HLCriticalValue{t^*}=\HLCriticalValue{2.201}$}
{$\HLStandardError{\widehat{SE}}=\HLSampleSD{6.80}/\sqrt{\HLObservationCount{12}}$\\$\approx\HLStandardError{1.9630}$ min}
{$\HLMarginOfError{E}=\HLCriticalValue{2.201}(\HLSampleSD{6.80}/\sqrt{\HLObservationCount{12}})\approx\HLMarginOfError{4.3205}$ min}
{$\HLSampleMean{84.60}\pm\HLMarginOfError{4.3205}\longrightarrow[\HLIntervalBounds{80.28},\HLIntervalBounds{88.92}]$ min}
{\HLConfidence{95\% confidence} about the mean loading time; supports average labour budgeting.}
''',
r'''\CEightSummary
{$\HLObservationCount{n}=\HLObservationCount{18}$; $\HLSampleMean{\bar x}=\HLSampleMean{42.30}$ h; $\HLSampleSD{s}=\HLSampleSD{5.10}$ h}
{Random $18/600=3\%$; symmetric, no strong outliers; $\sigma$ unknown.}
{$\HLModelControl{df}=\HLModelControl{17}$; $\HLConfidence{C}=\HLConfidence{90\%}$\\$\HLCriticalValue{t^*}=\HLCriticalValue{1.740}$}
{$\HLStandardError{\widehat{SE}}=\HLSampleSD{5.10}/\sqrt{\HLObservationCount{18}}$\\$\approx\HLStandardError{1.2021}$ h}
{$\HLMarginOfError{E}=\HLCriticalValue{1.740}(\HLSampleSD{5.10}/\sqrt{\HLObservationCount{18}})\approx\HLMarginOfError{2.0916}$ h}
{$\HLSampleMean{42.30}\pm\HLMarginOfError{2.0916}\longrightarrow[\HLIntervalBounds{40.21},\HLIntervalBounds{44.39}]$ h}
{\HLConfidence{90\% confidence} about last season's mean customs time.}
''',
r'''\CEightSummary
{$\HLObservationCount{n}=\HLObservationCount{18}$; $\HLSampleMean{\bar x}=\HLSampleMean{42.30}$ h; $\HLSampleSD{s}=\HLSampleSD{5.10}$ h}
{Random $18/600=3\%$; symmetric, no strong outliers; $\sigma$ unknown.}
{$\HLModelControl{df}=\HLModelControl{17}$; $\HLConfidence{C}=\HLConfidence{90\%}$\\$\HLCriticalValue{t^*}=\HLCriticalValue{1.740}$}
{$\HLStandardError{\widehat{SE}}=\HLSampleSD{5.10}/\sqrt{\HLObservationCount{18}}$\\$\approx\HLStandardError{1.2021}$ h}
{$\HLMarginOfError{E}=\HLCriticalValue{1.740}(\HLSampleSD{5.10}/\sqrt{\HLObservationCount{18}})\approx\HLMarginOfError{2.0916}$ h}
{$[\HLIntervalBounds{40.21},\HLIntervalBounds{44.39}]$ h; both limits exceed 40 h}
{Evidence for a mean above 40 h; the claim of a mean below 40 h is not supported.}
'''
]
pattern = r'\\secInicio\[prob:c8-[12]\]\[sec:worked-solution-examples\]'
i = iter(summaries)
worked = re.sub(pattern, lambda m: next(i) + m.group(0), worked)
followup = r'''
\clearpage
\subsubsection*{C8 -- Follow-up: confidence versus precision}
\label{sol:c8-1-c}
Keep the same population, conditions and sample: $\HLObservationCount{n}=\HLObservationCount{12}$, $\HLSampleMean{\bar x}=\HLSampleMean{84.60}$ min and $\HLSampleSD{s}=\HLSampleSD{6.80}$ min. Therefore $\HLModelControl{df}=\HLModelControl{11}$ and $\HLStandardError{\widehat{SE}}\approx\HLStandardError{1.9630}$ min are unchanged. For \HLConfidence{90\% confidence}, use $\HLCriticalValue{t^*}=\HLCriticalValue{1.796}$:
\[
\HLMarginOfError{E}=\HLCriticalValue{1.796}\left(\frac{\HLSampleSD{6.80}}{\sqrt{\HLObservationCount{12}}}\right)\approx\HLMarginOfError{3.5255}\text{ min},\qquad
[\HLIntervalBounds{L},\HLIntervalBounds{U}]\approx[\HLIntervalBounds{81.07},\HLIntervalBounds{88.13}]\text{ min}.
\]
The margin decreases by about $4.3205-3.5255=0.7950$ min, or $18.4\%$ of the original margin. Both intervals have centre 84.60 min. The narrower 90\% interval offers a more precise estimate for average labour planning but a lower long-run coverage rate. The data have not changed: choosing lower confidence alone does not improve the loading process or guarantee any individual loading time.

\CEightSummary
{$\HLObservationCount{n}=\HLObservationCount{12}$; $\HLSampleMean{\bar x}=\HLSampleMean{84.60}$ min; $\HLSampleSD{s}=\HLSampleSD{6.80}$ min}
{Same random sample; $12/400=3\%$; symmetric, no unusual values.}
{$\HLModelControl{df}=\HLModelControl{11}$; $\HLConfidence{C}=\HLConfidence{90\%}$\\$\HLCriticalValue{t^*}=\HLCriticalValue{1.796}$}
{$\HLStandardError{\widehat{SE}}=\HLSampleSD{6.80}/\sqrt{\HLObservationCount{12}}$\\$\approx\HLStandardError{1.9630}$ min}
{$\HLMarginOfError{E}=\HLCriticalValue{1.796}(\HLSampleSD{6.80}/\sqrt{\HLObservationCount{12}})\approx\HLMarginOfError{3.5255}$ min}
{$\HLSampleMean{84.60}\pm\HLMarginOfError{3.5255}\longrightarrow[\HLIntervalBounds{81.07},\HLIntervalBounds{88.13}]$ min}
{Smaller margin than $\HLMarginOfError{4.3205}$ min at \HLConfidence{95\%}; lower coverage.}
\secInicio[prob:c8-1][sec:worked-solution-examples]
'''
worked = worked.replace('\n\t% ----------------------------------------------------------------\n\t\\subsection{Customs', followup + '\n\t% ----------------------------------------------------------------\n\t\\subsection{Customs')

advanced = r'''
\clearpage
\section{Advanced Problems}\label{sec:advanced}
\SectionProblemsTableOfContents{\SectionProblemLink{prob:c8-advanced}{Customs scheduling: confidence and sample size (C8)}}
\subsection{Customs scheduling: confidence and sample size (C8)}
\label{prob:c8-advanced}
The exporter in \hyperref[prob:c8-2]{the customs problem} wants \emph{95\% confidence} before planning around a 40-hour mean benchmark. Compare two cases. Case A reuses the original random sample: $n=18$, $\bar x=42.30$ h, $s=5.10$ h, with $t^*=2.110$ at $df=17$. Case B is a hypothetical new simple random sample of 36 of the same 600 shipments, also with $\bar x=42.30$ h and $s=5.10$ h, with $t^*=2.030$ at $df=35$. In both cases the observed times are roughly symmetric with no strong outliers and the population SD is unknown.
\QuestionsTasks[sec:advanced]{
{8}/{sol:c8-advanced}/{Construct both 95\% intervals. Compare their margins with each other and with the original 90\% interval. Assess whether each supports a mean above 40 hours. Explain why different confidence levels can give different benchmark conclusions, and justify why doubling the sample size does not halve the margin. State what the hypothetical comparison cannot guarantee about a real new sample.}
}

\subsubsection*{C8 -- Compare the evidence and justify the planning conclusion}
\label{sol:c8-advanced}
Both cases target the mean customs time for the same 600 shipments last season. The sampling fractions are $18/600=3\%$ and $36/600=6\%$, both below 10\%. Random sampling, the stated shape and lack of strong outliers support the model; the unknown $\sigma$ is estimated by $s$. Thus use $\bar x\pm t^*s/\sqrt n$ in both cases, with the correct degrees of freedom.

\textbf{Case A: increase confidence with the original data.}
\[
\HLStandardError{\widehat{SE}_A}=\frac{\HLSampleSD{5.10}}{\sqrt{\HLObservationCount{18}}}\approx\HLStandardError{1.2021}\text{ h},\qquad
\HLMarginOfError{E_A}=\HLCriticalValue{2.110}\left(\frac{\HLSampleSD{5.10}}{\sqrt{\HLObservationCount{18}}}\right)\approx\HLMarginOfError{2.5364}\text{ h}.
\]
The 95\% interval is approximately $[\HLIntervalBounds{39.76},\HLIntervalBounds{44.84}]$ h. It contains 40 h, so it does not rule out a population mean of 40 h. Compared with the original 90\% interval $[40.21,44.39]$ h, its higher coverage is obtained by a wider interval. The original interval's evidence above 40 h and this more cautious conclusion are compatible: they use different confidence requirements on the same data.

\textbf{Case B: larger sample at the same 95\% confidence.}
\[
\HLStandardError{\widehat{SE}_B}=\frac{\HLSampleSD{5.10}}{\sqrt{\HLObservationCount{36}}}=\HLStandardError{0.8500}\text{ h},\qquad
\HLMarginOfError{E_B}=\HLCriticalValue{2.030}\times\HLStandardError{0.8500}=\HLMarginOfError{1.7255}\text{ h}.
\]
Its interval is approximately $[\HLIntervalBounds{40.57},\HLIntervalBounds{44.03}]$ h. Both limits exceed 40 h, so at 95\% confidence this hypothetical sample supports a mean above 40 h. Its margin is smaller even than the original 90\% margin of 2.0916 h. With $s$ held fixed,
\[
\frac{\HLMarginOfError{E_B}}{\HLMarginOfError{E_A}}
=\frac{\HLCriticalValue{2.030}}{\HLCriticalValue{2.110}}\sqrt{\frac{\HLObservationCount{18}}{\HLObservationCount{36}}}
\approx0.6803.
\]
Doubling $n$ reduces the standard error by $1/\sqrt2$, while the cutoff also decreases slightly; the margin falls about 32.0\%, rather than 50\%. A real new sample need not have the same $\bar x$ or $s$, so it need not give these endpoints or the same benchmark conclusion. Neither case supplies a range for individual shipments, and neither supports a population mean below 40 h.

\textbf{Actual-value comparison map.} Shared scope and sample summaries enter two parallel cases; each arrow keeps its case until the final comparison.
\begin{PracticeMap}[mode=compact]{c8-mean-interval}
\PPRow{\PPStageCard{conditions}{data}{Same 600 shipments; $\HLSampleMean{\bar x}=\HLSampleMean{42.30}$ h, $\HLSampleSD{s}=\HLSampleSD{5.10}$ h; $\sigma$ unknown.\\Random samples; fractions 3\% and 6\%; symmetric, no strong outliers.}}
\PPRow{\PPStageCard{cutoff}{cutoffA}{Case A: $\HLObservationCount{n}=\HLObservationCount{18}$, $\HLModelControl{df}=\HLModelControl{17}$\\$\HLConfidence{C}=\HLConfidence{95\%}$; $\HLCriticalValue{t^*}=\HLCriticalValue{2.110}$}%
       \PPStageCard{cutoff}{cutoffB}{Case B: $\HLObservationCount{n}=\HLObservationCount{36}$, $\HLModelControl{df}=\HLModelControl{35}$\\$\HLConfidence{C}=\HLConfidence{95\%}$; $\HLCriticalValue{t^*}=\HLCriticalValue{2.030}$}}
\PPRow{\PPStageCard{se}{seA}{$\HLStandardError{\widehat{SE}_A}=\HLSampleSD{5.10}/\sqrt{\HLObservationCount{18}}$\\$\approx\HLStandardError{1.2021}$ h}%
       \PPStageCard{se}{seB}{$\HLStandardError{\widehat{SE}_B}=\HLSampleSD{5.10}/\sqrt{\HLObservationCount{36}}$\\$=\HLStandardError{0.8500}$ h}}
\PPRow{\PPStageCard{margin}{marginA}{$\HLMarginOfError{E_A}=\HLCriticalValue{2.110}(\HLSampleSD{5.10}/\sqrt{\HLObservationCount{18}})$\\$\approx\HLMarginOfError{2.5364}$ h}%
       \PPStageCard{margin}{marginB}{$\HLMarginOfError{E_B}=\HLCriticalValue{2.030}\times\HLStandardError{0.8500}$\\$=\HLMarginOfError{1.7255}$ h}}
\PPRow{\PPStageCard{limits}{limitsA}{$\HLSampleMean{42.30}\pm\HLMarginOfError{2.5364}$ h\\$[\HLIntervalBounds{39.76},\HLIntervalBounds{44.84}]$ h\\Includes 40 h}%
       \PPStageCard{limits}{limitsB}{$\HLSampleMean{42.30}\pm\HLMarginOfError{1.7255}$ h\\$[\HLIntervalBounds{40.57},\HLIntervalBounds{44.03}]$ h\\Entirely above 40 h}}
\PPWide{compare}{Margins: 2.5364 h (A), 1.7255 h (B), 2.0916 h (original 90\%).\\$E_B/E_A\approx0.6803$; more data improve precision at fixed $s,C$.\\The new sample is hypothetical; individual shipment times remain variable.}
\PPConnect{data}{cutoffA}{}\PPConnect{data}{cutoffB}{}
\PPConnect{cutoffA}{seA}{}\PPConnect{cutoffB}{seB}{}
\PPConnect{seA}{marginA}{}\PPConnect{seB}{marginB}{}
\PPConnect{marginA}{limitsA}{}\PPConnect{marginB}{limitsB}{}
\PPConnect{limitsA}{compare}{}\PPConnect{limitsB}{compare}{}
\end{PracticeMap}
\secInicio[prob:c8-advanced][sec:advanced]
\end{document}
'''
target.write_text(preamble + '\\begin{document}' + front + introduction + worked + advanced, encoding='utf-8')
