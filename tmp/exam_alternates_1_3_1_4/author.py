from model import *
import re
ROOT=Path.cwd(); D=ROOT/'book/grade10/term_2/4-learning_evidences'; W=ROOT/'tmp/exam_alternates_1_3_1_4'
BASE_EXAM=(D/'G10_T2_L1_C1C2_exam_1.tex').read_text(encoding='utf8')
BASE_SOL=(D/'G10_T2_L1_C1C2_exam_solution_1.tex').read_text(encoding='utf8')
RUBRICS=re.findall(r'\\par\\smallskip\s*\\noindent\\begin\{minipage\}\{\\linewidth\}\\centering\s*\\textbf\{Proposed partial credit\.\}.*?\\end\{minipage\}\\par\\smallskip',BASE_SOL,re.S)
assert len(RUBRICS)==18
def num(x):
 x=F(x); return str(x.numerator) if x.denominator==1 else str(float(x)).rstrip('0').rstrip('.')
def fr(x):return str(F(x))
def mathfr(x):
 x=F(x);return str(x.numerator) if x.denominator==1 else rf'\frac{{{x.numerator}}}{{{x.denominator}}}'
def disp(x):
 from decimal import Decimal, ROUND_HALF_UP
 x=F(x);v=Decimal(x.numerator)/Decimal(x.denominator)
 d=v.quantize(Decimal('.0001'),rounding=ROUND_HALF_UP)
 p=(100*v).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
 return mathfr(x)+rf'\approx {d}\quad({p}\%)'
def listing(xs):return ', '.join(num(x) for x in xs[:-1])+' and '+num(xs[-1])
def support(xs):return r'\{'+','.join(num(x) for x in xs)+r'\}'
def table(head,rows,spec=None):
 spec=spec or '@{}'+'c'*len(head)+'@{}'
 return '\n'+r'\begin{center}\begin{tabular}{'+spec+'}'+r'\toprule'+'\n'+' & '.join(head)+r'\\\midrule'+'\n'+'\n'.join(' & '.join(row)+r'\\[4pt]' for row in rows)+'\n'+r'\bottomrule\end{tabular}\end{center}'+'\n'

META={
'1_3':dict(titles=['Energy-saving trial incentives','Sound-recording royalties','Digital design licence fees','Appliance recovery proceeds','Fragment conservation charges','Scrap-lot salvage payments'],
 quantities=['net trial income','total royalty payment','licence fee','recovery proceeds','conservation charge','final salvage payment'],
 cats3=['Personal preview','Classroom preview','Editorial web','Editorial print','Local commercial','Regional commercial','National commercial','Worldwide commercial'],
 cats4=['Abandonment','Free pickup','Parts resale','Metal resale','Dealer purchase','Direct resale','Resale voucher','Cash sale'],
 cats5=['No treatment','Dry storage','Surface cleaning','Salt removal','Consolidation','Reassembly','Full restoration']),
'1_4':dict(titles=['Archive licensing offers','Recovered-material sale payments','Soil testing charges','Field-research compensation','Fruit-lot procurement payments','Recovery-file commissions'],
 quantities=['net archive revenue','total sale payment','testing charge','participant compensation','procurement payment','final recovery commission'],
 cats3=['Low-carbon sand','High-carbon sand','Low-carbon silt','High-carbon silt','Low-carbon clay','High-carbon clay','Low-carbon peat','High-carbon peat'],
 cats4=['Observer','Orientation only','Short interview','Brief survey','Sample collection','Route monitoring','Meal voucher','Cash allowance'],
 cats5=['Spoiled','Contaminated','Processing grade','Juice grade','Standard grade','Premium grade','Export grade'])}

def narratives(idx,c,m):
 p=listing(c['p']);pa=listing(c['pa']);pb=listing(c['pb']);lo,hi=c['vals'][1:]; n0,nl,nh=c['inventory'];a,h,b,cap=c['lot'];b1,cc,d,f=c['rat'];v,w=c['v5'][1:]
 if idx=='1_3':
  q1=f"An energy contractor runs three independent energy-saving trials. Each trial either meets its target or fails to meet it, two mutually exclusive and exhaustive outcomes. The success probabilities for trials 1, 2 and 3 are {p}, respectively. Each successful trial earns {c['reward']} USD and each failed trial earns no money. A fixed inspection cost of {c['cost']} USD is then deducted once from the combined earnings. There are no other receipts or costs. Record the net income for the three trials."
  q2=f"A composer licences two sound recordings separately for one month. Their royalty payments are independent. Each recording has exactly three mutually exclusive possible outcomes: no payment, a {lo} USD payment, or a {hi} USD payment. For recording 1 these probabilities are {pa}, respectively. For recording 2 they are {pb}, respectively. Add both payments; there are no other adjustments. Record the total royalty payment, keeping recording 1 then recording 2 order."
  q3=f"A designer licences one digital design under exactly one of eight exhaustive, mutually exclusive licence categories: {', '.join(m['cats3'][:-1])} or {m['cats3'][-1]}. Their probabilities are {listing(c['p3'])}, respectively. The corresponding fixed fees are {listing(c['v3'])} USD, respectively. No other charges apply. Record the licence fee for this transaction."
  q4=f"An appliance recovery operator accepts one used appliance under exactly one of eight exhaustive, mutually exclusive disposal agreements: {', '.join(m['cats4'][:-1])} or {m['cats4'][-1]}. These eight named agreements are the distinct outcomes in the sample space. Their probabilities are {listing(c['p4'])}, respectively; do not assume equal likelihood. The corresponding proceeds are {listing(c['v4'])} USD, respectively. Count the resale voucher at its face value as proceeds. Each amount is fixed for its agreement, and no additional payments apply. Record the recovery proceeds for one appliance."
  q5=f"For one archaeological fragment, a conservation laboratory records exactly one of seven distinct, mutually exclusive and exhaustive treatment categories: "+'; '.join(f'{chr(65+i)} ({label.lower()})' for i,label in enumerate(m['cats5']))+f". These named outcomes form the sample space. Categories A and B cost 0 USD; C and D cost {v} USD; E, F and G cost {w} USD. Thus seven outcomes map to three possible conservation charges."
  q6=f"A recycling depot has {n0+nl+nh} physically distinct scrap lots: {n0} worth 0 USD each, {nl} worth {a} USD each and {nh} worth {h} USD each. Choose a subset of three lots uniformly without replacement, so every subset of three physically distinct lots has the same chance. Ignore selection order. First add the salvage values. Then add one processing incentive of {b} USD if the selected subset contains at least one {a} USD lot and at least one {h} USD lot; otherwise add no incentive. Finally, if this adjusted amount exceeds {cap} USD, the buyer pays only {cap} USD; otherwise the buyer pays the adjusted amount. No other payments or deductions apply. Record the final salvage payment."
 else:
  q1=f"A documentary archive makes three independent licensing offers. Each offer is either accepted or rejected, two mutually exclusive and exhaustive outcomes. The acceptance probabilities for offers 1, 2 and 3 are {p}, respectively. Each accepted offer earns {c['reward']} USD and each rejected offer earns no money. A fixed digitisation cost of {c['cost']} USD is then deducted once from the combined earnings. There are no other receipts or costs. Record the net revenue for the three offers."
  q2=f"A material recovery firm submits two recovered-material batches to separate quality inspections. The sale payments determined by the two inspections are independent. Each batch has exactly three mutually exclusive possible outcomes: no payment, a {lo} USD payment, or a {hi} USD payment. For batch 1 these probabilities are {pa}, respectively. For batch 2 they are {pb}, respectively. Add both payments; there are no other adjustments. Record the total sale payment, keeping batch 1 then batch 2 order."
  q3=f"A soil laboratory classifies one soil sample in exactly one of eight exhaustive, mutually exclusive mineral profiles: {', '.join(m['cats3'][:-1])} or {m['cats3'][-1]}. Their probabilities are {listing(c['p3'])}, respectively. The corresponding fixed testing charges are {listing(c['v3'])} USD, respectively. No other charges apply. Record the testing charge for this sample."
  q4=f"A field-research team classifies one participant in exactly one of eight exhaustive, mutually exclusive participation categories: {', '.join(m['cats4'][:-1])} or {m['cats4'][-1]}. These eight named categories are the distinct outcomes in the sample space. Their probabilities are {listing(c['p4'])}, respectively; do not assume equal likelihood. The corresponding compensation amounts are {listing(c['v4'])} USD, respectively. Count the meal voucher at its face value as compensation. Each amount is fixed for its category, and no additional payments apply. Record the compensation for one participant."
  q5=f"For one fruit lot, a packing house records exactly one of seven distinct, mutually exclusive and exhaustive quality grades: "+'; '.join(f'{chr(65+i)} ({label.lower()})' for i,label in enumerate(m['cats5']))+f". These named outcomes form the sample space. Grades A and B earn 0 USD procurement payment; C and D earn {v} USD; E, F and G earn {w} USD. Thus seven outcomes map to three possible procurement payments."
  q6=f"A recovery agency has {n0+nl+nh} physically distinct recovery files: {n0} yield 0 USD commission each, {nl} yield {a} USD each and {nh} yield {h} USD each. Choose a subset of three files uniformly without replacement, so every subset of three physically distinct files has the same chance. Ignore selection order. First add the commissions. Then add one mixed-case bonus of {b} USD if the selected subset contains at least one {a} USD file and at least one {h} USD file; otherwise add no bonus. Finally, if this adjusted amount exceeds {cap} USD, pay only {cap} USD; otherwise pay the adjusted amount. No other payments or deductions apply. Record the final recovery commission."
 q5+=f" B is {b1} times as likely as A; C is {cc} times as likely as A; D is {d} times as likely as B; E is as likely as B; F is {f} times as likely as E; G is as likely as F. There are no other payments or adjustments. Determine the outcome probabilities from these likelihood relationships and record the {m['quantities'][4]}."
 return [q1,q2,q3,q4,q5,q6]

GENERAL_C1=re.findall(r'\\item (.*?)\n',BASE_EXAM[BASE_EXAM.index(r'\textbf{C1 ---'):BASE_EXAM.index(r'\textbf{C2 ---')])
GENERAL_C2=re.findall(r'\\item (.*?)\n',BASE_EXAM[BASE_EXAM.index(r'\textbf{C2 ---'):BASE_EXAM.index(r'\SubsectionBox{Meal')])
GENERAL_C2=[p.replace('distinct-ticket','distinct-item') for p in GENERAL_C2]
assert len(GENERAL_C1)==len(GENERAL_C2)==2
def prompts(q,c,m,r):
 qty=m['quantities'][q-1]
 if q<=2:
  target=r[q]['support'][2 if q==1 else 4]
  return [*GENERAL_C1,f'Calculate and interpret the probability that the {qty} is exactly {num(target)} USD.']
 low,high=(c['v3'][4],c['v3'][6]) if q==3 else (c['v4'][2],c['v4'][4]) if q==4 else c['v5'][1:] if q==5 else (c['lot'][1],2*c['lot'][1])
 return [*GENERAL_C2,f'Calculate and interpret (i) the probability that the {qty} is less than {low} USD and (ii) the probability that it is at least {high} USD.']

def pmf_table(q,out,labels):
 rows=[]
 for x,p in zip(out['support'],out['pm']):
  group=[row for row in out['rows'] if row['x']==x]
  names=', '.join(labels[out['rows'].index(row)] for row in group)
  operands='+'.join(fr(row['p']) for row in group)
  rows.append([names,'$'+num(x)+'$',r'$\begin{aligned}[t]p_X('+num(x)+')&='+operands+r'\\&='+disp(p)+r'\end{aligned}$'])
 return table(['Complete outcomes','$x$ (USD)','$p_X(x)$'],rows,r'@{}p{.30\linewidth}c p{.55\linewidth}@{}')
def graph(out,kind,combined=False):
 xs=out['support'];ps=out['pm'];cs=out.get('cdf');lo=num(xs[0]-2);hi=num(xs[-1]+2);ticks=','.join(num(x) for x in xs)
 def plots(which):
  if which=='pmf':
   return '\n'.join(r'\keyMass{'+num(x)+'}{'+fr(p)+'}' for x,p in zip(xs,ps)) if combined else '\n'.join(r'\draw[fill=keyMassFill,draw=keyMassColor] (axis cs:'+num(x-F(1,5))+',0) rectangle (axis cs:'+num(x+F(1,5))+','+fr(p)+');' for x,p in zip(xs,ps))
  lines=[r'\addplot[keyStep,<-] coordinates {('+lo+',0)('+num(xs[0])+',0)};']
  for x,y,h in zip(xs[:-1],xs[1:],cs[:-1]):lines.append(r'\addplot[keyStep] coordinates {('+num(x)+','+fr(h)+')('+num(y)+','+fr(h)+')};')
  lines.append(r'\addplot[keyStep,->] coordinates {('+num(xs[-1])+',1)('+hi+',1)};')
  for style,heights in [('keyExcluded',[F(0)]+cs[:-1]),('keyIncluded',cs)]:lines.append(r'\addplot['+style+'] coordinates {'+''.join('('+num(x)+','+fr(h)+')' for x,h in zip(xs,heights))+'};')
  return '\n'.join(lines)
 if combined:
  outtext=r'\begin{center}\begin{minipage}{\linewidth}\centering\begin{tikzpicture}'+'\n'+r'\pgfplotsset{keySupport/.style={xmin='+lo+',xmax='+hi+',xtick={'+ticks+r'},xlabel={$x$ (USD)},xticklabel style={rotate=45,anchor=north east,font=\footnotesize}}}'+'\n'
  outtext+=r'\begin{axis}[keyCombined,keySupport,name=keyTop,anchor=south west,ylabel={$F_X(x)$}]'+'\n'
  outtext+='\n'.join(r'\keyPhantom{'+num(x)+'}{'+fr(p)+'}{'+fr(h)+'}' for x,p,h in zip(xs,ps,[F(0)]+cs[:-1]))+'\n'+plots('cdf')+'\n'+r'\end{axis}'+'\n'
  outtext+=r'\begin{axis}[keyCombined,keySupport,at={(keyTop.south west)},anchor=north west,yshift=-1.35cm,ylabel={$p_X(x)$}]'+'\n'+plots('pmf')+'\n'+r'\end{axis}'+'\n'
  outtext+='\n'.join(r'\keyCorrespondence{'+num(x)+'}' for x in xs)+r'\end{tikzpicture}\end{minipage}\end{center}\keyConnectionReading'+'\n'
  return outtext
 return r'\begin{center}\begin{tikzpicture}\begin{axis}[keyaxis,width=.86\linewidth,height='+('7' if kind=='cdf' else '5')+'cm,xmin='+lo+',xmax='+hi+',ymin='+('-.07' if kind=='cdf' else '0')+',ymax='+('1.1' if kind=='cdf' else '.65')+',xtick={'+ticks+r'},xticklabel style={rotate=45,anchor=north east},ylabel={$'+('F_X(x)' if kind=='cdf' else 'p_X(x)')+r'$}]'+'\n'+plots(kind)+'\n'+r'\end{axis}\end{tikzpicture}\end{center}'+'\n'
def cdf_table(out):
 xs=out['support'];pm=out['pm'];cs=out['cdf'];rows=[['$x<'+num(xs[0])+'$','No included values','$0$']]
 for i,(x,h) in enumerate(zip(xs,cs)):
  interval=num(x)+r'\leq x'+('<'+num(xs[i+1]) if i<len(xs)-1 else '')
  sums=[fr(p) for p in pm[:i+1]]
  lines=['+'.join(sums[j:j+4]) for j in range(0,len(sums),4)]
  working=r'\begin{aligned}[t]&'+r'\\&{}+'.join(lines)+r'\end{aligned}'
  rows.append(['$'+interval+'$','$'+working+'$','$'+mathfr(h)+'$'])
 return table(['Cutoff interval (USD)','Cumulative calculation','$F_X(x)$'],rows)

def page(q,text='continued'):return '\n'+r'\clearpage\textbf{Question '+str(q)+' --- '+text+r'}\quad\hyperref[sec:q'+str(q)+r']{Original description}'+'\n'
def task(q,t,points,prompt):return '\n'+r'\Needspace{8\baselineskip}\subsection*{Task '+str(t)+' ('+'abc'[t-1]+r') --- question and worked solution (proposed allocation) \score{'+num(points)+r'}}\label{sol:q'+str(q)+'t'+str(t)+'}\n'+r'\noindent\textbf{\boldmath '+prompt+r'}\par\nopagebreak'+'\n'
def back(q):return '\n'+r'\par\vspace{3mm}\secInicio[][sec:q'+str(q)+']\n'
def rubric(q,t,c):
 rub=RUBRICS[(q-1)*3+t-1]
 if t==3 and q<=2:
  target=2*c['reward']-c['cost'] if q==1 else sum(c['vals'][1:])
  rub=re.sub(r'X=\d+',f'X={target}',rub)
 return '\n'+rub+'\n'
SCORING_NOTE=r'\textbf{Scoring note.} These explanatory positivity and normalization checks carry no separate points; omitting them does not reduce the task score.'
PMF_CHECK=r'\textbf{PMF checks.} All masses are positive; the displayed grouped masses sum to 1. Set $p_X(x)=0$ outside the support. Gaps carry no mass.'
CDF_CHECK=r'\textbf{CDF checks.} The intervals cover every real cutoff, with all heights in $[0,1]$. The cumulative heights never decrease. Each step includes its left endpoint and excludes its right endpoint, so the CDF is right-continuous. Both tails extend with limits 0 and 1. At every supported value, $F_X(x)-F_X(x^-)=p_X(x)$; subtracting consecutive displayed heights recovers every displayed PMF mass. Unsupported cutoffs have zero jump.'

def solution(idx,c,r,m,narr):
 prefix=BASE_SOL[:BASE_SOL.index(r'\sectionScored{Meal')]
 prefix=prefix.replace('% Alternate 1, derived directly from the original exam-solution pair.',f'% Version {idx}; derived directly from explicitly designated exam_1 / exam_solution_1.')
 prefix=prefix.replace('Grade 10 --- Term 2 --- C1 and C2}',f'Grade 10 --- Term 2 --- C1 and C2 --- Version {idx.replace("_",r"\_")}'+'}')
 blocks=[prefix]
 for q in range(1,7):
  out=r[q];qty=m['quantities'][q-1];ps=prompts(q,c,m,r);pts=[1,1,1] if q<=2 else [.5,1,.5] if q<=4 else [1,2,1] if q==5 else [1.5,3,1.5]
  labels=['$'+row['label']+'$' for row in out['rows']]
  blocks+=[r'\clearpage' if q>1 else '',r'\sectionScored{'+m['titles'][q-1]+'}{'+('C1' if q<=2 else 'C2')+r'-\sml{'+num(sum(pts))+'}}{sec:q'+str(q)+'}',narr[q-1],task(q,1,pts[0],ps[0])]
  intro=f'Let $X$ be the {qty}, in USD. '
  if q==1:
   intro+=f"Let $N$ count successful trials." if idx=='1_3' else 'Let $N$ count accepted offers.'
   intro+=rf' Then $X={c["reward"]}N-{c["cost"]}$ and $N\in\{{0,1,2,3\}}$.'
   intro+='\n'+r'\['+r'\begin{aligned}'+'\\'.join(f'X({n})&={c["reward"]}({n})-{c["cost"]}={num(out["support"][n])}' for n in range(4))+r'\end{aligned}\]'+'\n'
   blocks+=[intro,'Therefore $S_X='+support(out['support'])+r'$ USD. A negative value means the fixed cost exceeds earnings.',rubric(q,1,c),back(q),page(q,'Task 2'),task(q,2,pts[1],ps[1])]
   blocks+=['Write $S$ for success and $F$ for failure (acceptance and rejection in the archive context). Each triple follows the stated 1, 2, 3 order. Independence permits multiplication of three probabilities. There are $2^3=8$ complete ordered outcomes.']
   blocks+=[r'\['+r'\begin{aligned}'+r'\\'.join(f'P(F_{i+1})&=1-{num(p)}={num(1-p)}' for i,p in enumerate(c['p']))+r'\end{aligned}\]']
   rows=[]
   for row in out['rows']:
    factors=[num(p if v else 1-p) for p,v in zip(c['p'],row['bits'])]
    rows.append(['$'+row['label']+'$','$'+r'\cdot'.join(factors)+'$','$'+disp(row['p'])+'$','$'+num(row['x'])+'$'])
   blocks+=[table(['Ordered outcome','Probability calculation','Exact probability','$X$ (USD)'],rows),back(q),page(q,'Task 2 continued: grouped PMF'),pmf_table(q,out,labels),PMF_CHECK,SCORING_NOTE,rubric(q,2,c),back(q),task(q,3,pts[2],ps[2])]
  elif q==2:
   intro+='Add the two independent payments. Each belongs to $'+support(c['vals'])+r'$ USD. The nine ordered sums are:'
   sums=[['$'+row['label']+'$','$'+ '+'.join(str(c['vals'][i]) for i in row['indices'])+'='+num(row['x'])+'$'] for row in out['rows']]
   blocks+=[intro,table(['Ordered payment pair (USD)','Sum (USD)'],sums),'Repeated sums appear once: $S_X='+support(out['support'])+'$ USD.',rubric(q,1,c),back(q),page(q,'Task 2'),task(q,2,pts[1],ps[1]),'There are $3^2=9$ ordered outcomes. Multiply the two marginal probabilities for each pair; the outcomes are not equally likely.']
   rows=[[label,'$'+num(c['pa'][row['indices'][0]])+r'\cdot'+num(c['pb'][row['indices'][1]])+'$','$'+disp(row['p'])+'$','$'+num(row['x'])+'$'] for label,row in zip(labels,out['rows'])]
   blocks+=[table(['Ordered pair (USD)','Probability calculation','Exact probability','$X$ (USD)'],rows),back(q),page(q,'Task 2 continued: grouped PMF'),pmf_table(q,out,labels),PMF_CHECK,SCORING_NOTE,rubric(q,2,c),back(q),task(q,3,pts[2],ps[2])]
  else:
   blocks+=[intro]
   if q in [3,4]:
    labels=m[f'cats{q}']
    blocks+=['The eight named categories are mutually exclusive. Their monetary mapping is:',table(['Category','Given probability','$X$ (USD)'],[[label,'$'+num(row['p'])+'='+mathfr(row['p'])+'$','$'+num(row['x'])+'$'] for label,row in zip(labels,out['rows'])])]
   elif q==5:
    b,cc,d,f=c['rat'];coeff=[1,b,cc,b*d,b,b*f,b*f];total=sum(coeff)
    blocks+=['The sample space is $'+r'\Omega=\{A,B,C,D,E,F,G\}'+r'$. Set $a=P(A)$, an outcome probability, rather than the grouped zero-value mass.',r'\begin{align*}P(A)&=a,&P(B)&='+str(b)+r'a,&P(C)&='+str(cc)+r'a,\\P(D)&='+str(d)+r'P(B)='+str(coeff[3])+r'a,&P(E)&=P(B)='+str(b)+r'a,\\P(F)&='+str(f)+r'P(E)='+str(coeff[5])+r'a,&P(G)&=P(F)='+str(coeff[6])+r'a.\end{align*}',r'Normalize all seven outcomes: \['+'+'.join(str(v)+'a' if v!=1 else 'a' for v in coeff)+'=1,'+rf'\quad {total}a=1,\quad a=\frac1{{{total}}}.\]']
    rows=[[chr(65+i)+': '+label,'$'+str(coeff[i])+'a='+mathfr(row['p'])+'$','$'+num(row['x'])+'$'] for i,(label,row) in enumerate(zip(m['cats5'],out['rows']))]
    blocks+=[table(['Named outcome','Probability','$X$ (USD)'],rows)]
   else:
    n0,nl,nh=c['inventory'];lo,hi,bonus,cap=c['lot'];den=int(out['den'])
    blocks+=[f'Label the physically distinct items $Z_1,\\ldots,Z_{{{n0}}}$, $L_1,\\ldots,L_{{{nl}}}$ and $H_1,H_2$, worth 0, {lo} and {hi} USD. There are $\\binom{{{out["nt"]}}}3={den}$ equally likely unordered subsets, each with probability $1/{den}$.',rf'A composition $(a,b,c)$ counts zero-, low- and high-value items. It satisfies $a+b+c=3$, $0\leq a\leq {n0}$, $0\leq b\leq {nl}$ and $0\leq c\leq2$. Its count is $N(a,b,c)=\binom{{{n0}}}a\binom{{{nl}}}b\binom2c$ and its probability is $N(a,b,c)/{den}$. Put $I=1$ when $b\geq1$ and $c\geq1$, and 0 otherwise. Calculate $Y={lo}b+{hi}c+{bonus}I$, then $X=\min\{{Y,{cap}\}}$.']
    rows=[]
    for row in out['rows']:
     count=''.join(r'\binom{'+str(n)+'}{'+str(k)+'}' for n,k in zip(c['inventory'],row['composition']))+'='+num(row['count'])
     rows.append(['$'+row['label']+'$','$'+count+'$','$'+fr(row['p'])+'$','$'+num(row['face'])+'$','$'+str(row['bonus'])+'$','$'+num(row['adjusted'])+'$','$'+num(row['x'])+'$'])
    blocks+=[table(['$(a,b,c)$','Subset count','Probability','Face sum','Bonus','$Y$','$X$'],rows),f'All monetary columns are USD. The nine composition counts sum to $'+ '+'.join(num(row['count']) for row in out['rows'])+'='+str(den)+r'$. Compositions are not equally likely.',f'Below the cap, $(1,1,1)$ and $(1,0,2)$ both pay {2*hi} USD: ${lo}+{hi}+{bonus}={2*hi}$ and $2({hi})={2*hi}$. The two higher adjusted amounts, '+num(out['rows'][6]['adjusted'])+' and '+num(out['rows'][8]['adjusted'])+f' USD, both pay the cap of {cap} USD. All other compositions have distinct final values.']
   blocks+=['Thus $S_X='+support(out['support'])+'$ USD.',back(q),page(q,'Task 1 continued: grouped PMF and graph'),pmf_table(q,out,labels),graph(out,'pmf'),PMF_CHECK,SCORING_NOTE]
   if q==5:
    b,cc,d,f=c['rat'];co=[1,b,cc,b*d,b,b*f,b*f]
    blocks+=['Relationship checks on the common-denominator numerators: $'+f'{b}={b}(1),\ {cc}={cc}(1),\ {co[3]}={d}({b}),\ {b}={b},\ {co[5]}={f}({b}),\ {co[6]}={co[5]}'+r'$. All six relationships are satisfied.']
   blocks+=[rubric(q,1,c),back(q),page(q),task(q,2,pts[1],ps[1]),r'For $F_X(x)=P(X\leq x)$, add the masses in increasing monetary order. The complete table includes both tails.',cdf_table(out),graph(out,'cdf'),page(q,'Task 2 continued: comparison'),graph(out,'cdf',combined=True),CDF_CHECK,rubric(q,2,c),back(q),page(q),task(q,3,pts[2],ps[2])]
  if q<=2:
   target=out['support'][2 if q==1 else 4];group=[row for row in out['rows'] if row['x']==target]
   blocks+=[r'\[P(X='+num(target)+')=p_X('+num(target)+')='+ '+'.join(fr(row['p']) for row in group)+'='+disp(out['events'][0])+r'.\]',f'The {qty} is exactly {num(target)} USD with probability $'+mathfr(out['events'][0])+'$. This occurs for '+', '.join('$'+row['label']+'$' for row in group)+'.']
  else:
   low,hi=(c['v3'][4],c['v3'][6]) if q==3 else (c['v4'][2],c['v4'][4]) if q==4 else c['v5'][1:] if q==5 else (c['lot'][1],2*c['lot'][1])
   blocks+=[r'\textbf{Allocation:} (i) '+num(pts[2]/2)+' points; (ii) '+num(pts[2]/2)+' points.']
   for j,(sign,threshold) in enumerate([('<',low),(r'\geq',hi)]):
    masses=[p for x,p in zip(out['support'],out['pm']) if (x<threshold if j==0 else x>=threshold)];values=[x for x in out['support'] if (x<threshold if j==0 else x>=threshold)]
    blocks+=[r'\textbf{('+('i' if j==0 else 'ii')+')} Include only $'+','.join(num(x) for x in values)+r'$ USD; '+('exclude' if j==0 else 'include')+f' the boundary mass at {threshold} USD.',r'\[\begin{aligned}P(X'+sign+str(threshold)+')&='+ '+'.join('p_X('+num(x)+')' for x in values)+r'\\&='+ '+'.join(fr(p) for p in masses)+r'\\&='+disp(out['events'][j])+r'.\end{aligned}\]',f'The {qty} is '+('below' if j==0 else 'at least')+f' {threshold} USD with probability $'+mathfr(out['events'][j])+'$.']
  blocks+=[rubric(q,3,c),back(q),r'\textbf{Question total: '+ '+'.join(num(p) for p in pts)+'='+num(sum(pts))+' points for '+('C1' if q<=2 else 'C2')+'.}']
 blocks+=[r'\textbf{Scoring reconciliation.} C1 gives $3+3=6$ points; C2 gives $2+2+4+6=14$ points. The overall total is $6+14=20$. Each criterion has its independent 4-point passing threshold; points cannot transfer between criteria.',r'\end{document}']
 return '\n\n'.join(blocks)

def exam_from_verified_solution(idx,sol,c,r,m,narr):
 # Student text is extracted from the completed solution, never from another alternate.
 extracted=re.findall(r'\\sectionScored\{([^{}]+)\}\{.*?\}\{sec:q\d\}\s*(.*?)\s*\\Needspace',sol,re.S)
 assert len(extracted)==6
 s=BASE_EXAM.replace('% Alternate 1, derived from the verified alternate worked solution.',f'% Version {idx}, derived from its completed and mathematically verified solution.')
 for q,((title,statement),new_statement) in enumerate(zip(extracted,narr),1):
  assert statement==new_statement
  old_titles=['Meal reservation contribution','Two distributor promotional credits','Produce crate delivery fees','Equipment protection payouts','Travel platform account credits','Library fundraiser prize tickets']
  s=s.replace('\\SubsectionBox{'+old_titles[q-1]+'\\score', '\\SubsectionBox{'+title+'\\score',1)
  pattern=r'(\\QuestionLabel\{q:'+str(q)+r'\}\s*)(.*?)(\n\nComplete general tasks)'
  s,n=re.subn(pattern,lambda a:a[1]+statement+a[3],s,count=1,flags=re.S);assert n==1
  ps=prompts(q,c,m,r);old_block=re.search(r'\\QuestionLabel\{q:'+str(q)+r'\}.*?\\end\{minipage\}',s,re.S).group()
  new_block=re.sub(r'(\\item \\sscore\{\\sml\{[^}]+\}\} )(Calculate and interpret .*?\.)(\n)',lambda a:a[1]+ps[2]+a[3],old_block,count=1)
  s=s.replace(old_block,new_block)
 # Update question-dependent response labels and uniform graph ranges only.
 lo,hi,bonus,cap=c['lot']
 s=s.replace('Counts (0,6,14)',f'Counts (0,{lo},{hi})')
 s=s.replace(r'\DistributionBlock{3}{4}{5}{30}',r'\DistributionBlock{3}{4}{5}{40}')
 s=s.replace(r'\DistributionBlock{4}{4}{5}{45}',r'\DistributionBlock{4}{4}{5}{45}')
 s=s.replace(r'\DistributionBlock{5}{3}{4}{30}',r'\DistributionBlock{5}{3}{4}{30}')
 s=s.replace(r'\DistributionBlock{6}{7}{8}{40}',r'\DistributionBlock{6}{7}{8}{'+str(50 if cap>40 else 45)+'}')
 return s

if __name__=='__main__':
 # Complete every solution first, then final rubric insertion (allocations inherited from base).
 solutions={};drafts={}
 for idx,(c,r,steps) in NEW.items():
  m=META[idx];narr=narratives(idx,c,m)
  draft=solution(idx,c,r,m,narr)
  (W/f'solution_{idx}_worked_before_rubrics.tex').write_text(re.sub(r'\\par\\smallskip\s*\\noindent\\begin\{minipage\}\{\\linewidth\}\\centering\s*\\textbf\{Proposed partial credit\.\}.*?\\end\{minipage\}\\par\\smallskip','',draft,flags=re.S),encoding='utf8')
  solutions[idx]=(draft,c,r,m,narr)
 # No source files are written until all worked solutions exist and the model checks pass.
 for idx,(sol,c,r,m,narr) in solutions.items():
  assert sol.count('Proposed partial credit.')==18
  exam=exam_from_verified_solution(idx,sol,c,r,m,narr)
  drafts[f'G10_T2_L1_C1C2_exam_solution_{idx}.tex']=sol
  drafts[f'G10_T2_L1_C1C2_exam_{idx}.tex']=exam
 for name in drafts:
  assert not list(D.rglob(Path(name).stem+'.*')),name
 for name,content in drafts.items():
  with (D/name).open('x',encoding='utf8',newline='\n') as fh:fh.write(content)
  print(name,len(content))
