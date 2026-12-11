from pathlib import Path
root=Path('tmp/exam-solution-skill-20261211/staged/assets');root.mkdir(parents=True,exist_ok=True)
src=Path('book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex').read_text(encoding='utf-8')
# Extract inspected reusable implementations, then generalize their configuration.
local=src[src.index('% Match scored headings'):src.index('\\title{')]
local=local.replace('\\setlength{\\RequiredResultOuterWidth}{.70\\linewidth}',r'\setlength{\RequiredResultOuterWidth}{\ExamResultFraction\linewidth}')
local=local.replace('roundcorner=2mm,leftmargin=.23\\linewidth,rightmargin=.23\\linewidth,',r'roundcorner=2mm,align=center,leftmargin=0pt,rightmargin=0pt,'+'\n'+r'    userdefinedwidth=\ExamRubricFraction\linewidth,')
local=local.replace('\\NewDocumentEnvironment{ProposedPartialCredit}{+b}',r'\NewDocumentEnvironment{ProposedPartialCredit}{O{} +b}')
# Optional mdframed options after the base defaults; table body becomes second argument.
local=local.replace('skipabove=\\smallskipamount,skipbelow=\\smallskipamount]\n    \\centering',r'skipabove=\smallskipamount,skipbelow=\smallskipamount,#1]'+'\n'+r'    \centering')
local=local.replace('    #1\\par\n  \\end{mdframed}%\n}{}', '    #2\\par\n  \\end{mdframed}%\n}{}')
local=local.replace('skipabove=\\smallskipamount,skipbelow=\\smallskipamount,\n    userdefinedwidth=\\RequiredResultOuterWidth]',r'skipabove=\smallskipamount,skipbelow=\smallskipamount,'+'\n'+r'    userdefinedwidth=\RequiredResultOuterWidth,style=ExamRequiredResult]')
local=local.replace('skipabove=\\smallskipamount,skipbelow=\\smallskipamount,#1]',r'skipabove=\smallskipamount,skipbelow=\smallskipamount,style=ExamPartialCredit,#1]')
local=local.replace(r'Random variable & $\GTenHLValue{X}$: #1',r'\ExamVariableLabel & $\GTenHLValue{\ExamVariableSymbol}$: #1').replace(r'Units & \GTenHLValue{USD}',r'Units & \GTenHLValue{\ExamUnits}')
# Replace graph color initialization with callable refresh; setup never reapplies patches.
a=local.index('\\colorlet{keyMassColor}');b=local.index('\\linespread',a)
local=local[:a]+r'''\newcommand{\ExamRefreshGraphColors}{%
\colorlet{keyMassColor}{\ExamMassInk}%
\colorlet{keyCDFColor}{\ExamCDFInk}%
\colorlet{keyMassFill}{GTenHLProbability!32!white}%
\colorlet{keyGuideColor}{keyMassColor!35}%
\ifGTenHighlights\else
  \colorlet{keyMassColor}{black}%
  \colorlet{keyCDFColor}{black}%
  \colorlet{keyMassFill}{black!15}%
  \colorlet{keyGuideColor}{gray}%
\fi}
\ExamRefreshGraphColors
'''+local[b:]
local=local.replace(r'xlabel={$\GTenHLValue{x}$ (\GTenHLValue{USD})}',r'xlabel={$\GTenHLValue{\ExamArgumentSymbol}$ (\GTenHLValue{\ExamUnits})}')
local=local.replace(r'\def\keyCorrespondenceBow{3mm}%',r'% \keyCorrespondenceBow is a configurable physical length.')
local=local.replace(r'F_X(',r'\ExamCDFSymbol(').replace(r'p_X(',r'\ExamPMFSymbol(')
header=r'''% Authoritative solution-key presentation. Load AFTER preamble_exams.tex.
% Relative loading and complete public API: ../references/template_exam_solution.md
\ifdefined\ExamSolutionSupportLoaded\endinput\fi
\let\ExamSolutionSupportLoaded\relax
\ifdefined\sectionScored\else
  \errmessage{exam_solution_support requires preamble_exams.tex first}%
\fi
\input{highlights/highlights.tex}
\input{highlights/specific_highlights.tex}
\RequirePackage{varwidth}
\RequirePackage{needspace}
\tikzset{gten marker/.append style={inner xsep=.6mm,inner ysep=.3mm}}
\newcommand{\ExamResultFraction}{.70}
\newcommand{\ExamRubricFraction}{.54}
\newcommand{\ExamVariableSymbol}{X}
\newcommand{\ExamArgumentSymbol}{x}
\newcommand{\ExamUnits}{USD}
\newcommand{\ExamVariableLabel}{Random variable}
\newcommand{\ExamPMFSymbol}{p_X}
\newcommand{\ExamCDFSymbol}{F_X}
\newcommand{\ExamMassInk}{blue!75!black}
\newcommand{\ExamCDFInk}{cyan!65!blue!80!black}
\newcommand{\ExamBodyFont}{\small}
\newlength{\ExamPairGap}\setlength{\ExamPairGap}{12pt}
\newlength{\keyCorrespondenceBow}\setlength{\keyCorrespondenceBow}{3mm}
\pgfkeys{/exam solution/.is family,/exam solution,
  result fraction/.store in=\ExamResultFraction,
  rubric fraction/.store in=\ExamRubricFraction,
  variable/.store in=\ExamVariableSymbol,
  argument/.store in=\ExamArgumentSymbol,
  units/.store in=\ExamUnits,
  variable label/.store in=\ExamVariableLabel,
  pmf symbol/.store in=\ExamPMFSymbol,
  cdf symbol/.store in=\ExamCDFSymbol,
  mass ink/.store in=\ExamMassInk,
  cdf ink/.store in=\ExamCDFInk,
  body font/.store in=\ExamBodyFont,
  pair gap/.code=\setlength{\ExamPairGap}{#1},
  correspondence bow/.code=\setlength{\keyCorrespondenceBow}{#1}}
\newcommand{\ExamSolutionSetup}[1]{%
  \pgfkeys{/exam solution,#1}\ExamRefreshGraphColors}
% Empty extension styles: append mdframed options after the defaults.
\mdfdefinestyle{ExamRequiredResult}{}
\mdfdefinestyle{ExamPartialCredit}{}
'''
footer=r'''
% Compact title and subsection setup; installed once by the load guard.
\makeatletter
\renewcommand{\@maketitle}{\begin{center}{\Large\bfseries\@title\par}\end{center}}
\renewcommand\subsection{\@startsection{subsection}{2}{\z@}{-1.4ex plus -.3ex}{.7ex}{\normalfont\large\bfseries}}
\makeatother
\newcommand{\ExamSolutionBody}{\ExamBodyFont\setlength{\topsep}{3pt}}

% One atomic pair: ratio is a dimensionless left fraction of local linewidth.
% Each side pays half the gap; mdframed has already removed rules/padding.
\newlength{\ExamPairLeftWidth}
\newlength{\ExamPairRightWidth}
\NewDocumentCommand{\ExamResultPair}{O{.44} +m +m}{%
  \par\smallskip\begingroup
  \setlength{\ExamPairLeftWidth}{\dimexpr #1\linewidth-\ExamPairGap/2\relax}%
  \setlength{\ExamPairRightWidth}{\dimexpr\linewidth-\ExamPairLeftWidth-\ExamPairGap\relax}%
  \noindent\begin{minipage}[c]{\ExamPairLeftWidth}\centering #2\par\end{minipage}%
  \hspace{\ExamPairGap}%
  \begin{minipage}[c]{\ExamPairRightWidth}\centering #3\par\end{minipage}\par
  \endgroup\smallskip}

% Spacing only. Payloads are invoked directly; no frames or backgrounds exist.
\newenvironment{ExamSolutionSummary}{%
  \begingroup
  \setlength{\parskip}{2pt}%
  \setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}%
  \setlength{\abovedisplayshortskip}{2pt}\setlength{\belowdisplayshortskip}{2pt}%
  \setlength{\tabcolsep}{5pt}%
}{\par\endgroup}
\endinput
'''
(root/'exam_solution_support.tex').write_text(header+local+footer,encoding='utf-8')
print('Support asset staged:',len((header+local+footer).splitlines()),'lines')
