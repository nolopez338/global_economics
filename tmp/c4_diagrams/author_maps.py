from pathlib import Path
from fractions import Fraction as F
from math import comb,lcm
import re,json,shutil

root=Path(__file__).resolve().parents[2]
dest=root/'book/grade10/term_2/1-practice_activities'
work=root/'tmp/c4_diagrams'
source=dest/'G10_T2_L1_C4_practice_activity.tex'
data=[
 ('art',4,F(2,5),'premium purchases','one weekend',[('small print batch',-20,20),('large print batch',-40,40)],'eq',2,2),
 ('internet',3,F(1,10),'disrupted sessions','one day',[('home internet alone',100,-40),('mobile-data backup',60,-25)],'ge',1,3),
 ('inventory',4,F(2,5),'paid sticker orders','one weekend',[('basic sticker pack',-40,30),('premium sticker pack',-20,50)],'le',0,2),
 ('coffee',4,F(1,2),'fairs that go ahead','one day',[('portrait sessions',-40,35),('online CV workshop',100,-30)],'range',1,3),
 ('energy',4,F(1,4),'confirmed projects','one month',[('social-media graphics',-30,30),('short video edits',-60,30)],'eq',1,1),
 ('manufacturing',3,F(3,5),'ceremonies that go ahead','one quarter',[('basic photo package',-100,100),('edited photo package',-100,200)],'ge',2,3),
 ('restaurant',5,F(9,25),'confirmed food orders','one evening',[('simple menu',-80,36),('budget menu',-20,48),('full menu',-100,100)],'range',2,4),
 ('agriculture',4,F(1,2),'paid group bookings','one university term',[('walking group',-70,40),('dance sessions',-30,55),('circuit sessions',-150,75)],'le',0,1),
]
display_names={'art':'art-print orders','internet':'livestream sessions','inventory':'sticker orders','coffee':'fair photos and CV help','energy':'digital projects','manufacturing':'graduation photography','restaurant':'catering menus','agriculture':'fitness bookings'}
def tex(x):
 x=F(x)
 return str(x.numerator) if x.denominator==1 else rf'\frac{{{x.numerator}}}{{{x.denominator}}}'
def role(name,x):return '\\'+name+'{'+str(x)+'}'
def c(x):return role('Count',x)
def m(x):return role('Money',x)
def p(x):return role('SuccessProb',x)
def q(x):return role('HLProbability',x)
def e(x):return role('ExpectedValue',x)
def f(x):return role('TransformationFunction',x)
def cu(x):return role('HLCumulativeProbability',x)
def math(x):return '$'+x+'$'
def affine(a,b,var):return m(a)+('+' if b>0 else '-')+m(abs(b))+var
def card(stage,node,content):return rf'\PPStageCard{{{stage}}}{{{node}}}{{{content}}}'
def row(cards):return '\\PPRow{\n'+'\n'.join(cards)+'\n}\n'
def edge(a,b):return rf'\PPConnect{{{a}}}{{{b}}}{{}}'+'\n'
def table(headers,rows):
 return r'\begin{tabular}{@{}'+'c'*len(headers)+r'@{}}'+' & '.join(headers)+r'\\\hline '+ '\n'+(r'\\'+'\n').join(' & '.join(r) for r in rows)+r'\end{tabular}'
def title(text,label):return '\\clearpage\\phantomsection\\label{'+label+'}\n\\textbf{'+text+'}\\par\n'
def wrapmacro(name,s):
 # Match the named C3 reference's marker padding, scoped to each new map.
 # Normal-size glyphs, semantic roles and the shared on/off renderer persist.
 return '\\newcommand{\\'+name+'}{%\n\\begingroup\n'+r'\tikzset{gten marker/.append style={inner xsep=.4mm,inner ysep=.2mm}}'+'\n'+s+'\n\\endgroup\n}\n'

families=r'''% C4-specific diagram definitions; mathematical roles belong to the activity.
% Exact v2 neutral snapshot, deliberately separate from the untouched local v1.
\input{practice_procedure_diagrams_v2.tex}
\PPDeclareFamily{c4-model}{
 \PPStage{trials}{M1. Trials and count}
 \PPStage{masses}{M2. Shared count distribution}
 \PPStage{values}{M3. Values keep their masses}
 \PPStage{ordered}{M4. Ordered distributions}
 \PPStage{events}{M5. Strict losses}}
\PPDeclareFamily{c4-expectation}{
 \PPStage{fixed}{E1. Fixed rules and initial count mean}
 \PPStage{initial}{E2. Initial expected net profit}
 \PPStage{line}{E3. Vary only the trial probability}
 \PPStage{signs}{E4. Individual zero and signs}
 \PPStage{checks}{E5. Graph and interpretation checks}}
% Arrows mean calculation dependencies. A branch reuses inputs for each plan;
% alternatives never join, since no pairwise comparison is being calculated.
\newcommand{\CFourPlanEdges}[1]{%
 \PPConnect{mass}{value#1}{}%
 \PPConnect{value#1}{dist#1}{}%
 \PPConnect{dist#1}{loss#1}{}}
\newcommand{\CFourMeanEdges}[1]{%
 \PPConnect{fixed}{initial#1}{}%
 \PPConnect{initial#1}{line#1}{}%
 \PPConnect{line#1}{sign#1}{}%
 \PPConnect{sign#1}{check#1}{}}
% Small, independent line graphs. Values are supplied by each actual solution.
% No new semantic color: all lines and axes are neutral; labels reuse roles.
\newcommand{\CFourMeanGraph}[5]{%
 \begin{tikzpicture}\begin{axis}[
 width=.88\linewidth,height=4.4cm,axis lines=left,
 xmin=0,xmax=1,ymin=#4,ymax=#5,
 xtick={0,1},ytick={#1,0,#2},grid=major,
 xlabel={$\SuccessProb{p}$},ylabel={\ExpectedValue{USD}},
 tick label style={font=\normalsize},label style={font=\normalsize}]
 \addplot[gray,domain=0:1,samples=2]{0};
 \addplot[black,domain=0:1,samples=2]{#1+(#2-#1)*x};
 \addplot[black,only marks,mark=*,mark size=1.5pt] coordinates {(0,#1) (1,#2) (#3,0)};
 \end{axis}\end{tikzpicture}}
'''

def model(d,detailed=False):
 key,n,p0,count,period,plans,kind,lo,hi=d
 probs=[F(comb(n,k))*p0**k*(1-p0)**(n-k) for k in range(n+1)]
 den=lcm(*(x.denominator for x in probs))
 nums=[int(x*den) for x in probs]
 cum=[sum(nums[:k+1]) for k in range(n+1)]
 event=sum(probs[lo:hi+1])
 evt= {'eq':c('X')+'='+c(lo),'le':c('X')+r'\leq '+c(hi),'ge':c('X')+r'\geq '+c(lo),'range':c(lo)+r'\leq '+c('X')+r'\leq '+c(hi)}[kind]
 evcalc={'eq':q(f'q_{{{lo}}}(p_0)'),'le':cu(f'F_{{X;p_0}}({hi})'),'ge':'1-'+cu(f'F_{{X;p_0}}({lo-1})'),'range':cu(f'F_{{X;p_0}}({hi})')+'-'+cu(f'F_{{X;p_0}}({lo-1})')}[kind]
 label=f'c4-map-{key}-'+('detailed-model' if detailed else 'model')
 s=title(('Detailed model map' if detailed else 'Task 1 compact map')+' --- '+display_names[key],label)
 s+=r'\hyperref[c4-symbolic-model]{Reusable model map}. '
 if detailed:
  s+=r'M1--M5 name the same stages in every model map. Arrows supply inputs for the next calculation; branches reuse the count masses for each plan, without asserting independence.'+'\n'
 else:s+=r'\hyperref[c4-map-art-detailed-model]{M1--M5 explained with actual data}.'+'\n'
 s+='\\begin{PracticeMap}[mode='+('detailed' if detailed else 'compact')+r',row gap=4mm]{c4-model}'+'\n'
 trial=rf'{math(role("TrialCount","n")+"="+role("TrialCount",n))}; {math(p("p_0")+"="+p(tex(p0)))}; '+count+' per '+period+r'.\\'
 event_name={'art':'premium purchase','internet':'disrupted session','inventory':'paid sticker order','coffee':'fair goes ahead','energy':'confirmed project','manufacturing':'ceremony goes ahead','restaurant':'confirmed food order','agriculture':'paid group booking'}[key]
 trial+=math(role('HLMathEvent','E_j'))+': '+event_name+', '+math(role('Indicator','B_j')+'='+role('Indicator',1))+'; '
 trial+=math(role('HLMathEvent','E_j^c'))+': its complement, '+math(role('Indicator','B_j')+'='+role('Indicator',0))+r'.\\'
 trial+=r'Fixed trial count; two exhaustive outcomes; independent trials; common '+math(p('p'))+r'.\\'
 trial+=math(c('X')+r'=\sum_{j=1}^{'+str(n)+'}'+role('Indicator','B_j')+r'\sim\operatorname{Bin}('+role('TrialCount',n)+','+p('p')+')')
 s+=row([card('trials','trials',trial)])
 law=math(q('q_k(')+p('p')+q(')')+'='+rf'\binom{{{n}}}{{k}}'+p('p')+'^{'+c('k')+'}'+role('FailureProb','(1')+'-'+p('p')+role('FailureProb',')')+'^{'+str(n)+'-k}')+r', '+math(c('k')+r'=0,\ldots,'+c(n))+'. '
 law+=rf' $D={den}$.'+r'\\'
 law+=table([math(c('k'))]+[math(c(k)) for k in range(n+1)],[[math('D'+q('q_k(')+p('p_0')+q(')'))]+[math(q(x)) for x in nums],[math('D'+cu('F_{X;p_0}(')+c('k')+cu(')'))]+[math(cu(x)) for x in cum]])+r'\\'
 law+=math(role('HLProbability','P_{p_0}(')+evt+q(')')+'='+evcalc+'='+q(tex(event))+r'\approx '+q(f'{float(event):.4f}'))
 s+=row([card('masses','mass',law)])
 vals=[];dist=[];loss=[]
 for i,(name,a,b) in enumerate(plans,1):
  var=f'Y_{i}';fn=f'f_{i}'
  sample=2; image=a+b*sample
  v=math(m(var))+': '+name+r'\\'+math(m(var)+'='+affine(a,b,c('X')))+r' (USD).\\'
  if detailed:
   v+=math(f(fn+'(')+c(sample)+f(')')+'='+m(a)+('+' if b>0 else '-')+m(abs(b))+'('+c(sample)+')='+m(image))+r'\\'
   v+=math(q('m_{'+var+'}(')+m(image)+q(')')+'='+q(f'q_{sample}(')+p('p')+q(')'))
  else:
   v+=math(q('m_{'+var+'}(')+f(fn+'(')+c('k')+f(')')+q(')')+'='+q('q_k(')+p('p')+q(')'))
  vals.append(card('values',f'value{i}',v))
  order=sorted(range(n+1),key=lambda k:a+b*k)
  rows=[];running=0
  for k in order:
   running+=nums[k]
   rows.append([math(m(a+b*k)),math(q(f'q_{k}')) ,math(cu(running))])
  dt=math(m(var))+r': support for $0<p<1$ (USD)\\'
  dt+=table([math(m('y')),math(q('m(')+m('y')+q(')')),math('D'+cu('F(')+m('y')+';'+p('p_0')+cu(')'))],rows)+r'\\'
  dt+=math(p('p')+'='+p(0))+': '+math(m(a))+'; '+math(p('p')+'='+p(1))+': '+math(m(a+b*n))+'.'
  dist.append(card('ordered',f'dist{i}',dt))
  threshold=F(-a,b)
  losses=[k for k in range(n+1) if a+b*k<0]
  cutoff=(r'\leq '+c(max(losses))) if b>0 else (r'\geq '+c(min(losses)))
  sign='<' if b>0 else '>'
  lp=sum(probs[k] for k in losses)
  ls=math(m(var)+'<'+m(0)+r'\iff '+c('X')+sign+c(tex(threshold)))+r'\\'
  ls+=math(r'\iff '+c('X')+cutoff)+r'; zero USD excluded.\\'
  ls+=math(q('P_{p_0}(')+m(var)+'<'+m(0)+q(')')+'='+q(tex(lp)))+(r'\\' if len(plans)==3 else ' ')+math(r'\approx '+q(f'{float(lp):.4f}'))
  loss.append(card('events',f'loss{i}',ls))
 s+=row(vals)+row(dist)+row(loss)+edge('trials','mass')
 s+=''.join(rf'\CFourPlanEdges{{{i}}}'+'\n' for i in range(1,len(plans)+1))
 s+=r'\end{PracticeMap}'+'\n'
 s+=r'\textbf{Table key.} M2\textquotesingle s $Dq_k,DF_X$ rows and M4\textquotesingle s last column are initial numerators over $D$; $q_k=q_k(p)$ in M4. '
 s+=r'For $0<p<1$, tables list full supports. PMFs are zero elsewhere; CDFs sum masses through each threshold, with zero below the minimum and one at/above the maximum. '
 s+=rf'At $p=0,1$, only count $0,{n}$ and its monetary image survive with mass one: each CDF jumps there. Strict losses exclude zero USD.'+'\n'
 if detailed:
  s+=r'M3 retains masses; M4 sorts value--mass pairs (reversing decreasing rules); M5 selects negatives. Count units and USD per period stay distinct.'+'\n'
 return s

def expectation(d,detailed=False):
 key,n,p0,count,period,plans,*_=d
 label=f'c4-map-{key}-'+('detailed-expectation' if detailed else 'expectation')
 s=title(('Detailed expectation map' if detailed else 'Task 2 compact map')+' --- '+display_names[key],label)
 s+=r'\hyperref[c4-symbolic-expectation]{Reusable expectation map}. '
 if detailed:
  s+=r'E1--E5 retain their identities throughout. Arrows carry a common count mean into each plan, then retain its coefficients while varying $p$, solve its own zero and check its graph.'+'\n'
 else:s+=r'\hyperref[c4-map-internet-detailed-expectation]{E1--E5 explained with actual data}.'+'\n'
 s+='\\begin{PracticeMap}[mode='+('detailed' if detailed else 'compact')+r',row gap=4mm]{c4-expectation}'+'\n'
 fixed=rf'Keep {math(role("TrialCount","n")+"="+role("TrialCount",n))} and every monetary rule fixed; vary only {math(p("p")+r"\in[0,1]")}.\\'
 fixed+=math(p('p_0')+'='+p(tex(p0)))+'; '+math(e(r'\mathbb E[')+c('X')+e(']')+'='+role('TrialCount',n)+'('+p(tex(p0))+')='+c(tex(n*p0)))+' '+count+'.'
 s+=row([card('fixed','fixed',fixed)])
 initial=[];lines=[];signs=[];checks=[];graphs=[]
 common_min=min(min(a,a+b*n) for _,a,b in plans);common_max=max(max(a,a+b*n) for _,a,b in plans)
 pad=F(common_max-common_min,8)
 for i,(name,a,b) in enumerate(plans,1):
  var=f'Y_{i}';mean=e(r'\mathbb E[')+m(var)+e(']');slope=b*n;root=F(-a,slope);end=a+slope
  init=a+b*n*p0
  initial.append(card('initial',f'initial{i}',math(m(var))+': '+name+r'\\'+math(m(var)+'='+affine(a,b,c('X')))+r'\\'+math(mean+'='+m(a)+'+('+m(b)+')('+c(tex(n*p0))+')')+r'\\'+math('='+e(tex(init)))+' USD per '+period+'.'))
  lines.append(card('line',f'line{i}',math(mean+'='+m(a)+'+('+m(b)+')('+role('TrialCount',n)+')'+p('p'))+r'\\'+math('='+affine(a,slope,p('p')))+r' (USD).'))
  pos='('+p(tex(root))+',1]' if b>0 else '[0,'+p(tex(root))+')'
  neg='[0,'+p(tex(root))+')' if b>0 else '('+p(tex(root))+',1]'
  sg=math(mean+'=0'+r'\iff '+p(f'p_{i}^*')+'='+p(tex(root)))+r'\\'
  sg+=math(mean+'>0'+r'\iff '+p('p')+r'\in '+pos)+r'\\'+math(mean+'<0'+r'\iff '+p('p')+r'\in '+neg)
  signs.append(card('signs',f'sign{i}',sg))
  ck=math(p('p')+'='+p(0)+r'\Rightarrow '+e(a)+r'\ \mathrm{USD}')+r';\\'
  ck+=math(p('p')+'='+p(1)+r'\Rightarrow '+e(end)+r'\ \mathrm{USD}')+r'.\\'
  ck+=math(m(a)+'+('+m(slope)+')('+p(tex(root))+')='+e(0))+r'.\\'
  ck+=('Expected net gain' if init>0 else 'Expected net loss' if init<0 else 'Break-even on average')+' initially.'
  checks.append(card('checks',f'check{i}',ck))
  if detailed:
   graphs.append(rf'\PPGraph{{graph{i}}}{{'+math(mean)+r'\\'+rf'\CFourMeanGraph{{{a}}}{{{end}}}{{{float(root)}}}{{{float(common_min-pad)}}}{{{float(common_max+pad)}}}'+r'\\'+math(p(f'p_{i}^*')+'='+p(tex(root)))+'; filled endpoints/root.}')
 s+=row(initial)+row(lines)+row(signs)+row(checks)
 if detailed:s+=row(graphs)
 s+=''.join(rf'\CFourMeanEdges{{{i}}}'+'\n' for i in range(1,len(plans)+1))
 if detailed:s+=''.join(edge(f'check{i}',f'graph{i}') for i in range(1,len(plans)+1))
 s+=r'\end{PracticeMap}'+'\n'
 s+=r'E5 checks the separate expectation lines in the written solution: endpoints include $p=0,1$, and each exact root lies on the zero line. '
 if detailed:s+=r'The two graphs use the same vertical scale; horizontal position is the unitless trial probability, vertical position is expected net profit in USD. '
 s+=r'Positive/negative intervals describe average net gain/loss per '+period+r'. Realized money is one support value; $P(Y_i<0)$ is a unitless chance, not an expectation. Zero average profit does not remove the chance of a loss.'+'\n'
 return s

def symbolic_model():
 s=title('Symbolic map --- build the model and money rules','c4-symbolic-model')
 s+=r'\hyperref[c4-map-art-detailed-model]{Detailed increasing example (M1--M5)}; \hyperref[c4-map-internet-detailed-model]{detailed decreasing example}. Each arrow carries the inputs for the next calculation.'+'\n'
 s+=r'\begin{PracticeMap}[mode=symbolic,row gap=5mm]{c4-model}'+'\n'
 s+=row([card('trials','trials',r'Fix period and $\TrialCount{n}$. Define $\HLMathEvent{E_j}$, $\HLMathEvent{E_j^c}$ and $\Indicator{B_j}=1$ or $\Indicator{0}$.\\Check fixed $\TrialCount{n}$, binary outcomes, independence and constant $\SuccessProb{p}$.\\$\Count{X}=\sum\Indicator{B_j}\sim\operatorname{Bin}(\TrialCount{n},\SuccessProb{p})$.')])
 s+=row([card('masses','mass',r'$\HLProbability{q_k(}\SuccessProb{p}\HLProbability{)}=\binom nk\SuccessProb{p}^{k}(1-\SuccessProb{p})^{n-k}$, $\Count{k}=0,\ldots,\TrialCount{n}$; zero elsewhere.\\For $0<p<1$, $S_X=\{0,\ldots,n\}$; $F_X(t)=\sum_{k\leq t}q_k(p)$ over these counts.\\Develop all masses, then evaluate at $\SuccessProb{p_0}$ and check $\sum q_k(p_0)=1$.\\$P(X=k)=q_k$; $P(X\leq b)=F_X(b)$; $P(X\geq a)=1-F_X(a-1)$;\\$P(a\leq X\leq b)=F_X(b)-F_X(a-1)$ for integer endpoints at the chosen $p$.')])
 s+=row([card('values','value',r'For each alternative $i$: $\Money{Y_i}=\TransformationFunction{f_i(}\Count{X}\TransformationFunction{)}=\Money{a_i}+\Money{b_i}\Count{X}$.\\$a_i$: USD per period at zero successes; $b_i$: USD per success; here $b_i\ne0$.\\Map $\Count{k}\mapsto\Money{a_i}+\Money{b_i}\Count{k}$; attach its unchanged mass $\HLProbability{q_k(p)}$.')])
 s+=row([card('ordered','increasing',r'$\Money{b_i}>0$: increasing values\\Sort $f_i(0),\ldots,f_i(n)$.\\$\displaystyle F_{Y_i}(t)=\sum_{\substack{0\leq k\leq n\\a_i+b_ik\leq t}}q_k(p)$.\\CDF rises by each mass at its value.'),card('ordered','decreasing',r'$\Money{b_i}<0$: decreasing values\\Sort $f_i(n),\ldots,f_i(0)$.\\$\displaystyle F_{Y_i}(t)=\sum_{\substack{0\leq k\leq n\\a_i+b_ik\leq t}}q_k(p)$.\\Reverse values and attached masses together.')])
 s+=row([card('events','lossplus',r'$\Money{b_i}>0$: strict loss\\$Y_i<0\iff X<-a_i/b_i$\\$\displaystyle X\leq\left\lceil\frac{-a_i}{b_i}\right\rceil-1$.'),card('events','lossminus',r'$\Money{b_i}<0$: strict loss\\$Y_i<0\iff X>-a_i/b_i$\\$\displaystyle X\geq\left\lfloor\frac{-a_i}{b_i}\right\rfloor+1$.')])
 s+=edge('trials','mass')+edge('mass','value')+edge('value','increasing')+edge('value','decreasing')+edge('increasing','lossplus')+edge('decreasing','lossminus')+r'\end{PracticeMap}'+'\n'
 s+=r'Each PMF is zero off its listed values. Each CDF includes its threshold, is zero below its minimum and one at/above its maximum. At $p=0$: $(X,Y_i)=(0,a_i)$ with mass one; at $p=1$: $(n,a_i+b_in)$ with mass one. Intersect loss counts with $\{0,\ldots,n\}$ and sum their initial masses; exclude zero USD. Apply the appropriate branch separately to each of two or three alternatives.'+'\n'
 return s

def symbolic_expectation():
 s=title('Symbolic map --- individual expected values','c4-symbolic-expectation')
 s+=r'\hyperref[c4-map-art-detailed-expectation]{Increasing example (E1--E5)}; \hyperref[c4-map-internet-detailed-expectation]{decreasing example}. Apply separately to every alternative, including all three advanced plans.'+'\n'
 s+=r'\begin{PracticeMap}[mode=symbolic]{c4-expectation}'+'\n'
 s+=row([card('fixed','fixed',r'Fix $\TrialCount{n}$ and $\Money{a_i},\Money{b_i}$; $\Money{Y_i}=\Money{a_i}+\Money{b_i}\Count{X}$.\\$\ExpectedValue{\mathbb E[}\Count{X}\ExpectedValue{]}=\sum kq_k(p)=\TrialCount{n}\SuccessProb{p}$; initially $\TrialCount{n}\SuccessProb{p_0}$.')])
 s+=row([card('initial','initial',r'$\ExpectedValue{\mathbb E_{p_0}[}\Money{Y_i}\ExpectedValue{]}=\sum_{k=0}^{n}f_i(k)q_k(p_0)=\Money{a_i}+\Money{b_i}\TrialCount{n}\SuccessProb{p_0}$ (USD/period).\\Calculate and interpret each initial value before varying $p$.')])
 s+=row([card('line','line',r'For $\SuccessProb{p}\in[0,1]$, keep the same coefficients: $\ExpectedValue{\mathbb E[}\Money{Y_i}\ExpectedValue{]}=\Money{a_i}+\Money{b_i}\TrialCount{n}\SuccessProb{p}$.\\This follows from $\sum q_k(p)=1$ and $\sum kq_k(p)=np$.')])
 s+=row([card('signs','plus',r'$b_i>0$: increasing expectation\\$p_i^*=-a_i/(b_in)$; $\mathbb E[Y_i](p_i^*)=0$.\\Positive: $(p_i^*,1]$; negative: $[0,p_i^*)$.'),card('signs','minus',r'$b_i<0$: decreasing expectation\\$p_i^*=-a_i/(b_in)$; $\mathbb E[Y_i](p_i^*)=0$.\\Positive: $[0,p_i^*)$; negative: $(p_i^*,1]$.')])
 s+=row([card('checks','checkplus',r'Draw this alternative\textquotesingle s own line from $(0,a_i)$ to $(1,a_i+b_in)$, with the zero line and exact root. Substitute all three.'),card('checks','checkminus',r'Draw this alternative\textquotesingle s own line from $(0,a_i)$ to $(1,a_i+b_in)$, with the zero line and exact root. Dividing by a negative slope reverses signs.')])
 s+=edge('fixed','initial')+edge('initial','line')+edge('line','plus')+edge('line','minus')+edge('plus','checkplus')+edge('minus','checkminus')+r'\end{PracticeMap}'+'\n'
 s+=r'These intervals apply to the activity\textquotesingle s interior roots (opposite-sign endpoint payoffs). Endpoint expectations are the certain endpoint payoffs. Horizontal axis: unitless $p$; vertical: average net profit in USD per period. No intersection between plans is needed. Expected money weights all outcomes; strict-loss probability counts only negative outcomes.'+'\n'
 return s

# Declare all map bodies in one portable document-specific support file.
out=families
for idx,d in enumerate(data):
 stem=d[0].capitalize()
 if idx<2:
  out+=wrapmacro('CFour'+stem+'DetailedModel',model(d,True))
  out+=wrapmacro('CFour'+stem+'DetailedExpectation',expectation(d,True))
 out+=wrapmacro('CFour'+stem+'Model',model(d))
 out+=wrapmacro('CFour'+stem+'Expectation',expectation(d))
out+=wrapmacro('CFourSymbolicModel',symbolic_model())+wrapmacro('CFourSymbolicExpectation',symbolic_expectation())
(dest/'G10_T2_L1_C4_practice_maps.tex').write_text(out,encoding='utf-8')
shutil.copyfile(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex',dest/'practice_procedure_diagrams_v2.tex')

# Insertion-only root integration; stable labels and navigation are unchanged.
original=(work/'before.tex').read_text(encoding='utf-8')
updated=original.replace(r'\begin{document}',r'''% BEGIN C4 DIAGRAM INSERTION
\input{G10_T2_L1_C4_practice_maps.tex}
% END C4 DIAGRAM INSERTION
\begin{document}''',1)
for idx,d in enumerate(data):
 key=d[0];stem=key.capitalize()
 for suffix,task in [('model','Model'),('decision','Expectation')]:
  anchor=rf'\label{{sol:c4-{key}-{suffix}}}'
  start=updated.index(anchor);end=updated.index(r'\secInicio',start)
  calls=[]
  if idx<2:calls.append('\\CFour'+stem+'Detailed'+task)
  calls.append('\\CFour'+stem+task)
  block='% BEGIN C4 DIAGRAM INSERTION\n'+'\n'.join(calls)+'\n% END C4 DIAGRAM INSERTION\n'
  updated=updated[:end]+block+updated[end:]
anchor=r'\textbf{Task 2 --- Individual expected values.}'
start=updated.index(r'\subsection{Reusable practice procedure}')
pos=updated.index(anchor,start)
updated=updated[:pos]+'% BEGIN C4 DIAGRAM INSERTION\n\\CFourSymbolicModel\n\\clearpage\n% END C4 DIAGRAM INSERTION\n'+updated[pos:]
pos=updated.index(r'\secInicio',start)
updated=updated[:pos]+'% BEGIN C4 DIAGRAM INSERTION\n\\CFourSymbolicExpectation\n% END C4 DIAGRAM INSERTION\n'+updated[pos:]
source.write_text(updated,encoding='utf-8')
assert re.sub(r'% BEGIN C4 DIAGRAM INSERTION\n.*?% END C4 DIAGRAM INSERTION\n','',updated,flags=re.S)==original
(work/'data.json').write_text(json.dumps([dict(key=d[0],n=d[1],p0=str(d[2]),count=d[3],period=d[4],plans=d[5],kind=d[6],lo=d[7],hi=d[8]) for d in data],indent=2))
print('Created 4 detailed, 2 symbolic and 16 compact maps; original source preserved by insertion.')
