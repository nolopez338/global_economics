from pathlib import Path
from decimal import Decimal as D
from fractions import Fraction
import re, json, shutil, hashlib

root=Path(__file__).resolve().parents[2]
work=root/'tmp/c2-orthogonal-review'
dest=root/'book/grade11/term_2/1-practice_activities'
support=dest/'c2_support'; support.mkdir(exist_ok=True)
shutil.copy2(root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex',support/'practice_procedure_diagrams.tex')
source=(work/'original.tex').read_text(encoding='utf-8-sig')
def h(role,x): return '\\Ctwo'+role+'{'+str(x)+'}'
def m(s): return '$'+s+'$'
def f(v): return format(D(v),'f').rstrip('0').rstrip('.') if '.' in format(D(v),'f') else str(v)
def row(*cards):
    content=''.join(cards)
    if len(cards)==1:
        content=re.sub(r'\\PP(StageCard|Card)(?=\{)',r'\\PP\1[width=fit]',content)
    return '\\PPRow{\n'+content+'}\n'
def card(id,content,stage=None,fit=False):
    opts='[width=fit]' if fit else ''
    return ('\\PPStageCard'+opts+'{'+stage+'}' if stage else '\\PPCard'+opts)+'{'+id+'}{'+content+'}\n'
def edge(a,b): return '\\PPConnect{'+a+'}{'+b+'}{}\n'
def maptex(family,body,edges,mode='compact'):
    pairs=re.findall(r'\\PPConnect\{([^}]+)\}\{([^}]+)\}\{\}',edges)
    forks={a for a,b in pairs if sum(c==a for c,d in pairs)>1}
    joins={b for a,b in pairs if sum(d==b for c,d in pairs)>1}
    for a in forks:
        body+='\\coordinate (\\PPNode{'+a+'}-fork) at ($(\\PPNode{'+a+'}.south)+(0,-3mm)$);\n'
        body+='\\fill[gray!75] (\\PPNode{'+a+'}-fork) circle[radius=1pt];\n'
    for b in joins:
        body+='\\coordinate (\\PPNode{'+b+'}-join) at ($(\\PPNode{'+b+'}.north)+(0,3mm)$);\n'
        body+='\\fill[gray!75] (\\PPNode{'+b+'}-join) circle[radius=1pt];\n'
    for a,b in pairs:
        if b in joins:
            route='-- (\\PPNode{'+a+'}.south |- \\PPNode{'+b+'}-join) -- (\\PPNode{'+b+'}-join) --'
        elif a in forks:
            route='-- (\\PPNode{'+a+'}-fork) -- (\\PPNode{'+b+'}.north |- \\PPNode{'+a+'}-fork) --'
        else: continue
        edges=edges.replace(edge(a,b),'\\PPRoute{'+a+'}{'+b+'}{'+route+'}{}\n')
    return '\\begin{PracticeMap}[mode='+mode+']{'+family+'}\n'+body+edges+'\\end{PracticeMap}\n'
maps={}; placements=[]
def register(id,title,body,note='',link=''):
    note=re.sub(r'(?<!\\)%',r'\\%',note)
    if id.startswith('symbolic-'):
        note+=r'\par\hyperref[subsec:c2-written-procedure]{Return to the written practice procedure.}'
    maps[id]='\\CtwoMapBlock{'+title+'}{%\n'+body+'}{'+note+('\\par\\hyperref['+link+']{Return to the detailed explanation.}' if link else '')+'}'
    return '\\CtwoSummary{'+id+'}\n'

# Models and stage identities are shared; case data remain local to each map.
header=r'''% C2-only maps. Uses the unmodified portable v2.1 snapshot in this folder.
\input{c2_support/practice_procedure_diagrams.tex}
\PPDeclareFamily{c2-estimate}{
 \PPStage{inputs}{Identify quantities}
 \PPStage{se}{Calculate SE}
 \PPStage{settings}{Choose the cutoff}
 \PPStage{moe}{Calculate MoE}
 \PPStage{bounds}{State the interval}
 \PPStage{width}{Check full width}}
\PPDeclareFamily{c2-coverage}{
 \PPStage{evidence}{Read simulation evidence}
 \PPStage{count}{Count covering intervals}
 \PPStage{coverage}{Calculate observed coverage}
 \PPStage{error}{Compare with nominal confidence}}
\newsavebox{\CtwoSummaryBox}
\newcommand{\CtwoMapBlock}[3]{%
 \par\addvspace{3mm}\begingroup
 \begin{lrbox}{\CtwoSummaryBox}\begin{minipage}{\linewidth}
 \textbf{#1}\par\smallskip #2\par #3
 \end{minipage}\end{lrbox}%
 \Needspace{\dimexpr\ht\CtwoSummaryBox+\dp\CtwoSummaryBox+2\baselineskip\relax}%
 \noindent\usebox{\CtwoSummaryBox}\par\endgroup\addvspace{3mm}}
\newcommand{\CtwoSummary}[1]{\csname CtwoMap@#1\endcsname}
'''

units='minutes'
# Detailed estimate: independent sample-spread and confidence branches combine at MoE.
body=row(card('spread',m(h('SD',r'\sigma')+'='+h('SD',14))+ ' minutes; '+m(h('Size','n')+'='+h('Size',49))+' trips','inputs'),card('confidence',m(h('Confidence','C')+'='+h('Confidence','0.95'))+'; central normal area','inputs'))
body+=row(card('se',m(h('SE',r'\mathrm{SE}')+'='+h('SD',14)+r'/\sqrt{'+h('Size',49)+'}')+r'\\'+m('='+h('SE',2))+ ' minutes','se'),card('cutoff',m(h('Significance',r'\alpha')+'=1-'+h('Confidence','0.95')+'='+h('Significance','0.05'))+r'\\'+m(h('Significance',r'\alpha/2')+'='+h('Significance','0.025'))+r'\\'+m(h('Critical',r'z^*')+r'=\Phi^{-1}(0.975)\approx'+h('Critical','1.960')),'settings'))
body+=row(card('moe',m(h('MoE',r'\mathrm{MoE}')+'='+h('Critical','1.960')+r'\times'+h('SE',2)+'='+h('MoE','3.92'))+' minutes','moe',True))
body+=row(card('point',m(h('Point',r'\bar{x}')+'='+h('Point',40))+' minutes; point estimate of fixed unknown '+m(h('Mean',r'\mu')),'inputs'),card('bounds',m(h('Endpoint','L')+'='+h('Point',40)+'-'+h('MoE','3.92')+'='+h('Endpoint','36.08'))+r'\\'+m(h('Endpoint','U')+'='+h('Point',40)+'+'+h('MoE','3.92')+'='+h('Endpoint','43.92')),'bounds'))
body+=row(card('interval',m(r'\mathrm{CI}=['+h('Endpoint','36.08')+','+h('Endpoint','43.92')+']')+' minutes'+r'\\'+m(h('Width','W')+'='+h('Endpoint','43.92')+'-'+h('Endpoint','36.08')+'='+h('Width','7.84'))+' minutes','width',True))
edges=edge('spread','se')+edge('confidence','cutoff')+edge('se','moe')+edge('cutoff','moe')+edge('moe','bounds')+edge('point','bounds') # point is lateral: fix below
edges=edges.replace(edge('point','bounds'),r'\PPConnect[ppd/from anchor=east,ppd/to anchor=west]{point}{bounds}{}'+'\n')+edge('bounds','interval')
intro1=register('intro-estimate','Example 1 procedure map: from inputs to an interval',maptex('c2-estimate',body,edges,'detailed'),'Arrows supply quantities to a calculation. SE and the cutoff jointly determine MoE; the sample mean locates the interval. The interval contains 42 minutes.','subsec:c2-cycling-example')

def coverage_map(mu,unit,levels,total,counts,sums,mode='compact',extra=''):
    b=row(card('evidence',m(h('Mean',r'\mu_{\rm sim}')+'='+h('Mean',mu))+' '+unit+'; fixed in the simulation'+r'\\'+m(h('Coverage','N')+'='+h('Coverage',total))+' intervals per confidence level','evidence',True))
    cs=[];covs=[];errors=[];edges=''
    for j,(level,count,sm) in enumerate(zip(levels,counts,sums)):
        ident=str(j); percent=Fraction(count,total)*100; error=abs(percent-level)
        def frac(x): return str(x.numerator) if x.denominator==1 else r'\frac{'+str(x.numerator)+'}{'+str(x.denominator)+'}'
        cov=frac(percent); err=frac(error)
        cs.append(card('count'+ident,m(h('Confidence',str(level)+r'\%'))+r'\\'+m(h('Coverage',r'N_{\rm cover}')+'='+sm)+('' if sm==str(count) else r'\\'+m('='+h('Coverage',count))),'count'))
        covs.append(card('cov'+ident,m(h('Coverage',r'\mathrm{Cov}')+r'=\frac{'+h('Coverage',count)+'}{'+h('Coverage',total)+r'}\times100\%')+r'\\'+m('='+h('Coverage',cov+r'\%')),'coverage'))
        errors.append(card('error'+ident,m(h('Error',r'E_{\rm abs}')+r'=|'+h('Coverage',cov)+'-'+h('Confidence',level)+'|')+r'\\'+m('='+h('Error',err))+' percentage points','error'))
        edges+=edge('evidence','count'+ident)+edge('count'+ident,'cov'+ident)+edge('cov'+ident,'error'+ident)
    b+=row(*cs)+row(*covs)+row(*errors)
    return maptex('c2-coverage',b,edges,mode)
intro2=register('intro-coverage','Example 2 procedure map: repeated-sampling coverage',coverage_map(41,'minutes',[95],5,[4],['4'],'detailed'),'Count samples 1, 2, 4 and 5 because their endpoints enclose 41. Sample 3 misses: its lower endpoint is 41.08 minutes. Coverage is 80%; the absolute difference from 95% is 15 percentage points. Arrows carry the count into the rate and then the comparison.','subsec:c2-coverage-example')

# Symbolic estimate: preserve the two independent paths; mean joins at bounds.
b=row(card('spread',m(h('SD',r'\sigma')+'>0')+'; '+m(h('Size','n')+'>0')+' independent observations','inputs'),card('confidence',m('0<'+h('Confidence','C')+'<1')+'; chosen before sampling','inputs'))
b+=row(card('se',m(h('SE',r'\mathrm{SE}')+'='+h('SD',r'\sigma')+r'/\sqrt{'+h('Size','n')+'}'),'se'),card('cutoff',m(h('Significance',r'\alpha')+'=1-'+h('Confidence','C'))+r'\\'+m(h('Significance',r'\alpha/2')+'=(1-'+h('Confidence','C')+')/2')+r'\\'+m(h('Critical',r'z^*')+r'=\Phi^{-1}(1-'+h('Significance',r'\alpha/2')+')'),'settings'))
b+=row(card('moe',m(h('MoE',r'\mathrm{MoE}')+'='+h('Critical',r'z^*')+h('SE',r'\mathrm{SE}')),'moe',True))
b+=row(card('point',m(h('Point',r'\bar{x}'))+'; observed point estimate of '+m(h('Mean',r'\mu')),'inputs'),card('bounds',m(h('Endpoint','L')+'='+h('Point',r'\bar{x}')+'-'+h('MoE',r'\mathrm{MoE}'))+r'\\'+m(h('Endpoint','U')+'='+h('Point',r'\bar{x}')+'+'+h('MoE',r'\mathrm{MoE}')),'bounds'))
b+=row(card('interval',m(r'\mathrm{CI}=['+h('Endpoint','L')+','+h('Endpoint','U')+']')+r'\\'+m(h('Width','W')+'='+h('Endpoint','U')+'-'+h('Endpoint','L')+'=2'+h('MoE',r'\mathrm{MoE}')),'width',True))
symbolic=register('symbolic-estimate','Symbolic map: Tasks 1 and 2',maptex('c2-estimate',b,edges=''.join([edge('spread','se'),edge('confidence','cutoff'),edge('se','moe'),edge('cutoff','moe'),edge('moe','bounds'),r'\PPConnect[ppd/from anchor=east,ppd/to anchor=west]{point}{bounds}{}'+'\n',edge('bounds','interval')]),mode='symbolic'),'Use the written Tasks 1 and 2 above. All dimensional quantities retain the original measurement units. If reporting is requested, round L and U separately, then subtract the reported endpoints to obtain the reported width.','subsec:c2-cycling-example')
b=row(card('evidence',m(h('Mean',r'\mu_{\rm sim}'))+' known and fixed; simulated '+m(r'\mathrm{CI}_i=[L_i,U_i]')+' at a chosen '+m(h('Confidence','C')),'evidence'))
b+=row(card('counts',m(r'L_i\leq'+h('Mean',r'\mu_{\rm sim}')+r'\leq U_i')+' counts as coverage'+r'\\'+m(h('Coverage',r'N_{\rm cover}(C)'))+' covering intervals; '+m(h('Coverage','N(C)'))+' total intervals','count'))
b+=row(card('cov',m(h('Coverage',r'\mathrm{Cov}(C)')+r'=\frac{'+h('Coverage',r'N_{\rm cover}(C)')+'}{'+h('Coverage','N(C)')+r'}\times100\%'),'coverage',True))
b+=row(card('err',m(h('Error',r'E_{\rm abs}(C)')+r'=|'+h('Coverage',r'\mathrm{Cov}(C)')+'-'+h('Confidence','100C')+'|')+' percentage points','error',True))
symbolic+=register('symbolic-coverage','Symbolic map: Task 3',maptex('c2-coverage',b,edge('evidence','counts')+edge('counts','cov')+edge('cov','err'),'symbolic'),'The coverage and nominal confidence in the last subtraction are percentage numbers. Use one denominator per procedure; finite-run coverage need not equal long-run confidence.','subsec:c2-coverage-example')

data=[
 ('1',72,20,64,70,'thousand COP',[95],5,[4],['4']),
 ('2',145,42,144,148,'thousand COP',[90,99],150,[133,147],['150-17','150-3']),
 ('3',26,14,49,27,'minutes',[90],20,[16],['4+5+4+3']),
 ('compare-three',24,15,100,25,'minutes',[90,95,99],250,[219,237,247],['219','219+18','219+18+10']),
 ('advanced-a',18,6,36,19,'minutes',[95],5,[3],['3']),
 ('advanced-b',96,27,81,98,'thousand COP',[90,99],120,[111,118],['120-9','120-2']),
 ('advanced-c',32,12,64,33,'minutes',[90],25,[23],['5+4+5+4+5']),
 ('advanced-d',84,30,225,85,'thousand COP',[90,95,99],300,[266,286,297],['266','266+20','266+20+11'])]
zs={90:D('1.645'),95:D('1.960'),99:D('2.576')}
checks=[]
def info_map(x,sd,n,mu,unit,levels):
    se=D(sd)/D(n).sqrt()
    b=row(card('given',m(h('Point',r'\bar{x}')+'='+h('Point',x))+' '+unit+'; '+m(h('SD',r'\sigma')+'='+h('SD',sd))+' '+unit+r'\\'+m(h('Size','n')+'='+h('Size',n))+'; original '+m(h('Mean',r'\mu'))+' unknown; simulation '+m(h('Mean',r'\mu_{\rm sim}')+'='+h('Mean',mu))+' '+unit,'inputs'))
    b+=row(card('se',m(h('SE',r'\mathrm{SE}')+'='+h('SD',sd)+r'/\sqrt{'+h('Size',n)+'}='+h('SE',f(se)))+' '+unit,'se',True))
    # Settings are parallel, deliberately unconnected to SE: C does not determine SE.
    cs=[]
    for i,level in enumerate(levels):
        c=D(level)/100; alpha=1-c
        cs.append(card('setting'+str(i),m(h('Confidence','C')+'='+h('Confidence',f(c)))+r'\\'+m(h('Significance',r'\alpha')+'=1-'+h('Confidence',f(c))+'='+h('Significance',f(alpha)))+r'\\'+m(h('Significance',r'\alpha/2')+'='+h('Significance',f(alpha/2)))+r'\\'+m(h('Critical',r'z^*')+'='+h('Critical',str(zs[level]))),'settings'))
    b+=row(*cs)
    return maptex('c2-estimate',b,edge('given','se'))
def interval_map(x,sd,n,unit,levels,rounding=False):
    se=D(sd)/D(n).sqrt(); b=row(card('given',m(h('Point',r'\bar{x}')+'='+h('Point',x))+' '+unit+'; '+m(h('SE',r'\mathrm{SE}')+'='+h('SE',f(se)))+' '+unit,'inputs',True))
    ms=[];bounds=[];widths=[];es=''
    for j,level in enumerate(levels):
        z=zs[level]; moe=z*se; lo=D(x)-moe; hi=D(x)+moe; width=hi-lo; i=str(j)
        ms.append(card('moe'+i,m(h('Confidence',str(level)+r'\%'))+'; '+m(h('Critical',r'z^*')+'='+h('Critical',str(z)))+r'\\'+m(h('MoE',r'\mathrm{MoE}')+'='+h('Critical',str(z))+'('+h('SE',f(se))+')')+r'\\'+m('='+h('MoE',f(moe)))+' '+unit,'moe'))
        bounds.append(card('bounds'+i,m(h('Endpoint','L')+'='+h('Point',x)+'-'+h('MoE',f(moe)))+r'\\'+m('='+h('Endpoint',f(lo)))+r'\\'+m(h('Endpoint','U')+'='+h('Point',x)+'+'+h('MoE',f(moe)))+r'\\'+m('='+h('Endpoint',f(hi)))+r'\\'+m(r'\mathrm{CI}=['+h('Endpoint',f(lo))+','+h('Endpoint',f(hi))+']')+' '+unit,'bounds'))
        widths.append(card('width'+i,m(h('Width','W')+'='+h('Endpoint',f(hi))+'-'+h('Endpoint',f(lo)))+r'\\'+m('=2('+h('MoE',f(moe))+')='+h('Width',f(width)))+' '+unit,'width'))
        es+=edge('given','moe'+i)+edge('moe'+i,'bounds'+i)+edge('bounds'+i,'width'+i)
        checks.append(dict(x=x,sd=sd,n=n,level=level,se=f(se),moe=f(moe),L=f(lo),U=f(hi),W=f(width)))
    b+=row(*ms)+row(*bounds)+row(*widths)
    return maptex('c2-estimate',b,es)

for key,x,sd,n,mu,unit,levels,total,counts,sums in data:
    base='c2-'+key
    summaries=[
       register(base+'-a','Task 1 summary: quantities, SE and settings',info_map(x,sd,n,mu,unit,levels),'The sample mean estimates the original unknown mean. The separate simulation mean is used only to check coverage. Confidence settings do not change SE.','subsec:c2-cycling-example'),
       register(base+'-b','Task 2 summary: intervals and widths',interval_map(x,sd,n,unit,levels),'Each column keeps its confidence level. Arrows propagate the shared inputs into MoE, then endpoints and width. All intervals estimate the original unknown mean.','subsec:c2-cycling-example'),
       register(base+'-c','Task 3 summary: counts, coverage and absolute error',coverage_map(mu,unit,levels,total,counts,sums),'Equality at either endpoint counts as coverage. These finite-run results do not assign probabilities to realized intervals.'+(' First ten: 9/10 = 90%, error 0 percentage points. Final fifteen: 14/15 gives about 93.33%, error about 3.33 percentage points; sampling variation can explain the difference.' if key=='advanced-c' else ''),'subsec:c2-coverage-example')]
    for suffix,insert in zip('abc',summaries):
        label='sol:'+base+'-'+suffix
        start=source.index('\\label{'+label+'}')
        nav=source.index(r'\par\vspace{3mm}\secInicio',start)
        source=source[:nav]+insert+source[nav:]
        placements.append({'map':base+'-'+suffix,'after_reasoning':label,'before':'secInicio'})

# Summaries for each independently explained investigation, including the partial
# stages without a return arrow (Steps 1 and 3).
comp=[]
b=row(card('given',m(h('SD',r'\sigma')+'='+h('SD',14))+' minutes; '+m(h('Size','n')+'='+h('Size',49))+' trips','inputs',True))+row(card('se',m(h('SE',r'\mathrm{SE}')+'='+h('SD',14)+r'/\sqrt{'+h('Size',49)+'}=14/7='+h('SE',2))+' minutes','se',True))
comp.append(register('cycling-se','Step 1 summary: spread of sample means',maptex('c2-estimate',b,edge('given','se')),'SE is the spread of repeated sample means, not the observed error.'))
b=row(card('c',m(h('Confidence','C')+'='+h('Confidence','0.95')),'inputs',True))+row(card('alpha',m(h('Significance',r'\alpha')+'=1-'+h('Confidence','0.95')+'='+h('Significance','0.05'))+r'\\'+m(h('Significance',r'\alpha/2')+'='+h('Significance','0.025')),'settings',True))+row(card('z',m(r'1-'+h('Significance','0.025')+'=0.975')+r'\\'+m(h('Critical',r'z^*')+r'=\Phi^{-1}(0.975)\approx'+h('Critical','1.960')),'settings',True))
comp.append(register('cycling-cutoff','Step 2 summary: confidence sets the cutoff',maptex('c2-estimate',b,edge('c','alpha')+edge('alpha','z')),'The cutoff has no measurement units; each tail has area 0.025.'))
comp.append(register('cycling-interval','Step 3 summary: the cycling interval',interval_map(40,14,49,'minutes',[95]),'The fixed mean either lies in this interval or does not; 95% describes the method.'))
comp.append(register('cycling-levels','Step 4 summary: compare the same sample',interval_map(40,14,49,'minutes',[90,95,99]),'At 99%, reported endpoints 34.85 and 45.15 give reported width 45.15 - 34.85 = 10.30 minutes. At 90% and 95%, reported widths remain 6.58 and 7.84 minutes. The calculated intervals above are nested.'))
comp.append(register('cycling-coverage','Step 5 summary: five repeated cycling intervals',coverage_map(41,'minutes',[95],5,[4],['4']),'Samples 1, 2, 4 and 5 cover; sample 3 misses since 41.08 > 41 minutes. The observed rate is 15 percentage points below nominal confidence.'))
b=row(card('spread',r'\textbf{B: vary spread}\\'+m(h('Size','n')+'='+h('Size',49))+'; '+m(h('Critical',r'z^*')+'='+h('Critical','1.960'))+r'\\'+m(h('SD',r'\sigma')+': '+h('SD',14)+r'\ \text{or}\ '+h('SD',28))+' minutes','inputs'),card('size',r'\textbf{D: vary sample size}\\'+m(h('SD',r'\sigma')+'='+h('SD',14))+' minutes; '+m(h('Critical',r'z^*')+'='+h('Critical','1.960'))+r'\\'+m(h('Size','n')+': '+h('Size',49)+r'\ \text{or}\ '+h('Size',196)),'inputs'))
b+=row(card('seB',m(h('SE',r'\mathrm{SE}')+'=14/7='+h('SE',2))+r'\\'+m(r'\text{or }28/7='+h('SE',4))+' minutes','se'),card('seD',m(h('SE',r'\mathrm{SE}')+'=14/7='+h('SE',2))+r'\\'+m(r'\text{or }14/14='+h('SE',1))+' minutes','se'))
b+=row(card('moeB',m(h('MoE',r'\mathrm{MoE}')+'=1.960(2)='+h('MoE','3.92'))+r'\\'+m(r'\text{or }1.960(4)='+h('MoE','7.84'))+' minutes','moe'),card('moeD',m(h('MoE',r'\mathrm{MoE}')+'=1.960(2)='+h('MoE','3.92'))+r'\\'+m(r'\text{or }1.960(1)='+h('MoE','1.96'))+' minutes','moe'))
comp.append(register('cycling-sensitivity','Step 6 summary: two separate changes',maptex('c2-estimate',b,edge('spread','seB')+edge('size','seD')+edge('seB','moeB')+edge('seD','moeD')),'Doubling population SD doubles MoE. Quadrupling sample size halves MoE. The two columns are separate comparisons.'))
b=row(card('se',m(h('SE',r'\mathrm{SE}')+'=14/7='+h('SE',2))+' minutes; same sample'+r'\\'+m(h('Confidence','C')+r'\in\{0.90,0.95,0.99\}'),'inputs',True))
cs=[]; ms=[]; es=''
for i,lev in enumerate([90,95,99]):
    c=D(lev)/100; z=zs[lev]
    cs.append(card('z'+str(i),m(h('Confidence','C')+'='+h('Confidence',f(c)))+r'\\'+m('(1+'+f(c)+')/2='+f((1+c)/2))+r'\\'+m(h('Critical',r'z^*')+r'\approx'+h('Critical',str(z)))+r'\\'+m(h('SE',r'\mathrm{SE}')+'='+h('SE',2))+' minutes, unchanged','settings'))
    ms.append(card('m'+str(i),m(h('MoE',r'\mathrm{MoE}')+'='+h('Critical',str(z))+'('+h('SE',2)+')')+r'\\'+m('='+h('MoE',f(z*2)))+' minutes','moe'))
    # SE uses exterior corridor to avoid pretending that it determines z*.
    es+=edge('se','z'+str(i))+edge('z'+str(i),'m'+str(i))
b+=row(*cs)+row(*ms)
# Shared SE is stated, not connected through the cutoff cards; dependence is
# explicitly present in the MoE formulas. Avoid unnecessary cross-group edges.
comp.append(register('cycling-confidence','Step 7 summary: change confidence with SE fixed',maptex('c2-estimate',b,es),'Each MoE uses the shared SE of 2 minutes and its own cutoff. The multipliers are rounded to three decimals; the graph uses numerical inverse-normal values. No finite cutoff gives 100% confidence.'))

# Insert after the full reasoning of each step, before its return navigation or
# the next clearpage when that step has no navigation.
for step,insert in reversed(list(enumerate(comp,1))):
    start=source.index('\\subsubsection*{Step '+str(step)+'.')
    end=source.find('\\subsubsection*{Step '+str(step+1)+'.',start) if step<7 else source.index('\\section{General Worked Problems --- Repeated',start)
    chunk=source[start:end]
    nav=chunk.rfind(r'\par\vspace{3mm}\secInicio')
    pos=start+nav if nav>=0 else start+chunk.rfind(r'\clearpage')
    source=source[:pos]+insert+source[pos:]
    placements.append({'map':'cycling-'+str(step),'after_reasoning':'Step '+str(step),'before':'navigation or next step'})

# Remove only the two introductory layout wrappers, allowing a full-size map to
# start on the following page without boxing the entire example and map.
intro_end=source.index(r'\section{Notation Reference and Practice Procedure}')
intro=source[:intro_end]
intro=intro.replace(r'\noindent\begin{minipage}{\linewidth}'+'\n'+r'\subsection{Example',r'\subsection{Example')
intro=intro.replace(r'\end{minipage}\par',r'\clearpage')
source=intro+source[intro_end:]
for label,insert in [('subsec:c2-cycling-example',intro1),('subsec:c2-coverage-example',intro2)]:
    start=source.index('\\label{'+label+'}')
    pos=source.index(r'\par\vspace{3mm}\secInicio',start)
    source=source[:pos]+insert+source[pos:]
    placements.append({'map':label,'after_reasoning':label,'before':'secInicio'})
pos=source.index(r'\subsection{Observed coverage and the fixed mean}')
source=source[:pos]+symbolic+'\n'+source[pos:]
source=source.replace(r'\subsection{Practice procedure}',r'\subsection{Practice procedure}'+'\n'+r'\label{subsec:c2-written-procedure}')
source=source.replace(r'\CoordinatedTermTwoPalette',r'\CoordinatedTermTwoPalette'+'\n'+r'\input{c2_support/C2_procedure_maps.tex}')
source=source.replace(r'\input{c2_support/C2_procedure_maps.tex}',r'\input{c2_support/C2_procedure_maps.tex}'+'\n% C2-only reuse of the existing finite-shrink longtable compatibility fix.\n'+r'\HighlightViewerLongtableFix')
# All annotation leaders: vertical departure, reserved low channel, vertical
# entry into the tail. The mathematical normal curve itself stays authentic.
for name,x,y,channel in [('left tail','-2.18','0.017','0.065'),('right tail','2.18','0.017','0.065'),('lt','-2.3','.015','0.065'),('rt','2.3','.015','0.065')]:
    old=r'\draw[->] ('+name+r'.south) -- (axis cs:'+x+','+y+');'
    new=r'\draw[draw=gray!75,line width=.35pt,-{Stealth[length=4pt]},sharp corners,line join=miter] ('+name+r'.south) -- ('+name+r'.south |- {axis cs:'+x+','+channel+r'}) -- (axis cs:'+x+','+channel+r') -- (axis cs:'+x+','+y+');'
    assert old in source,old
    source=source.replace(old,new)
# No existing map is overwritten; source insertion identifiers are unique.
assert len(re.findall(r'\\CtwoSummary\{',source))==35
(work/'draft.tex').write_text(source)
assert source.count(r'\begin{minipage}')==source.count(r'\end{minipage}'), (source.count(r'\begin{minipage}'),source.count(r'\end{minipage}'))
for id,body in maps.items():
    header+='\n\\expandafter\\newcommand\\csname CtwoMap@'+id+'\\endcsname{%\n'+body+'}\n'
(support/'C2_procedure_maps.tex').write_text(header,encoding='utf-8')
(dest/'G11_T2_L1_C2_practice.tex').write_text(source,encoding='utf-8')
(work/'placement-inventory.json').write_text(json.dumps(placements,indent=2))
(work/'calculation-checks.json').write_text(json.dumps(checks,indent=2))
print('Wrote',len(maps),'maps;',len(checks),'interval cases checked with decimal arithmetic')
