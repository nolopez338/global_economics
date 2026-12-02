from pathlib import Path
import re
p=Path(__file__).with_name('generate.py')
s=p.read_text()
s=s.replace(r"'Calculate $P_{p_0}(X=2)$ and $P_{p_0}(1\leq X\leq2)$.',r",r"r'Calculate $P_{p_0}(X=2)$ and $P_{p_0}(1\leq X\leq2)$.',r")
# Apply source-derived layout refinements after assembling basic fragments.
insert=r'''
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
byid['B10']['question']='Give complete distributions at the parameter endpoints.'
byid['B10']['body']=byid['B10']['body'].replace('These definitions avoid $0^0$.','Avoid $0^0$.').replace('Use the count or USD value $c$ from the table; the earlier PMF/CDF forms still apply.','Use each count or USD value $c$ in the table. The earlier forms still apply.')
byid['C1']['body']=byid['C1']['body'].replace('The interval includes one or two meets going ahead during the week; counts \\Cnt0 and \\Cnt3 are excluded.','One or two meets go ahead in the week; exclude \\Cnt0 and \\Cnt3.')
byid['C2']['question']='Find each strict-loss count event and its initial probability.'
byid['C2']['body']=byid['C2']['body'].replace(r'\[P_{p_0}(\Mon{Y_1}<\Mon0)=\qinit0=\Prb{\tfrac8{27}}\approx\Prb{0.2963}.\]',r'\[\begin{aligned}P_{p_0}(\Mon{Y_1}<\Mon0)&=\qinit0\\&=\Prb{\tfrac8{27}}\approx\Prb{0.2963}.\end{aligned}\]')
byid['C2']['body']=byid['C2']['body'].replace(r'\[P_{p_0}(\Mon{Y_2}<\Mon0)=\qinit3=\Prb{\tfrac1{27}}\approx\Prb{0.0370}.\]',r'\[\begin{aligned}P_{p_0}(\Mon{Y_2}<\Mon0)&=\qinit3\\&=\Prb{\tfrac1{27}}\approx\Prb{0.0370}.\end{aligned}\]')
byid['C2']['body']=byid['C2']['body'].replace('Dividing by \\Mon{$-27$} reverses the inequality. Here \\Cum{$F_{Y_2}(0)$} includes zero; the strict-loss probability excludes it.','The negative divisor reverses the inequality. A CDF at zero includes zero profit; a strict loss excludes it.')
'''
s=s.replace("content=''\nfor s in steps:",insert+"\ncontent=''\nfor s in steps:")
# Map overall size: preserve miniature geometry, shorten vertical group spacing.
s=s.replace('y=-gi*1.45','y=-gi*1.28').replace("w='8.7mm',h='4.7mm'","w='8.7mm',h='4mm'")
s=s.replace("r'\\begin{center}\\Map'","r'\\begin{center}\\Map'") # mapframe uses ordinary string below
s=s.replace("+'\\n\\\\begin{center}\\\\Map'+name+'\\\\end{center}\\n'+key)","+'\\n{\\\\centering \\\\Map'+name+'\\\\par}\\n'+key)")
s=s.replace("'B4':(0,-1.9),'B5':(3.1,-1.9)","'B4':(0,-1.7),'B5':(3.1,-1.7)")
s=s.replace("(0,-3.8)","(0,-3.4)").replace("(3.1,-3.8)","(3.1,-3.4)").replace("(6.2,-3.8)","(6.2,-3.4)").replace("(9.3,-3.8)","(9.3,-3.4)")
s=s.replace(r'\subtitle{Grade 10 \enspace | \enspace Term 2 \enspace | \enspace Lesson 1}',r'\subtitle{Grade 10 | Term 2 | Lesson 1}')
# Context was barely overfull: one less blank paragraph and table environment glue.
s=s.replace('All weekly costs are included. Count events requested:', 'Count events requested:')
p.write_text(s)
print('Updated generator layout.')
