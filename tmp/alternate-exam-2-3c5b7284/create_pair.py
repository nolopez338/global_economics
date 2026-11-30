from pathlib import Path
from decimal import Decimal as D
import re, json, hashlib, math

ROOT=Path(__file__).resolve().parents[2]
TMP=Path(__file__).resolve().parent
DEST=ROOT/'book/grade11/term_2/4-learning_evidences'
STEM='G11_T2_L1_C1C2_exam'
targets=[DEST/(s+ext) for s in [STEM+'_2',STEM+'_solution_2'] for ext in ['.tex','.pdf']]
def collision_check():
    collisions=[str(p) for p in DEST.rglob('*') if p.is_file() and any(p.name.startswith(t.stem+'.') for t in targets)]
    assert not collisions, 'COLLISION: '+repr(collisions)
collision_check()
baseline={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for base in [DEST,ROOT/'book/preamble'] for p in base.rglob('*') if p.is_file()}
(TMP/'preservation-before.json').write_text(json.dumps(baseline,indent=2),encoding='utf8')
exam=(DEST/(STEM+'_1.tex')).read_text(encoding='utf8')
key=(DEST/(STEM+'_solution_1.tex')).read_text(encoding='utf8')

def fmt(v):
    if isinstance(v,str): return v
    return format(D(str(v)).normalize(),'f')
def tokens(text,mapping):
    return re.sub(r'(?<![\w.])(?:\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)(?![\w.])',lambda m:str(mapping.get(m[0],m[0])),text)
head,rest=exam.split('\\SubsectionBox{Young adults\' grocery budgets',1)
q1='\\SubsectionBox{Young adults\' grocery budgets'+rest.split('\\SubsectionBox{Young adults\' phone costs',1)[0]
rest=rest.split('\\SubsectionBox{Young adults\' phone costs',1)[1]
q2='\\SubsectionBox{Young adults\' phone costs'+rest.split('\\SubsectionBox{Create an integrated scenario',1)[0]
q3='\\SubsectionBox{Create an integrated scenario'+rest.split('\\SubsectionBox{Create an integrated scenario',1)[1]
q1=q1.replace('98 thousand COP','144 thousand COP').replace('98 rewards-program members','176 rewards-program members')
q1=tokens(q1,{'280,000':'640,000','196':'256','310':'374','326':'395','92':'121','103':'136','49':'96','315':'382','80':'90','98':'99','0.07':'0.04'})
old_centers=[300,312,320,334,302,318,308,330,298,316]
new_centers=[361,378,389,407,365,385,371,402,360,399]
interval_map={}
for old,new in zip(old_centers,new_centers):
    for oldmoe,newmoe in [(D('16.282'),D('23.184')),(D('8.974'),D('14.805'))]:
        for sign in [-1,1]: interval_map[fmt(D(old)+sign*oldmoe)]=fmt(D(new)+sign*newmoe)
q1=tokens(q1,interval_map)
q2=q2.replace('80 thousand COP','108 thousand COP')
q2=tokens(q2,{'800,000':'540,000','400':'324','110':'138','105':'130','74':'96','83':'109','120':'81','260':'243','113':'141','80':'90','98':'99','0.05':'0.06','250':'200','185':'152','55':'44','10':'4'})
q2=q2.replace('Two hundred fifty','Two hundred')
# Construction task has no numerical dataset: its six checklist entries are structural.
def question_content(q):
    return q[q.index('\\QuestionLabel'):].split('\n',1)[1].split('Complete all five')[0].strip().removesuffix('\\par\\smallskip').strip()
prompts=[question_content(q1),question_content(q2),question_content(q3).split('\\par\\smallskip')[0].strip()]
# Source-pair agreement: shared question descriptions are identical modulo table helper.
for q in [question_content('\\SubsectionBox{Young adults\' grocery budgets'+exam.split('\\SubsectionBox{Young adults\' grocery budgets',1)[1].split('\\SubsectionBox{Young adults\' phone costs')[0]),question_content('\\SubsectionBox{Young adults\' phone costs'+exam.split('\\SubsectionBox{Young adults\' phone costs',1)[1].split('\\SubsectionBox{Create an integrated scenario')[0])]:
    assert q.replace('\\examtable','\\keytable') in key
assert prompts[2] in key

source=[dict(N=280000,n=196,a=310,b=326,sa=92,sb=103,ka=49,kb=98,sigma=98,mu=315,levels=[('0.8','1.282'),('0.98','2.326')],groups=[5,3,2],total=10,centers=old_centers),dict(N=800000,n=400,a=110,b=105,sa=74,sb=83,ka=120,kb=260,sigma=80,mu=113,levels=[('0.8','1.282'),('0.98','2.326')],groups=[185,55,10],total=250),dict(N=250000,n=100,a=46,b=51,sa=12,sb=16,ka=20,kb=45,sigma=15,mu=48,levels=[('0.9','1.645')],groups=[3,2],total=5,centers=[46,48,49,51,45])]
new=[dict(N=640000,n=256,a=374,b=395,sa=121,sb=136,ka=96,kb=176,sigma=144,mu=382,levels=[('0.9','1.645'),('0.99','2.576')],groups=[4,5,1],total=10,centers=new_centers),dict(N=540000,n=324,a=138,b=130,sa=96,sb=109,ka=81,kb=243,sigma=108,mu=141,levels=[('0.9','1.645'),('0.99','2.576')],groups=[152,44,4],total=200),dict(N=240000,n=144,a=64,b=72,sa=17,sb=23,ka=36,kb=90,sigma=27,mu=67,levels=[('0.98','2.326')],groups=[4,1],total=5,centers=[65,68,70,74,63])]
for data in source+new:
    for k in ['N','n','a','b','sa','sb','ka','kb','sigma','mu','total']: data[k]=D(data[k])
    data['levels']=[tuple(map(D,x)) for x in data['levels']]
    data['se']=data['sigma']/data['n'].sqrt()
    data['pa']=data['ka']/data['n']; data['pb']=data['kb']/data['n']

# The example is authored in ordinary language, with the same five-row evidence table.
example=r'''Students and young employees often fit meals around classes and work. For this hypothetical study, participating food outlets in Bogota pool records of all 240,000 completed meal purchases by these customers on November 5, 2026. Record the total meal price for each purchase in thousand COP. Record separately whether the customer used a reusable container: yes or no.

Begin with an initial independent random sample of 144 purchases: the mean meal price is 64 thousand COP, the sample standard deviation is 17 thousand COP and 36 customers used a reusable container. A fresh selection from the identical population and date forms the second independent random sample of 144 purchases. Here the mean meal price is 72 thousand COP, the sample standard deviation is 23 thousand COP and 90 customers used a reusable container.

Before estimating the mean, consult a certified report about spread only. It gives the known population standard deviation of meal prices as 27 thousand COP, distinct from either sample standard deviation; the population mean is initially withheld. The initial study uses 98\% confidence and the supplied positive standard normal critical value 2.326. Assume the meal-price distribution is sufficiently regular with no dominant outliers, so the normal approximation to sample means is suitable. Each sample is selected without replacement from the full register. Study selections are independent and may overlap. Each study samples 0.06\% of the population, so the finite-population correction is negligible.

Five subsequent independent studies, separate from the two original samples, use 144 purchases each, the same known population standard deviation and the same 98\% normal procedure. A hypothetical later comprehensive investigation of the entire same-day meal-purchase population establishes the population mean as 67 thousand COP; this is not established by the repeated samples. The subsequent interval endpoints below are in thousand COP.
'''
def table(spec,header,rows):
    return '\\keytable{'+spec+'}{\n'+header+r'\\\midrule'+'\n'+'\n'.join(' & '.join(row)+r'\\' for row in rows)+'}\n'
moe=new[2]['se']*new[2]['levels'][0][1]
example+=table('KKK',r'\textbf{Subsequent study}&\textbf{Lower endpoint}&\textbf{Upper endpoint}',[[str(i),fmt(D(c)-moe),fmt(D(c)+moe)] for i,c in enumerate(new[2]['centers'],1)])

# Record corresponding operations, dependency names, operand counts and exact results.
audit=[]
def add(q,step,op,deps,oldargs,newargs,oldresult,newresult,fixed=()):
    assert len(oldargs)==len(newargs)
    for i,(a,b) in enumerate(zip(oldargs,newargs)):
        assert a!=b or i in fixed, (q,step,i,a,b)
    assert oldresult!=newresult or fixed, (q,step,'repeated result',oldresult)
    audit.append(dict(question=q,step=step,operation=op,dependencies=deps,operand_count=len(oldargs),source_operands=list(map(fmt,oldargs)),alternate_operands=list(map(fmt,newargs)),source_result=str(oldresult),alternate_result=str(newresult),fixed_operand_positions=list(fixed)))
for qi,(s,d) in enumerate(zip(source,new),1):
    for field in ['N','n','a','b','sa','sb','ka','kb','sigma','mu']:
        add(qi,'given '+field,'identify',[],[s[field]],[d[field]],s[field],d[field])
    add(qi,'sampling fraction','divide then percent',['n','N'],[s['n'],s['N'],D(100)],[d['n'],d['N'],D(100)],s['n']/s['N']*100,d['n']/d['N']*100,[2])
    for tag in ['a','b']:
        add(qi,'proportion '+tag,'divide',['k'+tag,'n'],[s['k'+tag],s['n']],[d['k'+tag],d['n']],s['p'+tag],d['p'+tag])
        add(qi,'percent '+tag,'multiply',['p'+tag],[s['p'+tag],D(100)],[d['p'+tag],D(100)],s['p'+tag]*100,d['p'+tag]*100,[1])
    for step,af,bf in [('mean change','b','a'),('SD change','sb','sa'),('proportion change','pb','pa')]:
        add(qi,step,'subtract',[af,bf],[s[af],s[bf]],[d[af],d[bf]],s[af]-s[bf],d[af]-d[bf])
    add(qi,'percentage point change','multiply',['proportion change'],[s['pb']-s['pa'],D(100)],[d['pb']-d['pa'],D(100)],(s['pb']-s['pa'])*100,(d['pb']-d['pa'])*100,[1])
    add(qi,'sqrt n','square root',['n'],[s['n']],[d['n']],s['n'].sqrt(),d['n'].sqrt())
    add(qi,'SE','divide',['sigma','sqrt n'],[s['sigma'],s['n'].sqrt()],[d['sigma'],d['n'].sqrt()],s['se'],d['se'])
    for li,((sc,sz),(c,z)) in enumerate(zip(s['levels'],d['levels'])):
        label=f'level {li+1} '
        add(qi,label+'alpha','subtract',['C'],[D(1),sc],[D(1),c],1-sc,1-c,[0])
        add(qi,label+'tail','divide',['alpha'],[1-sc,D(2)],[1-c,D(2)],(1-sc)/2,(1-c)/2,[1])
        add(qi,label+'quantile probability','subtract',['tail'],[D(1),(1-sc)/2],[D(1),(1-c)/2],1-(1-sc)/2,1-(1-c)/2,[0])
        add(qi,label+'critical value','lookup',['quantile probability'],[1-(1-sc)/2],[1-(1-c)/2],sz,z)
        sm=sz*s['se']; m=z*d['se']
        add(qi,label+'MoE','multiply',['critical value','SE'],[sz,s['se']],[z,d['se']],sm,m)
        add(qi,label+'lower','subtract',['a','MoE'],[s['a'],sm],[d['a'],m],s['a']-sm,d['a']-m)
        add(qi,label+'upper','add',['a','MoE'],[s['a'],sm],[d['a'],m],s['a']+sm,d['a']+m)
        add(qi,label+'CI','pair',['lower','upper'],[s['a']-sm,s['a']+sm],[d['a']-m,d['a']+m],f'[{s["a"]-sm},{s["a"]+sm}]',f'[{d["a"]-m},{d["a"]+m}]')
        add(qi,label+'width','subtract',['upper','lower'],[s['a']+sm,s['a']-sm],[d['a']+m,d['a']-m],2*sm,2*m)
        add(qi,label+'width check','multiply',['MoE'],[D(2),sm],[D(2),m],2*sm,2*m,[0])
        if 'centers' in d:
            for j,(sx,x) in enumerate(zip(s['centers'],d['centers']),1):
                for sign,op in [(-1,'subtract'),(1,'add')]:
                    add(qi,label+f'study {j} {op} endpoint',op,['study center','MoE'],[D(sx),sm],[D(x),m],D(sx)+sign*sm,D(x)+sign*m)
                # Boolean outcomes may repeat; values of both comparisons still vary.
                add(qi,label+f'study {j} coverage','two inclusive comparisons then conjunction',['lower','mu','upper'],[D(sx)-sm,s['mu'],D(sx)+sm],[D(x)-m,d['mu'],D(x)+m],abs(D(sx)-s['mu'])<=sm,abs(D(x)-d['mu'])<=m,[0,1,2])
        scount=s['groups'][0] if li==0 else sum(s['groups'][:2]); count=d['groups'][0] if li==0 else sum(d['groups'][:2])
        if len(d['groups'])==3:
            indices=[1,2] if li==0 else [0,1]
            sr=sum(s['groups'][j] for j in indices); nr=sum(d['groups'][j] for j in indices)
            add(qi,label+('miss count' if li==0 else 'cover count'),'add',['mutually exclusive groups'],[D(s['groups'][j]) for j in indices],[D(d['groups'][j]) for j in indices],sr,nr)
        fixed=[1] if s['total']==d['total'] else []
        add(qi,label+'coverage fraction','divide',['cover count','total'],[D(scount),s['total']],[D(count),d['total']],D(scount)/s['total'],D(count)/d['total'],fixed)
        sobs=D(scount)/s['total']*100; obs=D(count)/d['total']*100
        add(qi,label+'observed percent','multiply',['coverage fraction'],[D(scount)/s['total'],D(100)],[D(count)/d['total'],D(100)],sobs,obs,[1])
        add(qi,label+'nominal percent','multiply',['C'],[sc,D(100)],[c,D(100)],100*sc,100*c,[1])
        add(qi,label+'observed minus nominal','subtract',['observed percent','nominal percent'],[sobs,100*sc],[obs,100*c],sobs-100*sc,obs-100*c)
        add(qi,label+'absolute difference','absolute value',['observed minus nominal'],[sobs-100*sc],[obs-100*c],abs(sobs-100*sc),abs(obs-100*c))
    add(qi,'category total','add',['mutually exclusive groups'],list(map(D,s['groups'])),list(map(D,d['groups'])),s['total'],d['total'],[0] if qi!=2 else [])
    assert all(0<=d[k]<=d['n'] for k in ['ka','kb'])
    assert (s['b']-s['a'])*(d['b']-d['a'])>0 and d['sb']>d['sa'] and d['pb']>d['pa']
    if 'centers' in d:
        actual=[sum(abs(D(c)-d['mu'])<=z*d['se'] for c in d['centers']) for _,z in d['levels']]
        assert actual==([d['groups'][0],sum(d['groups'][:2])] if len(d['levels'])==2 else [d['groups'][0]])
        assert all(abs(D(c)-d['mu'])!=z*d['se'] for c in d['centers'] for _,z in d['levels'])
(TMP/'solution-step-comparison.json').write_text(json.dumps(audit,indent=2),encoding='utf8')

def mathval(v): return '$'+fmt(v)+'$'
def rubric(rows):
    total=sum(D(str(p)) for _,p in rows)
    text=r'\par\smallskip\noindent\begin{minipage}{\linewidth}\centering'+'\n'+r'\textbf{Proposed partial credit.}\par\smallskip'+'\n'+r'\begin{tabular}{@{}l r@{}}\toprule'+'\n'+r'\CreditDescription{\textbf{Assessed step or criterion}} & \textbf{Points}\\\midrule'+'\n'
    text+='\n'.join('\\CreditDescription{'+desc+'} & '+fmt(points)+r'\\' for desc,points in rows)
    return text+'\n'+r'\midrule\CreditDescription{\textbf{Total}} & \textbf{'+fmt(total)+r'}\\\bottomrule\end{tabular}\end{minipage}\par\smallskip'+'\n'

def work(d,qi,task):
    n,a,b,sa,sb,ka,kb,sigma,mu=[d[k] for k in ['n','a','b','sa','sb','ka','kb','sigma','mu']]
    f=fmt; pa,pb,se=d['pa'],d['pb'],d['se']
    unit=['people','plans','purchases'][qi-1]
    measure=['September grocery spending','September plan charge','meal price'][qi-1]
    scope=['registered young adults in Medellin throughout September 2026','eligible mobile plans in Cartagena on September 30, 2026','completed meal purchases at participating food outlets in Bogota on November 5, 2026'][qi-1]
    condition=['membership of a grocery rewards program during September','automatic renewal enabled on September 30','use of a reusable container'][qi-1]
    if task==0:
        t=table('p{.13\\linewidth}p{.23\\linewidth}K',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Value and meaning in context}',[[r'$\mathcal P,N$','Population and size',f'{int(d["N"]):,} {scope}.'],[r'$\mu$','Population mean',f'Mean {measure}; initially unknown, later {f(mu)} thousand COP.'],[r'$\sigma$','Population SD',f'{f(sigma)} thousand COP; known population spread of {measure}.'],['$p$','Population proportion',f'Share of all eligible {unit} with {condition}; unknown.']])
        t+=table('p{.18\\linewidth}p{.20\\linewidth}KK',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Initial sample A}&\textbf{Second sample B}',[[r'$X_A,X_B;n_A,n_B$','Sample and size',f'{f(n)} randomly selected {unit}',f'{f(n)} independently selected {unit}'],[r'$\bar x_A,\bar x_B$','Sample mean',f(a)+' thousand COP',f(b)+' thousand COP'],[r'$s_A,s_B$','Sample SD',f(sa)+' thousand COP',f(sb)+' thousand COP'],[r'$k_A,k_B$','Condition count',f(ka)+' '+unit,f(kb)+' '+unit],[r'$\hat p_A,\hat p_B$','Sample proportion',f'${f(ka)}/{f(n)}={f(pa)}={f(100*pa)}\\%$',f'${f(kb)}/{f(n)}={f(pb)}={f(100*pb)}\\%$']])
        return t+f'The proportions are unitless sample shares with {condition}. Population and sample mean, SD and proportion form the three parameter--statistic pairs. The samples refer to the same fixed scope, not different populations. Known population SD does not make either sample SD equal to it. The later investigation establishes the same fixed mean; it does not establish the unknown population proportion.\n'
    if task==1:
        return table('KKK',r'\textbf{Second minus initial}&\textbf{Calculation}&\textbf{Interpretation}',[['Mean',f'${f(b)}-{f(a)}={f(b-a)}$ thousand COP','Second sample mean is '+('higher.' if b>a else 'lower.')],['Sample SD',f'${f(sb)}-{f(sa)}=+{f(sb-sa)}$ thousand COP','Second sample has greater numerical spread.'],['Proportion',f'${f(100*pb)}\\%-{f(100*pa)}\\%=+{f(100*(pb-pa))}$ percentage points','Second sample has a larger condition share.']])+f'Both sample sizes remain {f(n)}. Population membership, size, place, period, measurement and condition remain fixed; therefore $\\mu$, $\\sigma$ and $p$ remain fixed. Random sampling variation can produce the differences. They do not establish temporal change in population parameters. Learning the mean later changes our knowledge, not the parameter.\n'
    if task==2:
        rows=[[r'\multicolumn{3}{l}{\textbf{Population parameters}}'],['$\\mu$','Population mean',f'Initially unknown mean {measure}.'],[r'$\mu_{\mathrm{known}}$','Later established mean',f'{f(mu)} thousand COP; the same parameter, unavailable for initial estimation.'],['$\\sigma$','Population SD',f'{f(sigma)} thousand COP; known population spread.'],[r'\multicolumn{3}{l}{\textbf{Sample statistics}}'],[r'$\bar x$','Initial sample mean',f'{f(a)} thousand COP; point estimate.'],['$n$','Initial sample size',f'{f(n)} {unit}.'],[r'$\mathrm{SE}$','Standard error',f'$\\sigma/\\sqrt{{n}}={f(sigma)}/\\sqrt{{{f(n)}}}={f(se)}$ thousand COP; spread of sample means.'],[r'\multicolumn{3}{l}{\textbf{Procedure settings}}']]
        for c,z in d['levels']:
            pc=f(c*100)+r'\%'
            rows += [['$C$','Confidence',f'${pc}$: ${f(c)}$.'],['$\\alpha$','Significance',f'$1-{f(c)}={f(1-c)}$.'],[r'$\alpha/2$','Each tail',f'${f(1-c)}/2={f((1-c)/2)}$.'],[r'$z_{1-\alpha/2}$','Positive critical value',f'$1-\\alpha/2=1-{f((1-c)/2)}={f(1-(1-c)/2)}$; supplied cutoff ${f(z)}$.']]
        return table('p{.13\\linewidth}p{.24\\linewidth}K',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Value and meaning in context}',rows)+f'Use initial sample A only for estimation and known $\\sigma={f(sigma)}$, rather than $s_A={f(sa)}$ or $s_B={f(sb)}$. The comparison sample describes variation; the later population mean is reserved for retrospective coverage. Independent random studies, the stated regularity and the negligible sampling fraction support the normal approximation.\n'
    if task==3:
        t=f'The initial point estimate is $\\bar x={f(a)}$ thousand COP, the initial average {measure}.\n'
        for c,z in d['levels']:
            m=z*se; l=a-m; u=a+m
            t+='\n\\Needspace{20\\baselineskip}\n\\textbf{'+f(c*100)+r'\% confidence}'+'\n'
            t+=table('p{.10\\linewidth}p{.17\\linewidth}p{.32\\linewidth}K',r'\textbf{Symbol}&\textbf{Concept}&\textbf{Calculation}&\textbf{Result and meaning in context}',[[r'$\bar x$','Point estimate',f'$\\bar x={f(a)}$',f'{f(a)} thousand COP; estimated population mean.'],[r'$\mathrm{MoE}$','Margin of error',f'${f(z)}\\frac{{{f(sigma)}}}{{\\sqrt{{{f(n)}}}}}={f(z)}({f(se)})$',f'{f(m)} thousand COP; distance to either endpoint.'],['$L$','Lower endpoint',f'${f(a)}-{f(m)}$',f'{f(l)} thousand COP; lower mean bound.'],['$U$','Upper endpoint',f'${f(a)}+{f(m)}$',f'{f(u)} thousand COP; upper mean bound.'],[r'$\mathrm{CI}$','Confidence interval',f'$[L,U]=[{f(l)},{f(u)}]$',f'Plausible mean {measure}, in thousand COP.'],['$W$','Full width',f'${f(u)}-{f(l)}$\n'+f'$=2({f(m)})={f(2*m)}$',f'{f(2*m)} thousand COP; precision measured by width.']])
            t+=f'We are {f(c*100)}\\% confident that mean {measure} for all {int(d["N"]):,} {scope} lies between {f(l)} and {f(u)} thousand COP, in the repeated-sampling sense. This estimates a population mean, not a range containing {f(c*100)}\\% of individual observations.\n'
        if len(d['levels'])==2: t+='The higher-confidence interval contains the lower-confidence interval: both have the same center and SE, while the larger critical value produces a greater margin and width, with less precision.\n'
        return t
    t=f'Test subsequent intervals against the later-established mean $\\mu_{{\\mathrm{{known}}}}={f(mu)}$ thousand COP, with equality at an endpoint counting as coverage. Exclude samples A and B.\n'
    if 'centers' in d:
        rows=[]
        for i,x in enumerate(d['centers'],1):
            row=[str(i)]
            for c,z in reversed(d['levels']):
                m=z*se; l=D(x)-m; u=D(x)+m
                row += [f'$[{f(l)},{f(u)}]$', 'Yes' if l<=mu<=u else 'No']
            rows.append(row)
        header=r'\textbf{Study}'
        for c,z in reversed(d['levels']): header+='&\\textbf{'+f(100*c)+r'\% interval}&\textbf{Covers?}'
        t+=table('l'+'Kc'*len(d['levels']),header,rows)
    rows=[]
    for li,(c,z) in enumerate(d['levels']):
        count=d['groups'][0] if li==0 else sum(d['groups'][:2]); obs=D(count)/d['total']*100
        if len(d['groups'])==3:
            g=d['groups']; counts=f'Cover: ${g[0]}$; miss: ${g[1]}+{g[2]}={g[1]+g[2]}$' if li==0 else f'Cover: ${g[0]}+{g[1]}={g[0]+g[1]}$; miss: ${g[2]}$'
        else: counts=f'Cover: ${count}$; miss: ${d["groups"][1]}$'
        rows.append([f'${f(c*100)}\\%$',counts,f'${count}/{f(d["total"])}\\times100\\%={f(obs)}\\%$; $|{f(obs)}-{f(c*100)}|={f(abs(obs-c*100))}$ percentage points.'])
    t+=table('p{.12\\linewidth}KK',r'\textbf{Level}&\textbf{Covering and missing counts}&\textbf{Coverage and absolute difference}',rows)
    t+='The mutually exclusive categories sum to $'+'+'.join(map(str,d['groups']))+'='+f(d['total'])+'$. '
    if qi==1: t+='Sample means in study order are '+', '.join(map(str,d['centers']))+' thousand COP. Studies 2, 3, 6 and 7 cover at both levels; 1, 5, 8, 9 and 10 cover only at 99\\%; 4 covers at neither. '
    if qi==2: t+='The 90\\% procedure covers in 152 of 200 studies, 14 percentage points below nominal; the 99\\% procedure covers in 196, 1 percentage point below nominal. All four misses at 99\\% occur among the 48 misses at 90\\%. Distances from the later mean of 2, 12 and 18 thousand COP realize respectively both, only the wider, and neither category, since the margins are 9.87 and 15.456. '
    t+='Each interval has its own subsequent sample mean as center and the width dictated by the procedure. With two levels, nesting excludes coverage only by the narrower interval.\n\n'
    t+=r'\textbf{Interpretation.} Under the stated model, repeated independent use of each confidence procedure covers the fixed population mean in approximately its nominal percentage of intervals over the long run. Finite collections need not have exactly nominal coverage, and observed proportions need not approach it monotonically. The differences can arise from finite-study variation and do not alone invalidate the procedure.'+'\n\n'+r'The population mean is fixed. A calculated interval either contains it or does not; nominal confidence is not the probability of this already determined event. Coverage checks compare subsequent intervals with the later-established mean, not sample means or individuals with the initial interval. The original two samples are excluded from every denominator.'+'\n'
    return t

rubrics=[
 [[('Population and both sample scopes/sizes',.5),('Mean/SD pairings, units and known status',.75),('Counts, both proportions, meanings and unknown population proportion',.75)],[('Three signed differences, with percentage points for proportions',1.5),('Fixed scope/parameters and sampling-variation explanation',.5)],[('Population parameters and initially unknown/later mean',.25),('Initial sample entries and correct SE with units',.25),('Complete confidence, significance, tail and critical-value settings at both levels',.5)],[('Shared point estimate',.4),('Margins using known population SD (0.2 per level)',.4),('Endpoints and intervals (0.3 per level)',.6),('Full widths (0.15 per level)',.3),('Units and contextual mean interpretations (0.15 per level)',.3)],[('Covering counts (0.125 per level)',.25),('Coverage percentages (0.125 per level)',.25),('Absolute differences in percentage points (0.125 per level)',.25),('Valid long-run/finite-study interpretation, excluding samples A and B',.25)]],
 [[('Complete fixed population scope and sizes',.75),('Two independent samples, feasible summaries and valid binary counts',.75),('Mean/SD pairings, units and distinct population/sample spreads',.5),('Both proportions, interpretations and known/unknown status',1)],[('Three correct signed differences with units',1.5),('Fixed population characteristics and explanation of sample variation',1.5)],[('Adequate assumptions, negligible fractions, study design and known spread',.5),('Parameter/sample groups and initially unknown/later comprehensive mean',.75),('SE and complete confidence, significance, tail and critical-value settings',.75)],[('Point estimate',.4),('Margin from known population SD',.4),('Endpoints and interval with substitutions',.6),('Full width',.3),('Units and contextual mean interpretation',.3)],[('Complete valid subsequent evidence consistent with procedure and later mean',.75),('Counts, coverage and absolute percentage-point difference',.75),('Long-run/finite-study explanation without fixed-mean probability error',.5)]]]

# Preserve the source preamble, front matter, reference material and highlight guide.
front=key.split('\\sectionScored{Young adults\' grocery budgets',1)[0]
front=front.replace(STEM+'_1.tex',STEM+'_2.tex')
front=front.replace('\\usepackage{needspace}',r'\usepackage{needspace}\usepackage{varwidth}'+'\n'+r'\newcommand{\CreditDescription}[1]{\begin{varwidth}[t]{.72\linewidth}\raggedright#1\end{varwidth}}')
front=front.replace('Each original question','Each alternate question')
out=front
titles=["Young adults' grocery budgets","Young adults' phone costs",'Create an integrated scenario from scratch']
tasks=[('C1 Task 1','cOneA','c1a'),('C1 Task 2','cOneB','c1b'),('C2 Task 1','cTwoA','c2a'),('C2 Task 2','cTwoB','c2b'),('C2 Task 3','cTwoC','c2c')]
for qi,(d,prompt,title) in enumerate(zip(new,prompts,titles),1):
    points=[2,2,1,2,1] if qi<3 else [3,3,2,2,2]
    out+='\\sectionScored{'+title+'}{C1-\\sml{'+str(4 if qi<3 else 6)+'}\\quad C2-\\sml{'+str(4 if qi<3 else 6)+'}}{sec:p'+str(qi)+'}\n\n'
    out+='\\textbf{Alternate shared description}\\score{'+str(sum(points))+' overall}\n\n'+prompt.replace('\\examtable','\\keytable')+'\n\nComplete all five \\textbf{General tasks for every problem} above.\n'
    out+='\\begin{enumerate}[label=(\\alph*),itemsep=6pt]\n'
    for (name,macro,label),pt in zip(tasks,points): out+='\\item \\hyperref[sol:p'+str(qi)+label+']{\\textbf{'+name+'}}. \\'+macro+'\\sscore{\\sml{'+str(pt)+'}}\n'
    out+='\\end{enumerate}\n\\secInicio[][sec:p'+str(qi)+']\n\\clearpage\n'
    if qi==3:
        out+='\\textbf{One valid example of a student-created scenario (hypothetical).}\n'+example+'\n'
        ds=[d[k]*((d['n']-1)/d['n']).sqrt() for k in ['sa','sb']]
        out+=f'\\textbf{{Validity of the construction.}} For a 144-value sample, take 72 values at $m-d$ and 72 at $m+d$, where $d=s\\sqrt{{143/144}}$. This has mean $m$ and sample SD $s$. The offsets are approximately {ds[0]:.4f} and {ds[1]:.4f}, below the means 64 and 72, so all prices can be positive. Reusable-container labels can independently be assigned to 36 and 90 observations. The large remaining population can accommodate both samples and the stated mean and spread. Students need not submit raw observations. Other coherent settings and datasets are equally acceptable.\n\\secInicio[][sec:p3]\n\\clearpage\n'
    for ti,((name,macro,label),pt) in enumerate(zip(tasks,points)):
        out+='\\taskprompt{'+name+'}{'+str(pt)+'}{\\'+macro+'}\n\\worked{'+name+' \\score{'+str(pt)+'}}{sol:p'+str(qi)+label+'}\n\n'
        out+=work(d,qi,ti)
        out+=rubric(rubrics[0 if qi<3 else 1][ti])
        out+='Accept equivalent valid methods and consistent follow-through after arithmetic errors. Do not penalize the same arithmetic error repeatedly.\n'
        if ti==4: out+='Do not award the interpretation component for assigning nominal probability to the fixed mean in an already calculated interval.\n'
        out+='\\secInicio[][sec:p'+str(qi)+']\n\\clearpage\n'
out+=r'\textbf{Whole-exam scoring check.} C1: $4+4+6=14$; C2: $4+4+6=14$; overall: $8+8+12=28$. Pass each criterion independently with at least 4 out of 14 points from this exam. Scores never transfer. Construction validity is assessed within Question 3 task marks, with no bonus. Other internally consistent scenarios earn corresponding credit.'+'\n'+r'\end{document}'+'\n'
collision_check()
with (DEST/(STEM+'_solution_2.tex')).open('x',encoding='utf8',newline='\n') as f: f.write(out)
# All worked tasks and their numerical comparison are checked before deriving the exam.
for prompt in prompts: assert prompt.replace('\\examtable','\\keytable') in out
student=head+q1+q2+q3
for prompt in prompts: assert prompt in student
with (DEST/(STEM+'_2.tex')).open('x',encoding='utf8',newline='\n') as f: f.write(student)
for rel,h in baseline.items(): assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==h,rel
(TMP/'questions.json').write_text(json.dumps(prompts,indent=2),encoding='utf8')
print(json.dumps({'written':[str(p) for p in targets if p.suffix=='.tex'],'comparison_steps':len(audit),'preserved_artifacts':len(baseline)},indent=2))
