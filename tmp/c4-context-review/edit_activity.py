from pathlib import Path
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8')
s=s.replace('% Exactly ONE worked example, ONE guided example, and FIVE independent exercises.', '% User-requested count: ONE worked example, ONE guided example, THREE independent problems (1--5 total).')
a=s.index('\\stageheading{General tasks}')
b=s.index('\\stageheading{Worked example}',a)
s=s[:a]+r'''\stageheading{General tasks}
\noindent\begin{minipage}[t]{.49\linewidth}\vspace{0pt}
\task{Task 1 --- Select the sample size.}{State the smallest offered sample size satisfying the full-width limit at both confidence levels.}
\task{Task 2 --- Select the qualifying report.}{State which report qualifies under the given sample-size and observed-mean thresholds.}
\end{minipage}\hfill
\begin{minipage}[t]{.49\linewidth}\vspace{0pt}
\task{Task 3 --- Select the priority group.}{State which group meets the priority rule: both the higher observed mean and the greater population SD. If neither does, state that neither group meets the rule.}
\end{minipage}\par

'''+s[b:]
a=s.index('A cooperative studies')
b=s.index('\\task{Task 1 --- Select the sample size.}{}',a)
s=s[:a]+r'''A cooperative studies mean reference-week earnings in thousand COP per courier. Independent random samples are large enough for the normal approximation. All reports below are independent and use the known-$\sigma$ normal procedure; no unknown is shared across tasks or reports.

\textbf{Task 1.} Select the smallest offered sample size satisfying a full-width limit of 30 thousand COP at both confidence levels. For this research-budget comparison, keep $\bar x=450$ and known $\sigma=60$ at both offered sizes $n=36,144$. Use $C=95\%$ and $\alpha=0.01$, with cutoffs 1.96 and 2.576.

\textbf{Task 2.} Identify the report qualifying for the earnings briefing: both $n\ge100$ couriers and $\bar x\ge465$ thousand COP. Report A gives $[444.32,475.68]$, $C=95\%$, $\sigma=80$, $z^*=1.96$. Report B gives $[459.696,480.304]$, $\alpha=0.01$, $\sigma=60$, $z^*=2.576$. Each report omits $\bar x$ and $n$.

\textbf{Task 3.} Identify the courier group with both the higher observed mean earnings and greater population SD, or state that neither qualifies. Report C gives $[460.13,479.87]$, $C=90\%$, $n=100$, $z^*=1.645$. Report D gives $[463.24,486.76]$, $\alpha=0.05$, $n=144$, $z^*=1.96$. Both population SDs were known from records but omitted from publication. All intervals and SDs are in thousand COP per courier.

\Needspace{14\baselineskip}
'''+s[b:]
a=s.index('\\task{Task 2 --- Select the qualifying report.}{}',s.index('\\stageheading{Worked example}'))
b=s.index('\\begingroup % Guided Example only.',a)
s=s[:a]+r'''\Needspace{19\baselineskip}
\task{Task 2 --- Select the qualifying report.}{}
Recover each midpoint and half-width, then use $n=(z^*\sigma/E)^2$. Means, margins and SDs are in thousand COP per courier.
\[
\begin{aligned}
\bar x_A&=\frac{444.32+475.68}{2}=460,
& E_A&=\frac{475.68-444.32}{2}=15.68,\\
n_A&=\left(\frac{1.96(80)}{15.68}\right)^2=100.
\end{aligned}
\]
\[
\begin{aligned}
\bar x_B&=\frac{459.696+480.304}{2}=470,
& E_B&=\frac{480.304-459.696}{2}=10.304,\\
n_B&=\left(\frac{2.576(60)}{10.304}\right)^2=225.
\end{aligned}
\]
Report A has $n_A=100\ge100$, but $\bar x_A=460<465$; it fails the mean threshold. Report B has $n_B=225\ge100$ and $\bar x_B=470\ge465$; it meets both thresholds.
\textbf{Answer:} Report B qualifies for the earnings briefing.

\Needspace{19\baselineskip}
\task{Task 3 --- Select the priority group.}{}
Recover each midpoint and half-width, then use $\sigma=E\sqrt n/z^*$. Means, margins and SDs are in thousand COP per courier.
\[
\begin{aligned}
\bar x_C&=\frac{460.13+479.87}{2}=470,
& E_C&=\frac{479.87-460.13}{2}=9.87,\\
\sigma_C&=\frac{9.87\sqrt{100}}{1.645}=60.
\end{aligned}
\]
\[
\begin{aligned}
\bar x_D&=\frac{463.24+486.76}{2}=475,
& E_D&=\frac{486.76-463.24}{2}=11.76,\\
\sigma_D&=\frac{11.76\sqrt{144}}{1.96}=72.
\end{aligned}
\]
Since $\bar x_D=475>470=\bar x_C$ and $\sigma_D=72>60=\sigma_C$, group D meets both parts of the priority rule.
\textbf{Answer:} Prioritize courier group D.

'''+s[b:]
a=s.index('\\begingroup % Guided Example only.')
b=s.index('\\stageheading{Independent Practice}',a)
s=s[:a]+r'''\begingroup % Guided Example only.
% Capture the full row width BEFORE entering either minipage.
\newlength{\guidedrowwidth}
\setlength{\guidedrowwidth}{\linewidth}
\newcommand{\guidedresponsebox}[1]{%
    \begin{tikzpicture}
        \node[fill=black!1,draw=black!25,line width=.3pt,
            rounded corners=2mm,inner sep=0pt,outer sep=0pt,
            minimum width=.55\guidedrowwidth,minimum height=#1] {};
    \end{tikzpicture}}
\newcommand{\guidedtaskrow}[2]{%
    \par\addvspace{6pt}\noindent
    \begin{minipage}[t]{.42\guidedrowwidth}\vspace{0pt}\raggedright
        #1
    \end{minipage}\hfill
    \begin{minipage}[t]{.55\guidedrowwidth}\vspace{0pt}
        \guidedresponsebox{#2}
    \end{minipage}\par}
\stageheading{Guided Example}
\problemtitle{2}{Quarterly warehouse handling charges}{Guided}
An importer studies population mean quarterly handling charges in USD per pallet. Assume independent random observations and a valid normal approximation. All reports are independent and use known population SDs; C and D omit those SDs from publication. All intervals and SDs are in USD per pallet.

\guidedtaskrow{%
\task{\textbf{Task 1.} Select the sample size.}{}
Select the smallest offered sample size satisfying a full-width limit of USD 7 per pallet at both confidence levels. Keep $\bar x=84$ and known $\sigma=18$ for $n=36,144$. Use $C=90\%$ and $\alpha=0.05$, with $z^*=1.645$ and 1.96.
}{49mm}

\guidedtaskrow{%
\task{\textbf{Task 2.} Select the qualifying report.}{}
Identify the report satisfying both $n\ge100$ and $\bar x\ge88$ USD per pallet for a supplier review.
Report A: $[80.08,87.92]$, $C=95\%$, $\sigma=20$, $z^*=1.96$.
Report B: $[84.848,95.152]$, $\alpha=0.01$, $\sigma=24$, $z^*=2.576$. Both omit $\bar x,n$.
}{57mm}

\guidedtaskrow{%
\task{\textbf{Task 3.} Select the priority group.}{}
Identify the group with both the higher observed mean charge and greater population SD, or state that neither qualifies.
Report C: $[82.065,91.935]$, $C=90\%$, $n=64$, $z^*=1.645$.
Report D: $[88.12,99.88]$, $\alpha=0.05$, $n=100$, $z^*=1.96$.
}{57mm}

\par\clearpage
\endgroup

'''+s[b:]
a=s.index('\\Needspace{18\\baselineskip}\n\\problemtitle{6}')
s=s[:a]+r'''\par\clearpage
\endgroup
\end{document}
'''
# Make retained independent descriptions explicitly task-specific; preserve their data tables.
for num,limit,unit,nmin,mean in [(3,'32','thousand COP per courier','100','490'),(4,'6','USD per pallet','64','70'),(5,'8','USD per shipment','144','155')]:
    start=s.index('\\problemtitle{'+str(num)+'}')
    end=s.index('\\ClassroomRuledTable',start)
    block=s[start:end]
    block=block.replace('For the budget comparison,',r'\textbf{Task 1.} Select the smallest offered sample size satisfying the full-width limit at both confidence levels. For the budget comparison,')
    old=f'Reports A and B each omit $\\bar x,n$; eligibility requires $n\\ge{nmin}$ and $\\bar x\\ge{mean}$ {unit}. Reports C and D each omit $\\bar x,\\sigma$; the priority rule requires both the higher observed mean and the greater population SD.'
    new=(f'\n\\textbf{{Task 2.}} Identify the report satisfying both $n\\ge{nmin}$ and $\\bar x\\ge{mean}$ {unit}. Reports A and B each omit $\\bar x,n$.\n\n'
         f'\\textbf{{Task 3.}} Identify the group with both the higher observed mean and greater population SD, or state that neither qualifies. Reports C and D each omit $\\bar x,\\sigma$.')
    assert old in block,num
    block=block.replace(old,new)
    s=s[:start]+block+s[end:]
p.write_text(s,encoding='utf-8')
