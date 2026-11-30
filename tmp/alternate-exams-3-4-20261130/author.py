from workflow import *

def sub(template, **kw):
    for k,v in kw.items(): template=template.replace('<<'+k+'>>',str(v))
    assert not re.search(r'<<\w+>>',template),template
    return template

def ht(role,value): return '\\'+role+'{'+str(value)+'}'
def table(spec,headers,rows, macro='keytable'):
    return '\\'+macro+'{'+spec+'}{\n'+headers+r'\\\midrule'+'\n'+'\n'.join(' & '.join(map(str,row))+r'\\' for row in rows)+'}\n'

def ref_update(s):
    # Original reference rows remain; two new rounded normal constants are needed.
    s=s.replace('95\\%&1.960\\\\','95\\%&1.960\\\\\n96\\%&2.054\\\\')
    s=s.replace('98\\%&2.326\\\\','97\\%&2.170\\\\\n98\\%&2.326\\\\')
    return s

def narrative(v,q):
    d=DATA[v][q-1];c=CONTEXT[v][q-1];r=calc(d)
    levels=' and '.join(fmt(x)+r'\%' for x in d['levels'])
    description=sub(r'''<<intro>> In this hypothetical fixed register, the population consists of all <<N>> <<scope>>. For each <<singular>>, record its <<measure>> in thousand COP. A separate yes-or-no condition records whether <<yes>>.

The initial independent random sample contains <<n>> <<unit>>. Its mean <<measure>> is <<a>> thousand COP, its sample standard deviation is <<sa>> thousand COP, and <<ka>> <<unit>> meet the binary condition. A second independent random sample from exactly the same population and period also contains <<n>> <<unit>>. Its mean <<measure>> is <<b>> thousand COP, its sample standard deviation is <<sb>> thousand COP, and <<kb>> <<unit>> meet the binary condition.

A certified spread-only population report makes the population standard deviation of <<measure>> known as <<sigma>> thousand COP; it does not disclose the population mean. The two sample standard deviations remain separate descriptive quantities. The initial study estimates the initially unknown mean at <<levels>> confidence.

Assume the measurement distribution is sufficiently regular, without dominant outliers, for a normal approximation to sample means of this size. Each study draws a simple random sample without replacement from the full fixed register. Samples are selected independently across studies; overlap between different samples is permitted. Each study selects only <<frac>>\% of the population, so dependence within a draw and the finite-population correction are negligible.

''', intro=c['intro'],N=f"{int(d['N']):,}",scope=c['scope'],singular=c['singular'],measure=c['measure'],yes=c['yes'],n=fmt(d['n']),unit=c['unit'],a=fmt(d['a']),b=fmt(d['b']),sa=fmt(d['sa']),sb=fmt(d['sb']),ka=fmt(d['ka']),kb=fmt(d['kb']),sigma=fmt(d['sigma']),levels=levels,frac=fmt(r['frac']))
    if q==2:
        low,high=map(fmt,d['levels'])
        description+=sub(r'''<<total>> subsequent independent studies, separate from the two samples above, each select <<n>> <<unit>> and use the same known population standard deviation and both confidence procedures. Each study builds both intervals around its own sample mean. The <<high>>\% interval is wider and contains that study's <<low>>\% interval. A later comprehensive investigation of the entire same population establishes its mean <<measure>> as <<mu>> thousand COP; the repeated samples do not establish it. The table records mutually exclusive retrospective coverage categories for these same <<total>> studies.

''',total=fmt(sum(d['counts'])),n=fmt(d['n']),unit=c['unit'],high=high,low=low,measure=c['measure'],mu=fmt(d['mu']))
        description+=table('Kr',r'\textbf{Intervals covering the later established mean}&\textbf{Studies}',[
            ['Both confidence levels',fmt(d['counts'][0])],['Only the '+high+r'\% level',fmt(d['counts'][1])],['Neither confidence level',fmt(d['counts'][2])]],'examtable')
    else:
        total=len(d['centers']);level=fmt(d['levels'][0])
        description+=sub(r'''<<totalword>> subsequent independent studies each use <<n>> <<unit>>, the same known population standard deviation and the same <<level>>\% normal confidence procedure. These are additional studies, separate from both samples above. A later comprehensive investigation of the entire same population establishes its mean <<measure>> as <<mu>> thousand COP. Repeated samples do not establish this value. The following subsequent intervals allow retrospective assessment; all endpoints are in thousand COP.

''',totalword='Ten' if total==10 else 'Five',n=fmt(d['n']),unit=c['unit'],level=level,measure=c['measure'],mu=fmt(d['mu']))
        intervals=r['levels'][0]['intervals']
        if q==1:
            spec=r'@{}>{\hsize=1.3\hsize}K@{\hspace{2pt}}>{\hsize=.85\hsize}K@{\hspace{2pt}}>{\hsize=.85\hsize}K@{}'
            pieces=[]
            for start in (0,5):
                pieces.append(r'\begin{minipage}[t]{.49\linewidth}'+'\n'+table(spec,r'\textbf{Study \#}&\textbf{L}&\textbf{U}',[[i+1,fmt(intervals[i][0]),fmt(intervals[i][1])] for i in range(start,start+5)],'examtable')+r'\end{minipage}')
            description+=r'\par\noindent\begin{minipage}{\linewidth}'+'\n'+r'\hfill'.join(pieces)+'\n'+r'\end{minipage}\par'+'\n'
        else:
            description+=table('KKK',r'\textbf{Subsequent study}&\textbf{Lower endpoint}&\textbf{Upper endpoint}',[[i+1,fmt(l),fmt(u)] for i,(l,u) in enumerate(intervals)],'examtable')
    return description

def question_blocks(v):
    blocks=[]
    for q in (1,2): blocks.append(narrative(v,q)+'\n'+r'Complete all five \textbf{General tasks for every problem} above.'+'\n')
    # Preserve the student's construction prompt verbatim from ORIGINAL exam.
    q3=source_exam.split('\\QuestionLabel{q:3}',1)[1].split('\\end{multicols}',1)[0].strip()
    blocks.append(q3+'\n')
    return blocks

TASKS=['c1a','c1b','c2a','c2b','c2c']
TASK_NAMES=['C1 Task 1','C1 Task 2','C2 Task 1','C2 Task 2','C2 Task 3']
TASK_MACROS=['cOneA','cOneB','cTwoA','cTwoB','cTwoC']
MARKS=[[2,2,1,2,1],[2,2,1,2,1],[3,3,2,2,2]]

def worked(v,q,k):
    d=DATA[v][q-1];c=CONTEXT[v][q-1];r=calc(d)
    F={a:fmt(d[a]) for a in ('N','n','a','b','sa','sb','ka','kb','sigma','mu')}
    if k==0:
        s=table(r'p{.12\linewidth}p{.24\linewidth}K',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Meaning in context}',[
          [r'$\Pop{\mathcal P,N}$','Population and size',ht('Pop',f"{int(d['N']):,}")+' '+c['scope']+'.'],
          [r'$\CtwoMean{\mu}$',ht('CtwoMean','Population mean'),'Mean '+c['measure']+'; initially unknown, later '+ht('CtwoMean',F['mu'])+' thousand COP.'],
          [r'$\CtwoSD{\sigma}$',ht('CtwoSD','Population SD'),ht('CtwoSD',F['sigma'])+' thousand COP; known population spread of '+c['measure']+'.'],
          [r'$\PP{p}$',ht('PP','Population proportion'),'Share of all eligible '+c['unit']+' with '+c['condition']+'; unknown.']])
        s+=table(r'p{.16\linewidth}p{.23\linewidth}KK',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Initial sample A}&\textbf{Second sample B}',[
          [r'$\Sam{X_A,X_B;n_A,n_B}$','Samples and sizes',ht('Sam',F['n'])+' randomly selected '+c['unit'],ht('Sam',F['n'])+' independently selected '+c['unit']],
          [r'$\CtwoPoint{\bar x_A,\bar x_B}$',ht('CtwoPoint','Sample mean'),ht('CtwoPoint',F['a'])+' thousand COP',ht('CtwoPoint',F['b'])+' thousand COP'],
          [r'$\SSD{s_A,s_B}$',ht('SSD','Sample SD'),ht('SSD',F['sa'])+' thousand COP',ht('SSD',F['sb'])+' thousand COP'],
          [r'$\Sam{k_A,k_B}$','Condition count',ht('Sam',F['ka'])+' '+c['unit'],ht('Sam',F['kb'])+' '+c['unit']],
          [r'$\SP{\hat p_A,\hat p_B}$',ht('SP','Sample proportion'),f"${F['ka']}/{F['n']}="+ht('SP',fmt(r['pa']))+'='+fmt(r['pa']*100)+r'\%$',f"${F['kb']}/{F['n']}="+ht('SP',fmt(r['pb']))+'='+fmt(r['pb']*100)+r'\%$']])
        s+='The samples refer to the same fixed population, place and period stated above. The mean/SD/proportion pairings are $(\\mu,\\bar x)$, $(\\sigma,s)$ and $(p,\\hat p)$. The unitless sample proportions estimate the unknown population share with '+c['condition']+'. Known population SD does not make either sample SD equal to it. The later investigation establishes the same fixed mean; it does not establish $p$.\n'
        return s
    if k==1:
        s=table('KKK',r'\textbf{Second minus initial}&\textbf{Calculation}&\textbf{Interpretation}',[
          [ht('CtwoPoint','Mean'),f"${F['b']}-{F['a']}={signed(r['dm'])}$ thousand COP",'Second sample mean is '+('higher.' if r['dm']>0 else 'lower.')],
          [ht('SSD','Sample SD'),f"${F['sb']}-{F['sa']}={signed(r['ds'])}$ thousand COP",'Second sample has greater numerical spread.'],
          [ht('SP','Proportion'),f"${fmt(r['pb']*100)}\\%-{fmt(r['pa']*100)}\\%={signed(r['dp'])}$ percentage points",'Second sample has a larger condition share.']])
        s+=f"Both sample sizes remain {F['n']}; the selected units and descriptive statistics differ. Population membership, size, place, period, measurement and binary-condition definitions remain fixed. Therefore $\\mu$, $\\sigma$ and $p$ remain fixed, whether known or unknown. Random sampling variation can produce these differences; they do not establish a temporal change in population parameters. Learning the value of $\\mu$ later changes our knowledge, not the population mean itself.\n"
        return s
    if k==2:
        rows=[
          [r'\multicolumn{3}{l}{\textbf{Population parameters}}'],
          [r'$\CtwoMean{\mu}$',ht('CtwoMean','Population mean'),'Initially unknown mean '+c['measure']+'.'],
          [r'$\CtwoMean{\mu_{\mathrm{known}}}$','Later established mean',ht('CtwoMean',F['mu'])+' thousand COP; same fixed parameter, unavailable for initial estimation.'],
          [r'$\CtwoSD{\sigma}$',ht('CtwoSD','Population SD'),ht('CtwoSD',F['sigma'])+' thousand COP; known population spread.'],
          [r'\multicolumn{3}{l}{\textbf{Sample statistics}}'],
          [r'$\CtwoPoint{\bar x}$',ht('CtwoPoint','Initial sample mean'),ht('CtwoPoint',F['a'])+' thousand COP; point estimate.'],
          [r'$\CtwoSize{n}$','Initial sample size',ht('CtwoSize',F['n'])+' '+c['unit']+'.'],
          [r'$\CtwoSE{\mathrm{SE}}$',ht('CtwoSE','Standard error'),sub(r'$\sigma/\sqrt n=<<sigma>>/\sqrt{<<n>>}=<<se>>$ thousand COP; spread of sample means.',sigma=F['sigma'],n=F['n'],se=ht('CtwoSE',fmt(r['se'])))],
          [r'\multicolumn{3}{l}{\textbf{Procedure settings}}']]
        for x in r['levels']:
            rows += [[r'$\CtwoConfidence{C}$','Confidence',ht('CtwoConfidence',fmt(x['c'])+r'\%')+': $'+fmt(x['c']/100)+'$.'],
              [r'$\CtwoSignificance{\alpha}$','Significance',f"$1-{fmt(x['c']/100)}={fmt(x['alpha'])}$."],
              [r'$\CtwoSignificance{\alpha/2}$','Each tail area',f"${fmt(x['alpha'])}/2={fmt(x['tail'])}$."],
              [r'$\CtwoCritical{z_{1-\alpha/2}}$','Positive critical value','$'+ht('CtwoCritical',format(x['z'],'.3f'))+'$ from the supplied normal reference.']]
        s=table(r'p{.13\linewidth}p{.24\linewidth}K',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Value and meaning in context}',rows)
        s+=sub(r'Use initial sample A only for estimation and known $\sigma=<<sigma>>$, rather than $s_A=<<sa>>$ or $s_B=<<sb>>$. The comparison sample describes variation; the later population mean is reserved for retrospective coverage. Independent random studies, the stated regularity and the negligible sampling fraction (<<frac>>\%) support the normal approximation. The SE is placed with sample statistics as instructed; it uses known population spread, not either sample SD.\n',sigma=F['sigma'],sa=F['sa'],sb=F['sb'],frac=fmt(r['frac']))
        return s.replace('\\n','\n')
    if k==3:
        s='The shared point estimate is $\\bar x='+ht('CtwoPoint',F['a'])+'$ thousand COP, the initial average '+c['measure']+'.\n'
        for level_index,x in enumerate(r['levels']):
            if q==2 and level_index==1:s+='\\clearpage\n'
            s+=r'\Needspace{20\baselineskip}'+'\n'+r'\textbf{'+fmt(x['c'])+r'\% confidence}'+'\n'
            s+=table(r'p{.10\linewidth}p{.17\linewidth}p{.32\linewidth}K',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Calculation}&\textbf{Result and meaning in context}',[
              [r'$\CtwoPoint{\bar x}$',ht('CtwoPoint','Point estimate'),'$\\bar x='+F['a']+'$',F['a']+' thousand COP; estimated population mean.'],
              [r'$\CtwoMoE{\mathrm{MoE}}$','Margin of error',sub(r'$<<z>>\frac{<<sigma>>}{\sqrt{<<n>>}}=<<z>>(<<se>>)$',z=format(x['z'],'.3f'),sigma=F['sigma'],n=F['n'],se=fmt(r['se'])),ht('CtwoMoE',fmt(x['moe']))+' thousand COP; distance to either endpoint.'],
              [r'$\CtwoEndpoint{L}$','Lower endpoint',f"${F['a']}-{fmt(x['moe'])}$",ht('CtwoEndpoint',fmt(x['lo']))+' thousand COP; lower mean bound.'],
              [r'$\CtwoEndpoint{U}$','Upper endpoint',f"${F['a']}+{fmt(x['moe'])}$",ht('CtwoEndpoint',fmt(x['hi']))+' thousand COP; upper mean bound.'],
              [r'$\CtwoCI{\mathrm{CI}}$','Confidence interval',f"$[L,U]=[{fmt(x['lo'])},{fmt(x['hi'])}]$",'Plausible population mean '+c['measure']+', in thousand COP.'],
              [r'$\CtwoWidth{W}$','Full width',f"${fmt(x['hi'])}-{fmt(x['lo'])}$ $=2({fmt(x['moe'])})={fmt(x['width'])}$",ht('CtwoWidth',fmt(x['width']))+' thousand COP; smaller width means greater precision.']])
            s+=f"We are {fmt(x['c'])}\\% confident that the mean {c['measure']} for all {int(d['N']):,} {c['scope']} lies between {fmt(x['lo'])} and {fmt(x['hi'])} thousand COP, in the repeated-sampling sense. This estimates a population mean, not a range containing {fmt(x['c'])}\\% of individual observations.\n"
        if len(r['levels'])==2:
            s+='The higher-confidence interval contains the lower-confidence interval: both have the same center and SE, while the larger critical value produces a greater margin and width, with less precision.\n'
        return s
    if k==4:
        s=f"Test subsequent intervals against the later-established mean $\\mu_{{\\mathrm{{known}}}}={F['mu']}$ thousand COP, with equality at an endpoint counting as coverage. Exclude samples A and B.\n"
        if d['centers']:
            x=r['levels'][0]
            s+=table('KKKK',r'\textbf{Study}&\textbf{Lower endpoint}&\textbf{Upper endpoint}&\textbf{Covers later mean?}',[[i+1,fmt(l),fmt(u),'Yes' if l<=d['mu']<=u else 'No'] for i,(l,u) in enumerate(x['intervals'])])
        else:
            lo,hi=r['levels'];co=d['counts']
            s+=sub(r'''At the lower level, covering count is <<both>> and missing count is $<<only>>+<<neither>>=<<lowmiss>>$. At the higher level, covering count is $<<both>>+<<only>>=<<highcover>>$ and missing count is <<neither>>. The mutually exclusive categories sum to $<<both>>+<<only>>+<<neither>>=<<total>>$.
''',both=fmt(co[0]),only=fmt(co[1]),neither=fmt(co[2]),lowmiss=fmt(lo['miss']),highcover=fmt(hi['cover']),total=fmt(lo['total']))
        rows=[]
        for x in r['levels']:
            rows.append([fmt(x['c'])+r'\%',sub(r'Cover: $<<cover>>$; miss: $<<miss>>$; total: $<<total>>$',cover=fmt(x['cover']),miss=fmt(x['miss']),total=fmt(x['total'])),sub(r'$\frac{<<cover>>}{<<total>>}\,100\%=<<cov>>\%$; $|<<cov>>-<<c>>|=<<err>>$ percentage points.',cover=fmt(x['cover']),total=fmt(x['total']),cov=fmt(x['cov']),c=fmt(x['c']),err=fmt(x['error']))])
        s+=table(r'p{.12\linewidth}KK',r'\textbf{Level}&\textbf{Covering and missing counts}&\textbf{Coverage and absolute difference}',rows)
        if d['centers']:
            x=r['levels'][0]
            s+=f"There are {fmt(x['cover'])} covering intervals among {fmt(x['total'])} subsequent studies. The observed coverage is {fmt(x['error'])} percentage points below nominal confidence. Each listed interval has full width $2({fmt(x['moe'])})={fmt(x['width'])}$ thousand COP. Its center is its own subsequent sample mean, found as $(L_i+U_i)/2$, not the initial mean.\n"
        else:
            lo,hi=r['levels']; distances=[lo['moe']/2,(lo['moe']+hi['moe'])/2,hi['moe']+1]
            s+=f"Every {fmt(lo['c'])}\\% covering interval also covers at {fmt(hi['c'])}\\%; all {fmt(hi['miss'])} wider-interval misses occur among the {fmt(lo['miss'])} narrower-interval misses. Coverage only by the narrower interval is impossible. These counts are feasible: sample-mean distances from {F['mu']} of {', '.join(fmt(a) for a in distances)} thousand COP respectively realize both, only the wider, and neither category, since the margins are {fmt(lo['moe'])} and {fmt(hi['moe'])}. These illustrative distances are unscored checks, not additional givens.\n"
        s+=r'''\par\textbf{Interpretation.} Under the stated model, repeated independent use of each confidence procedure covers the fixed population mean in approximately its nominal percentage of intervals over the long run. A finite collection need not have exactly nominal coverage, and observed proportions need not approach it monotonically. These differences can arise from finite-study variation and do not alone invalidate the procedure.

The population mean is fixed. A calculated interval either contains it or does not; nominal confidence is not the probability of this already determined event. Coverage checks compare subsequent intervals with the later-established population mean, not sample means or individuals with the initial interval. The original two samples are excluded from every denominator.
'''
        return s

def feasibility(v):
    d=DATA[v][2];n=d['n'];a=d['sa']*((n-1)/n).sqrt();b=d['sb']*((n-1)/n).sqrt()
    return sub(r'''\textbf{Validity of the construction (unscored check).} For a <<n>>-value sample, take <<half>> values at $m-d$ and <<half>> at $m+d$, where $d=s\sqrt{<<nm1>>/<<n>>}$. This has mean $m$ and sample SD $s$. The offsets are approximately <<da>> and <<db>>, below the respective means <<ma>> and <<mb>>, so all monetary values can be positive. Binary labels can independently be assigned to <<ka>> and <<kb>> observations. The large remaining population can accommodate both samples and the stated population mean and spread. This illustrates feasibility; students need not submit raw observations. Other coherent scenarios and datasets are equally acceptable.
''',n=fmt(n),half=fmt(n/2),nm1=fmt(n-1),da=f'{a:.4f}',db=f'{b:.4f}',ma=fmt(d['a']),mb=fmt(d['b']),ka=fmt(d['ka']),kb=fmt(d['kb']))

# These subdivisions are finalized only after every worked solution is checked.
def rubric(q,k):
    if q<3:
        rows=[
          [('Population and both sample scopes and sizes','0.5'),('Mean/SD pairings, units and known status','0.75'),('Counts, both proportions and meanings; unknown population proportion','0.75')],
          [('Three signed differences, including percentage points (0.5 each)','1.5'),('Fixed parameters and scope, with sampling-variation explanation','0.5')],
          [('Population-parameter group and initially unknown/later mean','0.25'),('Initial sample entries and correct SE with units','0.25'),('Complete procedure settings at every requested confidence level','0.5')],
          [('Point estimate','0.4'),('Correct margin(s) using known population SD','0.4'),('Endpoints and interval(s) with substitutions','0.6'),('Full width(s)','0.3'),('Units and contextual mean interpretation','0.3')],
          [('Correct covering counts','0.25'),('Coverage percentages','0.25'),('Absolute differences in percentage points','0.25'),('Coverage and finite-study interpretation','0.25')]][k]
    else:
        rows=[
          [('Complete fixed population scope and sizes','0.75'),('Two independent samples, feasible summaries and valid binary counts','0.75'),('Mean/SD pairings, units and distinct population/sample spreads','0.5'),('Both proportions, interpretations and known/unknown status','1')],
          [('Three correct signed differences with units (0.5 each)','1.5'),('Fixed population characteristics and explanation of sample variation','1.5')],
          [('Adequate assumptions, negligible fractions, same-population study design and known spread','0.5'),('Completed parameter/sample groups and initially unknown/later comprehensive mean','0.75'),('SE and complete confidence, significance, tail and critical-value settings','0.75')],
          [('Point estimate','0.4'),('Margin from known population SD','0.4'),('Endpoints and interval with substitutions','0.6'),('Full width','0.3'),('Units and contextual mean interpretation','0.3')],
          [('Complete valid subsequent evidence consistent with procedure and later mean','0.75'),('Counts, coverage and absolute percentage-point difference','0.75'),('Long-run/finite-study explanation without fixed-mean probability error','0.5')]][k]
    total=MARKS[q-1][k];assert sum(D(x[1]) for x in rows)==total
    s=r'''\par\smallskip
\noindent\begin{minipage}{\linewidth}\centering
\textbf{Proposed partial credit.}\par\smallskip
\begin{tabular}{@{}l r@{}}\toprule
\CreditDescription{\textbf{Assessed step or criterion}} & \textbf{Points}\\\midrule
'''
    s+='\n'.join(r'\CreditDescription{'+label+'} & '+value+r'\\' for label,value in rows)
    s+='\n'+r'\midrule\CreditDescription{\textbf{Total}} & \textbf{'+str(total)+r'}\\\bottomrule\end{tabular}'+'\n'+r'\end{minipage}\par\smallskip'+'\n'
    if q==2 and k in (2,3,4): s+='Divide each component involving both confidence levels equally across those levels.\n'
    s+='Apply the official policy: answers without supporting procedures receive no credit. Accept equivalent valid methods and consistent follow-through after arithmetic errors; do not penalize the same arithmetic error repeatedly. Award proportional credit within a component for incomplete but valid reasoning.\n'
    if k==4:s+='Do not award the interpretation component for assigning nominal probability to the fixed mean in an already calculated interval.\n'
    if q==3:s+='Construction completeness and validity are assessed within these task marks, with no separate construction bonus. Credit other internally consistent scenarios and correct methods.\n'
    return s

def front(v):
    # Original solution front matter, tables, highlights and navigation retained.
    s=source_sol.split('\\clearpage\n\\textbf{Use of this key.}',1)[0]
    for name in TASK_MACROS:
        original=re.search(r'\\newcommand\{\\'+name+r'\}\{[^\n]*\}',source_exam).group(0)
        s=re.sub(r'\\newcommand\{\\'+name+r'\}\{[^\n]*\}',lambda m:original,s)
    s=s.replace('C1 and C2 Integrated Exam --- Solutions}',f'C1 and C2 Integrated Exam --- Solutions (Version {v})}}')
    s=s.replace('Exam Solutions}',f'Exam Solutions -- Version {v}}}')
    s=s.replace('\\usepackage{needspace}',r'\usepackage{needspace}'+'\n'+r'\usepackage{varwidth}'+'\n'+r'\newcommand{\CreditDescription}[1]{\begin{varwidth}[t]{.72\linewidth}\raggedright#1\end{varwidth}}')
    policy=source_exam.split('\\SubsectionBox*{Criteria assessment}',1)[1].split('\\noindent\\begin{minipage}',1)[0].strip()
    s=s.replace('Show reasoning, formulas, substitutions, units and contextual interpretations.',policy+'\n\nShow reasoning, formulas, substitutions, units and contextual interpretations.')
    s+=r'\clearpage'+'\n'+r'\textbf{Use of this key.} Each alternate question is reproduced verbatim with its data. Every task appears before its worked solution; links and return arrows connect tasks, questions and contents. Detailed marking subdivisions are proposed under the prescribed official task allocations. All scenario data are hypothetical.'+'\n'
    matrix=source_exam.split('\\SubsectionBox*{Criteria assessment}',1)[1].split('\\noindent\\begin{minipage}{\\linewidth}',1)[1].split('\\end{minipage}\\par',1)[0]
    s+=r'\par\smallskip\noindent\begin{minipage}{\linewidth}'+matrix+r'\end{minipage}\par'+'\n'
    shared=source_exam.split('\\SubsectionBox*{General tasks for every problem}',1)[1].split('\\SubsectionBox{Retail electricity costs',1)[0]
    shared=shared.replace('\\columnbreak','').replace('\\SubsectionBox*{Task reference material}',r'\clearpage\section*{Task reference material}')
    # Remove only the opening group belonging to the first question.
    shared=shared.rsplit('\\begingroup\\small',1)[0]
    s+=r'\section*{General tasks for every problem}'+shared
    legend=source_sol.split('\\section*{Instructional highlight guide}',1)[1].split('\\sectionScored{Retail electricity costs}',1)[0]
    s+=r'\clearpage\section*{Instructional highlight guide}'+legend
    return ref_update(s)

def make_solution(v,blocks,answers,with_rubrics=False):
    s=front(v)
    for q in (1,2,3):
        title=CONTEXT[v][q-1]['title'] if q<3 else 'Create an integrated scenario from scratch'
        points=4 if q<3 else 6
        s+=sub(r'\sectionScored{<<title>>}{C1-\sml{<<points>>}\quad C2-\sml{<<points>>}}{sec:p<<q>>}',title=title,points=points,q=q)+'\n'
        s+=f'\\label{{q:{q}}}\n'
        s+=f'% BEGIN ALTERNATE QUESTION {q}\n'+blocks[q-1]+f'% END ALTERNATE QUESTION {q}\n'
        s+=r'\begin{enumerate}[label=(\alph*),itemsep=6pt]'+'\n'
        for k,task in enumerate(TASKS):
            s+=sub(r'\item \hyperref[sol:p<<q>><<task>>]{\textbf{<<name>>}}. \<<macro>>\ \sscore{\sml{<<marks>>}}',q=q,task=task,name=TASK_NAMES[k],macro=TASK_MACROS[k],marks=MARKS[q-1][k])+'\n'
        s+=r'\end{enumerate}'+'\n'+f'\\secInicio[][sec:p{q}]\n\\clearpage\n'
        if q==3:
            s+=r'\textbf{One valid example of a student-created scenario (hypothetical).}'+'\n'+narrative(v,3)+'\n'+feasibility(v)+f'\n\\secInicio[][sec:p{q}]\n\\clearpage\n'
        for k,task in enumerate(TASKS):
            s+=sub(r'\taskprompt{<<name>>}{<<marks>>}{\<<macro>>}'+'\n'+r'\worked{<<name>> \score{<<marks>>}}{sol:p<<q>><<task>>}',name=TASK_NAMES[k],marks=MARKS[q-1][k],macro=TASK_MACROS[k],q=q,task=task)+'\n'
            s+=answers[q-1][k]
            if with_rubrics:s+=rubric(q,k)
            s+=f'\n\\secInicio[][sec:p{q}]\n\\clearpage\n'
    # Do not add the source's redundant condensed answer appendix: none requested.
    s=s.rsplit('\\clearpage',1)[0]
    s+=r'''\par\textbf{Whole-exam scoring check.} C1: $4+4+6=14$; C2: $4+4+6=14$; overall: $8+8+12=28$. Pass each criterion independently with at least 4 out of 14 points from this exam. Scores never transfer. A 1-point penalty per criterion applies if the student's name is missing or the assessment is submitted late. Construction validity is assessed within Question 3 task marks, with no bonus.
\end{document}
'''
    return s

def derive_exam(v,solution):
    # Student questions are extracted only from the completed checked solution.
    s=ref_update(source_exam)
    s=s.replace('C1 and C2 Integrated Exam}',f'C1 and C2 Integrated Exam -- Version {v}}}')
    s=s.replace('Learning Evidence 1: C1 and C2}',f'Learning Evidence 1: C1 and C2 -- Version {v}}}')
    for q in (1,2,3):
        block=solution.split(f'% BEGIN ALTERNATE QUESTION {q}\n')[1].split(f'% END ALTERNATE QUESTION {q}')[0]
        start=s.index('\\QuestionLabel{q:'+str(q)+'}')+len('\\QuestionLabel{q:'+str(q)+'}')
        if q==1:end=s.index('\\endgroup',start)
        elif q==2:end=s.index('\\columnbreak',start)
        else:end=s.index('\\end{multicols}',start)
        s=s[:start]+'\n\n'+block+'\n'+s[end:]
    s=s.replace('Retail electricity costs',CONTEXT[v][0]['title']).replace('Savings-account interest',CONTEXT[v][1]['title'])
    return s

def get_indices():
    occupied=set()
    for p in ROOT.rglob(STEM+'*'):
        if WORK in p.parents: continue
        m=re.match(re.escape(STEM)+r'(?:_solution)?_(\d+)(?:\.|$)',p.name)
        if m:occupied.add(int(m[1]))
    chosen=[]
    for _ in range(2):
        i=1
        while i in occupied:i+=1
        occupied.add(i);chosen.append(i)
    return chosen

def check_math_and_compare():
    comparisons={v:[steps(d) for d in ds] for v,ds in DATA.items()}
    distances={'original':[D(0),D(6),D(9)],'1':[D(1),D(7),D(11)],'2':[D(2),D(12),D(18)]}
    for v in ('3','4'):
        low,high=calc(DATA[v][1])['levels']
        distances[v]=[low['moe']/2,(low['moe']+high['moe'])/2,high['moe']+1]
    for v,questions in DATA.items():
        # Unscored examples in the original worked key also need fresh operands.
        d=questions[1];s=comparisons[v][1];levels=calc(d)['levels']
        for j,distance in enumerate(distances[v]):
            for i,a in enumerate(levels):
                s[f'feasibility.distance.{j}.level.{i}']=dict(operation='compare_leq',dependencies=[f'level.{i}.margin'],operand_count=2,operands=[str(distance),str(a['moe'])],result=str(distance<=a['moe']))
        d=questions[2];s=comparisons[v][2];n=d['n']
        def add(k,op,deps,operands,result):s[k]=dict(operation=op,dependencies=deps,operand_count=len(operands),operands=list(map(str,operands)),result=str(result))
        add('feasibility.half','divide',['n'],[n,2],n/2)
        add('feasibility.nminus1','subtract',['n'],[n,1],n-1)
        add('feasibility.ratio','divide',['feasibility.nminus1','n'],[n-1,n],(n-1)/n)
        factor=((n-1)/n).sqrt()
        add('feasibility.root','sqrt',['feasibility.ratio'],[(n-1)/n],factor)
        for label in ('a','b'):
            offset=d['s'+label]*factor
            add('feasibility.offset.'+label,'multiply',['s'+label,'feasibility.root'],[d['s'+label],factor],offset)
            add('feasibility.positive.'+label,'compare_lt',['feasibility.offset.'+label,label],[offset,d[label]],offset<d[label])
    for version,questions in comparisons.items():
        for question in questions:
            for key,row in question.items():
                if key.startswith('given.') or key.startswith('category.') and row['operation']=='given':
                    reason='Identify the supplied quantity in its corresponding population/sample or category role.'
                elif key.startswith('proportion.'):
                    reason='Divide the condition count by its sample size; convert the resulting share to percent when indicated.'
                elif key.startswith('change.'):
                    reason='Subtract the initial statistic from the second statistic for the same fixed population; subtract already converted percentages for percentage-point change, as in the original worked key.'
                elif key.startswith('SE.'):
                    reason='Use the known population SD and square root of the initial sample size to obtain the standard error.'
                elif key.startswith('sampling.'):
                    reason='Check that the within-study sampling fraction is negligible; express it in percent.'
                elif 'subsequent.' in key:
                    reason='Check the own-center interval against the same later-known mean, including endpoint equality; verify its procedure width and center where indicated.'
                elif 'coverage.' in key:
                    reason='Divide covering count by the subsequent-study total, then convert to percent; exclude the initial and comparison samples.'
                elif 'error.' in key:
                    reason='Subtract nominal confidence from observed coverage and take the absolute magnitude in percentage points.'
                elif 'alpha' in key or 'tail' in key or 'critical' in key:
                    reason='Use the confidence complement, equal tails and the supplied rounded standard normal cutoff.'
                elif key.startswith('feasibility.'):
                    reason='Unscored feasibility witness from the original key: maintain two equal sample groups or the three nested-coverage distance categories.'
                else:
                    reason='Maintain the original interval/category dependency: margin, separate endpoint, interval pair, width, or covering count as identified by this step.'
                row['reasoning']=reason
    repeated=[];errors=[]
    for v in ('3','4'):
        for q,d in enumerate(DATA[v]):
            r=calc(d);assert d['n']==d['n'].sqrt()**2
            assert 0<d['ka']<d['n'] and 0<d['kb']<d['n']
            assert d['sa']<d['sigma']<d['sb']
            assert d['a']>d['sa'] and d['b']>d['sb']
            assert r['frac']<1
            own=comparisons[v][q]
            source=comparisons['original'][q]
            assert set(own)==set(source)
            for key,row in own.items():
                assert (row['operation'],row['operand_count'],row['dependencies'])==(source[key]['operation'],source[key]['operand_count'],source[key]['dependencies']),key
                for ov in ('original','1','2')+ (('3',) if v=='4' else ()):
                    old=comparisons[ov][q]
                    oldkeys=[key]
                    # Q1 references have two levels; compare against BOTH.
                    if q==0 and key.startswith('level.0.') and len(DATA[ov][q]['levels'])>1:
                        oldkeys.append(key.replace('level.0.','level.1.',1))
                    for ok in oldkeys:
                        previous=old[ok]
                        for j,(a,b) in enumerate(zip(row['operands'],previous['operands'])):
                            if D(a)==D(b):
                                if key.endswith('.check') and j in (0,1,2):errors.append((v,q+1,key,j,ov,a))
                                elif a in ('1','2','100') and (key.endswith(('alpha','tail','width.double','center.half')) or key.endswith('scale') or key.endswith('.percent') or key in ('feasibility.half','feasibility.nminus1')):
                                    repeated.append((v,q+1,key,j,ov,a,'Fixed normalization, two-sided factor or percent scale'))
                                elif key.endswith('cover.count') and row['operation']=='count_true':
                                    repeated.append((v,q+1,key,j,ov,a,'Binary truth values used solely for counting'))
                                elif key.endswith('coverage.divide') and j==1 and d['centers']:
                                    repeated.append((v,q+1,key,j,ov,a,'Fixed number of interval rows; changing it changes operand count'))
                                else:errors.append((v,q+1,key,j,ov,a))
                        if row['result']==previous['result']:
                            if key.endswith('.check') or key.startswith(('feasibility.distance.','feasibility.positive.')):
                                repeated.append((v,q+1,key,'result',ov,row['result'],'Boolean coverage status has only two values'))
                            else:errors.append((v,q+1,key,'result',ov,row['result']))
            # Verify all endpoints and widths exactly, and all algebra identities.
            for x in r['levels']:
                assert x['hi']-x['lo']==2*x['moe']
                if x['intervals']:
                    assert all(u-l==x['width'] for l,u in x['intervals'])
            assert sum(MARKS[q][:2])==[4,4,6][q] and sum(MARKS[q][2:])==[4,4,6][q]
    return comparisons,repeated,errors

def run():
    plan=dict(contexts=CONTEXT,data=DATA,source='original pair only',requested_count=2)
    if not (WORK/'context-and-data-plan.json').exists():write_new(WORK/'context-and-data-plan.json',json.dumps(plan,indent=2,default=str))
    comparison,repeated,errors=check_math_and_compare()
    (WORK/'comparison-check.json').write_text(json.dumps(dict(comparison=comparison,justified_repetitions=repeated,errors=errors),indent=2),encoding='utf-8')
    if errors:
        print('Unresolved repetitions:',len(errors));print(json.dumps(errors,indent=2));return
    # Complete ALL solutions before creating partial-credit subdivisions.
    answers={v:[[worked(v,q,k) for k in range(5)] for q in (1,2,3)] for v in ('3','4')}
    for v in ('3','4'):
        blocks=question_blocks(v)
        draft=make_solution(v,blocks,answers[v])
        (WORK/f'solution-{v}-checked-before-rubrics.tex').write_text(draft,encoding='utf-8')
    revising='--revise' in sys.argv
    allocated=json.loads((WORK/'allocation.json').read_text()) if revising else get_indices()
    print('Allocated shared indices:',allocated)
    for v,index in zip(('3','4'),allocated):
        blocks=question_blocks(v)
        sol=make_solution(v,blocks,answers[v],True)
        solpath=DEST/(STEM+f'_solution_{index}.tex')
        exampath=DEST/(STEM+f'_{index}.tex')
        # Availability is checked again immediately before the first write.
        if not revising:
            assert all(not p.exists() for p in DEST.glob(STEM+f'_{index}.*'))
            assert all(not p.exists() for p in DEST.glob(STEM+f'_solution_{index}.*'))
            write_new(solpath,sol)
        else:
            preserved=json.loads((WORK/'preserved-sha256.json').read_text())
            assert str(solpath.relative_to(ROOT)) not in preserved
            assert str(exampath.relative_to(ROOT)) not in preserved
            solpath.write_text(sol,encoding='utf-8',newline='\n')
        exam=derive_exam(v,solpath.read_text(encoding='utf-8'))
        if revising:exampath.write_text(exam,encoding='utf-8',newline='\n')
        else:write_new(exampath,exam)
        print('Created',solpath.name,exampath.name)
    (WORK/'allocation.json').write_text(json.dumps(allocated),encoding='utf-8')

if __name__=='__main__':run()
