from pathlib import Path

root = Path(__file__).resolve().parents[2]
source_dir = root / 'book/grade10/term_2/4-learning_evidences'
baseline = Path(__file__).parent / 'baseline'

question = r'''% Keep the original content width: the pale frame extends into the column gap.
% Each call is indivisible and belongs to one response sheet only.
\NewDocumentCommand{\ResponseQuestion}{m +m}{%
 \par\noindent\makebox[\linewidth][c]{\tikz{%
 \node[fill=black!2,draw=black!10,line width=.3pt,rounded corners=2mm,
 inner xsep=3pt,inner ysep=2pt,outer sep=0pt] {%
 \begin{minipage}{\linewidth}
 \textbf{Q#1}\par\nobreak
 #2
 \end{minipage}};}}\par}
'''

cone = r'''\newcommand{\COne}[3]{%
 \ResponseQuestion{#1}{%
 \ResponseTask{(a) Variable, units and support}\ResponseBox{8mm}
 \ResponseTask{(b) Outcomes, probabilities and values}
 \par\nointerlineskip\noindent\begin{minipage}[t]{.64\linewidth}\vspace{0pt}
 \ResponseSub{Mapping table}\COneMappingTable{#2}
 \end{minipage}\hfill
 \begin{minipage}[t]{.34\linewidth}\vspace{0pt}
 \ResponseSub{Grouped PMF}\PMFTable{#3}
 \end{minipage}\par
 \ResponseTask{(c) Calculation and meaning}\ResponseBox{12mm}}}
\newcommand{\SimpleMapping}[1]{%
 \ResponseQuestion{#1}{%
 \ResponseTask{(a) Variable, units and support}\ResponseBox{8mm}
 \MappingTable{8}}}
'''

distribution = r'''\newcommand{\DistributionBlock}[5]{%
 \ResponseQuestion{#1}{%
 \ResponsePair{%
  \ResponseTask[Table]{(a) Grouped PMF}
  \PMFTable{#2}
  \vspace{5mm}% The CDF has one additional, unchanged writing row.
  \ResponseGraph{#1}{a}{#4}
 }{%
  \ResponseTask[Table]{(b) Complete CDF}
  \CDFTable{#3}
  \ResponseGraph{#1}{b}{#4}
 }
 \ResponseTask{(c) Calculation and meaning}
 \ResponsePair{\ResponseSub{(i)}\ResponseBox{#5}}
 {\ResponseSub{(ii)}\ResponseBox{#5}}}}
'''

for original in sorted(baseline.glob('*.tex')):
    text = original.read_text(encoding='utf-8')
    text = text.replace(r'rounded corners=2mm,inner sep=3pt,outer sep=0pt] (title)',
                        r'rounded corners=2mm,inner xsep=3pt,inner ysep=1pt,outer sep=0pt] (title)')
    text = text.replace(r'\newcommand{\ResponseTask}[1]', r'\NewDocumentCommand{\ResponseTask}{O{} m}')
    text = text.replace(r'{\strut\textbf{#1}};}\par\nopagebreak}',
                        r'{\vphantom{(a) Ag}\textbf{#2}};}\ifstrempty{#1}{}{\hfill\textbf{\underline{#1}}}\par\nopagebreak}')
    text = text.replace(r'\newcommand{\ResponseSub}', question + r'\newcommand{\ResponseSub}', 1)
    text = text.replace(r'\par\noindent\begin{minipage}[t]{.49\linewidth}',
                        r'\par\nointerlineskip\noindent\begin{minipage}[t]{.49\linewidth}')
    start = text.index(r'\newcommand{\COne}[3]')
    end = text.index('% Equal monetary', start)
    text = text[:start] + cone + text[end:]
    text = text.replace(r'\textbf{Q#1 (#2): \ifstrequal{#2}{a}{PMF}{CDF}}\par',
                        r'\ResponseSub{\ifstrequal{#2}{a}{PMF graph}{CDF graph}}')
    start = text.index(r'\newcommand{\DistributionBlock}')
    end = text.index(r'\ResponseStage{Response sheet 1', start)
    text = text[:start] + distribution + '\n' + text[end:]
    text = text.replace(r'\ResponsePair{' + '\n' + r' \ResponseTask{Q5 (a): Variable and normalization}',
                        r'\ResponsePair{\ResponseQuestion{5}{' + '\n' + r' \ResponseTask{(a) Variable and normalization}')
    text = text.replace(r' \MappingTable{7}' + '\n}{' + '\n' + r' \ResponseTask{Q6 (a): Variable, counts and payout}',
                        r' \MappingTable{7}' + '\n}}{\\ResponseQuestion{6}{\n' + r' \ResponseTask{(a) Variable, counts and payout}')
    text = text.replace(r' \end{tabularx}\endgroup\par' + '\n}\n\\clearpage',
                        r' \end{tabularx}\endgroup\par' + '\n}}\n\\clearpage')
    text = text.replace(r'\vspace{2mm}', r'\vspace{1mm}')
    text = text.replace(r'\ResponseStage{Response sheet 1 of 2 --- Derivations}',
                        r'\ResponseStage{Response sheet 1 of 2 --- Derivations}\vspace{1mm}')
    text = text.replace(r'Thresholds are on the question pages.\par',
                        r'Thresholds are on the question pages.\par\vspace{1mm}')
    with (source_dir / original.name).open('w', encoding='utf-8', newline='\r\n') as output:
        output.write(text)
    print(original.name)
