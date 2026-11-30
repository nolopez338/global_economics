from pathlib import Path
import shutil, subprocess, json, sys
root=Path(__file__).resolve().parents[2]
out=Path(__file__).resolve().parent
skill=root/'.agents/skills/math-summary-diagrams-home-practice'
shutil.copy2(skill/'assets/practice_procedure_diagrams.tex',out/'practice_procedure_diagrams.tex')
shutil.copytree(root/'book/preamble',out/'preamble',dirs_exist_ok=True)
scaffold=(root/'.agents/skills/global-economics-home-practice/assets/template_home_practice.tex').read_text()
(out/'scaffold-original.tex').write_text(scaffold)
prefix=scaffold.split(r'\title{')[0]
prefix+=r"""
\input{highlights/specific_highlights.tex}
\CoordinatedTermTwoPalette
\ifdefined\DisableFixtureHighlights\GTenHighlightsfalse\fi
\PPDeclareFamily{induced}{
  \PPStage{inputs}{Shared event states}
  \PPStage{values}{Indicator values}
  \PPStage{transform}{Transform values}
  \PPStage{represent}{Induced distributions}}
\PPDeclareFamily{travel}{
  \PPStage{given}{Known quantities}
  \PPStage{rate}{Rate and substitution}
  \PPStage{check}{Result and check}}
\PPDeclareFamily{long}{
  \PPStage{given}{Shared measurements and a deliberately descriptive heading}
  \PPStage{calc}{Calculate the distance from a piecewise speed profile}
  \PPExtension{extension}{Combine distances}{Add the segments}
  \PPStage{result}{Interpret and check}}
\newcommand{\V}[1]{\GTenHLValue{#1}}
\newcommand{\Y}[1]{\GTenHLSecond{#1}}
\newcommand{\Z}[1]{\GTenHLThird{#1}}
\newcommand{\Prob}[1]{\HLProbability{#1}}
\newcommand{\Cum}[1]{\HLCumulativeProbability{#1}}
\newcommand{\Fun}[1]{\HLGtenCThreeFunction{#1}}
\ifGTenHighlights
\colorlet{FixtureCDFInk}{MathHLCumulativeColor!65!black}
\colorlet{FixtureMassInk}{GTenHLProbability!65!black}
\else
\colorlet{FixtureCDFInk}{black}
\colorlet{FixtureMassInk}{black}
\fi
% Real CDF and PMF, with identical physical probability scales in all columns.
% variable, lower value, upper value, mass at lower value, units, value role
\newcommand{\DistributionGraphs}[6]{%
\pgfmathsetmacro{\lo}{#2-.25*(#3-#2)}
\pgfmathsetmacro{\hi}{#3+.25*(#3-#2)}
\pgfmathsetmacro{\uppermass}{1-#4}
\begin{tikzpicture}
\begin{axis}[width=.66\linewidth,height=18mm,scale only axis,
 xmin=\lo,xmax=\hi,ymin=-.04,ymax=1.12,axis lines=left,
 xtick={#2,#3},ytick={0,1},tick label style={font=\footnotesize},
 label style={font=\footnotesize},ylabel={$\Cum{F_{#1}}$},yticklabel={$\Cum{\pgfmathprintnumber{\tick}}$},
 xticklabel={$#6{\pgfmathprintnumber{\tick}}$},clip=false]
\addplot[FixtureCDFInk,thick,<-] coordinates {(\lo,0)(#2,0)};
\addplot[FixtureCDFInk,thick] coordinates {(#2,#4)(#3,#4)};
\addplot[FixtureCDFInk,thick,->] coordinates {(#3,1)(\hi,1)};
\addplot[FixtureCDFInk,only marks,mark=*,mark options={fill=white},mark size=1.3pt]
 coordinates {(#2,0)(#3,#4)};
\addplot[FixtureCDFInk,only marks,mark=*,mark size=1.3pt]
 coordinates {(#2,#4)(#3,1)};
\node[anchor=south,font=\footnotesize] at (axis cs:{(#2+#3)/2},#4)
 {$\Cum{#4}$};
\end{axis}
\end{tikzpicture}\par\medskip
\begin{tikzpicture}
\begin{axis}[width=.66\linewidth,height=18mm,scale only axis,
 xmin=\lo,xmax=\hi,ymin=-.04,ymax=1.12,axis lines=left,
 xtick={#2,#3},ytick={0,1},tick label style={font=\footnotesize},
 label style={font=\footnotesize},ylabel={$\Prob{m_{#1}}$},yticklabel={$\Prob{\pgfmathprintnumber{\tick}}$},xlabel={#5},
 xticklabel={$#6{\pgfmathprintnumber{\tick}}$},clip=false]
\addplot[FixtureMassInk,thick] coordinates {(#2,0)(#2,#4)};
\addplot[FixtureMassInk,thick] coordinates {(#3,0)(#3,{1-#4})};
\addplot[FixtureMassInk,only marks,mark=*,mark size=1.3pt]
 coordinates {(#2,#4)(#3,{1-#4})};
\node[anchor=south,font=\footnotesize] at (axis cs:#2,#4) {$\Prob{#4}$};
\node[anchor=south,font=\footnotesize] at (axis cs:#3,{1-#4})
 {$\Prob{\pgfmathprintnumber[fixed,precision=2]{\uppermass}}$};
\end{axis}
\end{tikzpicture}}
"""
mapbody=r"""
\begin{PracticeMap}[mode=detailed,row gap=4mm,corridor=7mm]{induced}
\PPRow[gap=4mm]{
 \PPCard{event1}{$E$: active, $P(E)=\Prob{p}=\Prob{.25}$}
 \PPCard{event0}{$E^c$: inactive, $P(E^c)=\Prob{.75}$}}
\PPRow[gap=6mm]{
 \PPCard[width=fit]{state1}{$\V{X(\omega)}=\V{1}$ for $\omega\in E$}
 \PPCard[width=fit]{state0}{$\V{X(\omega)}=\V{0}$ for $\omega\in E^c$}}
\PPWide[gap=5mm]{mapY}{\textbf{Credit transformation: $\Y{Y}=\Fun{f}(\V{X})$}\par
 $\Fun{f}(x)=10x-2$;\quad
 $\Y{f(0)}=\Y{-2}$ credits,\quad $\Y{f(1)}=\Y{8}$ credits}
\PPWide[gap=7mm]{mapZ}{\textbf{Stock transformation: $\Z{Z}=\Fun{g}(\V{X})$}\par
 $\Fun{g}(x)=5-4x$;\quad
 $\Z{g(0)}=\Z{5}$ units,\quad $\Z{g(1)}=\Z{1}$ unit}
\PPRow[gap=3mm]{
 \PPLabel{headX}{$\V{X}$ (unitless)}
 \PPLabel{headY}{$\Y{Y}$ (credits)}
 \PPLabel{headZ}{$\Z{Z}$ (stock units)}}
\PPRow[gap=3mm]{
 \PPCard{cdfX}{$\Cum{F_X(t)}$\par
  $\begin{cases}\Cum{0},&t<\V{0}\\ \Cum{.75},&\V{0}\le t<\V{1}\\\Cum{1},&t\ge\V{1}\end{cases}$}
 \PPCard{cdfY}{$\Cum{F_Y(t)}$\par
  $\begin{cases}\Cum{0},&t<\Y{-2}\\ \Cum{.75},&\Y{-2}\le t<\Y{8}\\\Cum{1},&t\ge\Y{8}\end{cases}$}
 \PPCard{cdfZ}{$\Cum{F_Z(t)}$\par
  $\begin{cases}\Cum{0},&t<\Z{1}\\ \Cum{.25},&\Z{1}\le t<\Z{5}\\\Cum{1},&t\ge\Z{5}\end{cases}$}}
\PPRow[gap=4mm]{
 \PPCard{pmfX}{$\Prob{m_X}$\par $\V{0}:\Prob{.75}$;\ $\V{1}:\Prob{.25}$\par zero elsewhere}
 \PPCard{pmfY}{$\Prob{m_Y}$\par $\Y{-2}:\Prob{.75}$;\ $\Y{8}:\Prob{.25}$\par zero elsewhere}
 \PPCard{pmfZ}{$\Prob{m_Z}$\par $\Z{1}:\Prob{.25}$;\ $\Z{5}:\Prob{.75}$\par zero elsewhere}}
\PPRow[gap=2mm]{
 \PPGraph{graphX}{\DistributionGraphs{X}{0}{1}{.75}{unitless}{\V}}
 \PPGraph{graphY}{\DistributionGraphs{Y}{-2}{8}{.75}{credits}{\Y}}
 \PPGraph{graphZ}{\DistributionGraphs{Z}{1}{5}{.25}{stock units}{\Z}}}
\PPConnect{event1}{state1}{}
\PPConnect{event0}{state0}{}
\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{state1}{mapY}
 {-- (2mm,0 |- \PPNode{state1}.west) |-}{}
\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{state1}{mapZ}
 {-- (2mm,0 |- \PPNode{state1}.west) |-}{}
\PPRoute[ppd/from anchor=east,ppd/to anchor=east,dashed]{state0}{mapY}
 {-- ([xshift=5mm]\PPNode{mapY}.east |- \PPNode{state0}.east) |-}{}
\PPRoute[ppd/from anchor=east,ppd/to anchor=east,dashed]{state0}{mapZ}
 {-- ([xshift=5mm]\PPNode{mapY}.east |- \PPNode{state0}.east) |-}{}
% A halo makes the necessary crossing a nonjunction, as in the reference.
\PPRoute[ppd/from anchor=west,preaction={draw=white,line width=2pt,-}]{mapY}{headY}
 {-- (4mm,0 |- \PPNode{mapY}.west) |- ([yshift=2mm]\PPNode{headY}.north) --}{}
\PPConnect[ppd/from anchor=south east]{mapZ}{headZ}{}
\PPConnect{headX}{cdfX}{}
\PPConnect{headY}{cdfY}{}
\PPConnect{headZ}{cdfZ}{}
\end{PracticeMap}
\textbf{Read the map.} Solid state-input routes carry $X=1$; dashed routes carry
$X=0$. Arrows show dependence or value mapping, not causation.
Each column shows the same distribution in two formulas and two graphs:
CDF above PMF. Open points exclude endpoints; filled points include them.
Retain each state's probability when transforming values.
The decreasing $g$ reverses support order: $P(Z=1)=.25$, $P(Z=5)=.75$.
"""
body=r"""\begin{document}
\phantomsection\label{toc}
\textbf{Synthetic scaffold fixture: shared states and induced distributions}\par
No classroom activity is used as an editable fixture.
"""+mapbody+r"""
\clearpage
\section*{A different family: distance, rate and check}
The detailed introduction uses a constant-speed journey of 120 km in 2 h.
The arrows supply known quantities to the calculation, then the rate to the check.
\label{fixture:intro}
\begin{PracticeMap}[mode=detailed]{travel}
\PPRow[width=130mm]{\PPStageCard{given}{given}{$d=120\,\mathrm{km}$; $t=2\,\mathrm{h}$}}
\PPRow[width=150mm]{\PPStageCard{rate}{rate}{Rule $v=d/t$; substitution $v=120/2$}}
\PPRow[width=130mm]{\PPStageCard{check}{check}{$v=60\,\mathrm{km/h}$; $vt=60(2)=120\,\mathrm{km}$}}
\PPConnect{given}{rate}{}\PPConnect{rate}{check}{}
\end{PracticeMap}
\textbf{Symbolic reusable procedure.} See \hyperref[fixture:intro]{the detailed introduction}.
\begin{PracticeMap}[mode=symbolic]{travel}
\PPRow[width=110mm]{\PPStageCard{given}{given}{$d$ in km; $t>0$ in h}}
\PPRow[width=110mm]{\PPStageCard{rate}{rate}{$v=d/t$}}
\PPRow[width=110mm]{\PPStageCard{check}{check}{$v$ in km/h; $vt=d$}}
\PPConnect{given}{rate}{}\PPConnect{rate}{check}{}
\end{PracticeMap}
\textbf{Worked reasoning.} A 150 km trip takes 3 h at constant speed,
so $v=d/t=150/3=50$ km/h; $50(3)=150$ km checks the result.
\label{fixture:worked}
\begin{PracticeMap}[mode=compact]{travel}
\PPRow[width=110mm]{\PPStageCard{given}{given}{$d=150\,\mathrm{km}$; $t=3\,\mathrm{h}$}}
\PPRow[width=130mm]{\PPStageCard{rate}{rate}{$v=d/t=150/3=50\,\mathrm{km/h}$}}
\PPRow[width=110mm]{\PPStageCard{check}{check}{$vt=50(3)=150\,\mathrm{km}$}}
\PPConnect{given}{rate}{}\PPConnect{rate}{check}{}
\end{PracticeMap}
\secInicio[fixture:worked][fixture:intro]
\clearpage\textbf{Necessary continuation: part 1 of 2}\par An eight-segment trip requires the segment calculations and cumulative distance/time checks below. Continue after segment 4; all cumulative quantities retain their units.
\begin{PracticeMap}[mode=detailed,row gap=6mm]{long}
\PPRow{\PPStageCard{given}{given}{\begin{tabular}{@{}lrr@{}} Segment & speed (km/h) & time (h)\\
1 & 30 & 2\\
2 & 45 & 4\\
3 & 60 & 2\\
4 & 40 & 3\\
5 & 50 & 2\\
6 & 35 & 4\\
7 & 55 & 2\\
8 & 65 & 1\\\end{tabular}}}
\PPRow{\PPStageCard{calc}{seg1}{\textbf{Segment 1}\par $\begin{aligned}d_1&=v_1t_1=30(2)=60\,\mathrm{km},\\D_1&=60\,\mathrm{km},\qquad T_1=2\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{calc}{seg2}{\textbf{Segment 2}\par $\begin{aligned}d_2&=v_2t_2=45(4)=180\,\mathrm{km},\\D_2&=240\,\mathrm{km},\qquad T_2=6\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{calc}{seg3}{\textbf{Segment 3}\par $\begin{aligned}d_3&=v_3t_3=60(2)=120\,\mathrm{km},\\D_3&=360\,\mathrm{km},\qquad T_3=8\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{calc}{seg4}{\textbf{Segment 4}\par $\begin{aligned}d_4&=v_4t_4=40(3)=120\,\mathrm{km},\\D_4&=480\,\mathrm{km},\qquad T_4=11\,\mathrm{h}.\end{aligned}$}}
\PPWide{boundary}{\textbf{Outgoing quantities for part 2:} $D_4=480\,\mathrm{km}$ and $T_4=11\,\mathrm{h}$. Remaining segments: 5 through 8.}
\PPConnect{given}{seg1}{}
\PPConnect{seg1}{seg2}{}
\PPConnect{seg2}{seg3}{}
\PPConnect{seg3}{seg4}{}
\PPConnect{seg4}{boundary}{}\end{PracticeMap}
\clearpage\textbf{Necessary continuation: part 2 of 2}\par Continue with the exact outputs of part 1. The cumulative distance is not a speed; divide by total time only after adding every segment.
\begin{PracticeMap}[mode=detailed,row gap=6mm]{long}
\PPWide{boundary}{\textbf{Incoming quantities from part 1:} $D_4=480\,\mathrm{km}$, $T_4=11\,\mathrm{h}$. Remaining $(v_i,t_i)$: $(50,2)$, $(35,4)$, $(55,2)$, $(65,1)$ in km/h and h.}
\PPRow{\PPStageCard{calc}{seg5}{\textbf{Segment 5}\par $\begin{aligned}d_5&=v_5t_5=50(2)=100\,\mathrm{km},\\D_5&=580\,\mathrm{km},\qquad T_5=13\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{calc}{seg6}{\textbf{Segment 6}\par $\begin{aligned}d_6&=v_6t_6=35(4)=140\,\mathrm{km},\\D_6&=720\,\mathrm{km},\qquad T_6=17\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{calc}{seg7}{\textbf{Segment 7}\par $\begin{aligned}d_7&=v_7t_7=55(2)=110\,\mathrm{km},\\D_7&=830\,\mathrm{km},\qquad T_7=19\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{calc}{seg8}{\textbf{Segment 8}\par $\begin{aligned}d_8&=v_8t_8=65(1)=65\,\mathrm{km},\\D_8&=895\,\mathrm{km},\qquad T_8=20\,\mathrm{h}.\end{aligned}$}}
\PPRow{\PPStageCard{extension}{extension}{All eight segments combine to $D_8=895\,\mathrm{km}$ and $T_8=20\,\mathrm{h}$.}}
\PPRow{\PPStageCard{result}{result}{$v_{\rm avg}=D_8/T_8=895/20=44.75\,\mathrm{km/h}$.\par Check: $44.75(20)=895\,\mathrm{km}$. Unequal time intervals require total distance divided by total time.}}
\PPConnect{boundary}{seg5}{}
\PPConnect{seg5}{seg6}{}
\PPConnect{seg6}{seg7}{}
\PPConnect{seg7}{seg8}{}
\PPConnect{seg8}{extension}{}\PPConnect{extension}{result}{}\end{PracticeMap}
\textbf{Independent task (unsolved).} Repeat the reasoning for a different eighth-segment speed.
\end{document}
"""
(out/'repository-enabled.tex').write_text(prefix+body,encoding='utf-8')
(out/'repository-disabled.tex').write_text(r'\def\DisableFixtureHighlights{1}'+'\n'+r'\input{repository-enabled.tex}'+'\n')
# Check the guide's executable example as published.
guide=(skill/'references/procedure_diagrams.md').read_text(encoding='utf-8')
for block in guide.split('~~~tex')[1:]:
    candidate=block.split('~~~')[0].strip()
    if candidate.startswith(r'\documentclass'):
        (out/'guide-example.tex').write_text(candidate+'\n')
        break
for name in ['repository-enabled','repository-disabled','guide-example','smoke']:
    for n in range(2):
        proc=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',name+'.tex'],cwd=out,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (out/f'{name}-build-{n+1}.txt').write_bytes(proc.stdout)
        if proc.returncode:
            print(proc.stdout.decode(errors='replace')[-2500:])
            sys.exit(proc.returncode)
    print(name,'compiled twice')

