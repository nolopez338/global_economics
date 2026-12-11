from models import *
from decimal import Decimal, localcontext, ROUND_HALF_UP
WORK=Path(__file__).parent
def hl(role,s):return '\\'+{'v':'GTenHLValue','o':'GTenHLOutcome','s':'GTenHLSecond','c':'GTenHLThird','p':'GTenHLProbability','f':'HLCumulativeProbability','a':'GTenHLParameter'}[role]+'{'+str(s)+'}'
def V(s):return hl('v',s)
def O(s):return hl('o',s)
def S(s):return hl('s',s)
def C(s):return hl('c',s)
def P(s):return hl('p',s)
def H(s):return hl('f',s)
def A(s):return hl('a',s)
def ftex(x):
    x=F(x)
    return str(x.numerator) if x.denominator==1 else rf'\frac{{{x.numerator}}}{{{x.denominator}}}'
def pf(x):return P(ftex(x))
def hf(x):return H(ftex(x))
def dec(x):
    d=F(x).denominator
    for p in [2,5]:
        while d%p==0:d//=p
    with localcontext() as ctx:
        ctx.prec=30
        value=Decimal(F(x).numerator)/Decimal(F(x).denominator)
        if d==1:
            ds=format(value,'f').rstrip('0').rstrip('.') if '.' in format(value,'f') else format(value,'f')
            ps=format(value*100,'f').rstrip('0').rstrip('.') if '.' in format(value*100,'f') else format(value*100,'f')
            return '='+P(ds)+'='+P(ps+r'\%')
        return r'\approx'+P(str(value.quantize(Decimal('.0001'),rounding=ROUND_HALF_UP)))+r'\quad('+P(str((value*100).quantize(Decimal('.01'),rounding=ROUND_HALF_UP))+r'\%')+')'
def pm(arg='x'):return P('p_X(')+V(arg)+P(')')
def cdf(arg='x'):return H('F_X(')+V(arg)+H(')')
def event(e):return P('P(')+V('X')+{'exactly':'=','less than':'<','at least':r'\geq'}[e['op']]+V(e['bound'])+P(')')
def m(s):return '$'+s+'$'
def tbl(headers,rows,spec=None):
    spec=spec or '@{}'+'c'*len(headers)+'@{}'
    return '\\begin{center}\n\\begin{tabular}{'+spec+'}\\toprule\n'+' & '.join(headers)+r'\\\midrule'+'\n'+''.join(' & '.join(row)+r'\\[3pt]'+'\n' for row in rows)+'\\bottomrule\n\\end{tabular}\n\\end{center}\n'
def macro(name,content):return '\\newcommand{\\'+name+'}{%\n'+content.strip()+'\n}\n\n'
def inv(name):return '\\'+name+'\n'
def answer(name,wide=False):
    box='\\RequiredResultBox{\\'+name+'}\n'
    return ('{\\ExamSolutionSetup{result fraction=.96}\n'+box+'}\n') if wide else box
def annotate(desc,q):
    # Spans replace only visual treatment. A plain-text equivalence assertion
    # below protects all wording, punctuation, givens and conditions.
    saved={}
    def protect(role,value):
        token=f'ZZTOKEN{len(saved)}ZZ';saved[token]=hl(role,value);return token
    def sub(pattern,role,flags=0):
        nonlocal desc
        desc=re.sub(pattern,lambda z:protect(role,z[0]),desc,flags=flags)
    # Probability lists and the six likelihood comparisons.
    desc=re.sub(r'(probabilities[^.]*? are )([\d., and]+)(, respectively)',lambda z:z[1]+re.sub(r'\d+(?:\.\d+)?',lambda a:protect('p',a[0]),z[2])+z[3],desc)
    sub(r'\b(?:\d+ times as likely as|twice as likely as|three times as likely as|as likely as)\b','p')
    # Monetary lists and individual amounts; keep each unit apart from support.
    desc=re.sub(r'((?:\d+,? |and )+)(USD)',lambda z:re.sub(r'\b\d+\b',lambda a:protect('v',a[0]),z[1])+protect('v',z[2]),desc)
    sub(r'\b\d+ USD\b','v')
    sub(r'\bno money\b','v')
    for r in sorted(q['rows'],key=lambda r:-len(r['name'])):
        name=r['name'].split(': ',1)[-1]
        if q['n'] in [3,4] or q['n']==5:
            sub(r'\b'+re.escape(name)+r'\b','o',re.I)
    if q['n']==5:sub(r'\b[A-G]\b','o')
    for phrase in ['mutually exclusive and exhaustive','mutually exclusive','exhaustive','physically distinct','uniformly without replacement','independent','independently','Ignore selection order','First add','Then add one','otherwise add no bonus','otherwise add no incentive','Finally','at least one','deducted once','no other receipts or costs','no other adjustments','No other payments or deductions apply','No other charges apply','no additional payments apply','do not assume equal likelihood','face value','exactly one']:
        sub(r'\b'+re.escape(phrase)+r'\b','c',re.I)
    # Other unassigned numerals are counts or trial identifiers.
    sub(r'\b\d+(?:\.\d+)?\b','s')
    sub(r'\b(?:three|two|eight|seven|nine|one)\b','s',re.I)
    for token,replacement in saved.items():desc=desc.replace(token,replacement)
    assert plain(desc)==q['description']
    return desc
def definition(q):
    text=q['definition'].replace('’',"'")
    parts=re.split(r'( from | for )',text,maxsplit=1)
    text=V(parts[0])+''.join(parts[1:])
    return '\\KeyVariable{'+text+'}{'+m(V('S_X')+r'=\{'+','.join(V(x) for x in q['support'])+r'\}')+'}\n'
def pmftable(q):
    s=tbl([m(V('x'))+' ('+V('USD')+')',m(pm())],[[m(V(x)),m(pf(p))] for x,p in q['pmf'].items()])
    return s+m(pm()+'='+P(0))+' for all other '+m(V('x'))+'.\n'
def mapping(q):
    n=q['n'];rows=q['rows'];s=definition(q)
    if n<=2:return s
    if n==6:
        z,lo,lv,hv,bonus,cap,d=[q[k] for k in ['z','lo','lv','hv','bonus','cap','denominator']]
        s+=m(O('(a,b,c)'))+' counts items worth '+V(0)+', '+V(lv)+' and '+V(hv)+' '+V('USD')+', respectively.\n'
        s+=m(C(r'a+b+c=3'))+', '+m(C(r'0\leq a\leq '+str(z)))+', '+m(C(r'0\leq b\leq '+str(lo)))+' and '+m(C(r'0\leq c\leq2'))+'.\n'
        s+=m(S('D')+'='+S(rf'\binom{{{z+lo+2}}}{{3}}')+'='+S(d))+' equally likely physical subsets; each has probability '+m(pf(F(1,d)))+'.\n'
        s+=m(S('N'))+' is a subset count, '+m(S('Y'))+' the uncapped adjusted amount, and '+m(V('X'))+' the final payment. All monetary columns are in '+V('USD')+'.\n'
        s+=tbl([m(O('(a,b,c)')),m(S('N')),m(P('P(')+O('(a,b,c)')+P(')')),'Face sum','Bonus',m(S('Y')),m(V('X'))],[[m(O(r['name'])),m(S(r['count'])),m(pf(r['p'])),m(V(r['face'])),m(V(r['bonus'])),m(S(r['y'])),m(V(r['x']))] for r in rows],'@{}c r c r r r r@{}')
    elif n==5:
        s+=m(O(r'\Omega')+r'=\{'+O('A,B,C,D,E,F,G')+r'\}')+'; '+m(A('a')+'='+P('P(')+O('A')+P(')')+'='+pf(F(1,q['denominator'])))+'.\n'
        s+=tbl(['Named outcome and meaning',m(P('P(')+O(r'\omega')+P(')')),m(V('X'))+' ('+V('USD')+')'],[[O(r['name']),m(pf(r['p'])),m(V(r['x']))] for r in rows],'@{}>{\\raggedright\\arraybackslash}p{.62\\linewidth}c r@{}')
    else:
        s+=tbl(['Category',m(P('P(')+O(r'\omega')+P(')')),m(V('X'))+' ('+V('USD')+')'],[[O(r['name']),m(P(str(float(r['p'])))+'='+pf(r['p'])),m(V(r['x']))] for r in rows],'@{}l c r@{}')
    return s
def outcomes(q):
    if q['n']==1:
        meaning=('kept','cancelled') if q['symbols'][0]=='K' else ('success','failure')
        s=m(O(q['symbols'][0]))+' = '+O(meaning[0])+', '+m(O(q['symbols'][1]))+' = '+O(meaning[1])+'. Order: trials 1, 2, 3 as stated in the original scenario.\n'
    else:s='Order: source 1, then source 2, as stated in the original scenario; each pair records amounts in '+V('USD')+'.\n'
    return s+tbl(['Ordered outcome',m(P('P(')+O(r'\omega')+P(')')),m(V('X'))+' ('+V('USD')+')'],[[m(O(r['name'])),m(pf(r['p'])),m(V(r['x']))] for r in q['rows']])
def limits(q):return min(q['support'])-2,max(q['support'])+2
def graph(q,kind):
    n=q['n'];xmin,xmax=limits(q);ticks=','.join(map(str,q['support']))
    # A monetary position is never replaced by an ordinal category position.
    if kind=='pmf':
        opts='keyaxis,width=\\dimexpr\\linewidth-22pt\\relax,height=4.6cm,'+f'xmin={xmin},xmax={xmax},ymin=0,ymax=.7,xtick={{{ticks}}},'+r'xticklabel style={rotate=45,anchor=north east},ylabel={$'+pm()+r'$},yticklabel={$'+P(r'\pgfmathprintnumber{\tick}')+'$}'
        step=min(b-a for a,b in zip(q['support'],q['support'][1:]))*.14
        code='\n'.join(r'\draw[fill=keyMassFill,draw=keyMassColor] (axis cs:'+f'{x-step:g},0) rectangle (axis cs:{x+step:g},{p});' for x,p in q['pmf'].items())
    else:
        opts='keyaxis,width=\\dimexpr\\linewidth-28pt\\relax,height=5cm,'+f'xmin={xmin},xmax={xmax},ymin=-.07,ymax=1.1,xtick={{{ticks}}},'+r'xticklabel style={rotate=45,anchor=north east},ytick={0,.25,.5,.75,1},ylabel={$'+cdf()+r'$},yticklabel={$'+H(r'\pgfmathprintnumber{\tick}')+'$}'
        code=inv(f'Q{roman(n)}CDFSteps')
    return '\\begin{center}\\begin{tikzpicture}\n\\begin{axis}['+opts+']\n'+code+'\n\\end{axis}\\end{tikzpicture}\\end{center}\n'
def steps(q):
    xs=q['support'];cs=q['cdf'];xmin,xmax=limits(q)
    s=rf'\addplot[keyStep,<-] coordinates {{({xmin},0)({xs[0]},0)}};'+'\n'
    for x,nxt,y in zip(xs,xs[1:],cs):s+=rf'\addplot[keyStep] coordinates {{({x},{y})({nxt},{y})}};'+'\n'
    s+=rf'\addplot[keyStep,->] coordinates {{({xs[-1]},1)({xmax},1)}};'+'\n'
    for style,heights in [('keyExcluded',[F(0)]+cs[:-1]),('keyIncluded',cs)]:s+='\\addplot['+style+'] coordinates {'+''.join(f'({x},{y})' for x,y in zip(xs,heights))+'};\n'
    return s
def interval(q,i):
    xs=q['support']
    if i==0:return V('x')+'<'+V(xs[0])
    if i==len(xs):return V('x')+r'\geq'+V(xs[-1])
    return V(xs[i-1])+r'\leq '+V('x')+'<'+V(xs[i])
def cdfpair(q):
    rows=[[m(interval(q,i)),m(hf(p))] for i,p in enumerate([F(0)]+q['cdf'])]
    table=tbl(['Cutoff interval',m(cdf())],rows,'@{}l r@{}')
    fn='\\[\\begin{gathered}\n'+cdf()+'=\\\\[4pt]\n\\begin{cases}\n'+''.join(hf(p)+', & '+interval(q,i)+r',\\[4pt]'+'\n' for i,p in enumerate([F(0)]+q['cdf']))+'\\end{cases}\n\\end{gathered}\\]\n'
    return 'CDF: '+m(cdf()+'='+P('P(')+V('X')+r'\leq '+V('x')+P(')'))+'; cutoffs '+m(V('x'))+' in '+V('USD')+'.\n\\ExamResultPair[.47]{%\n'+table+'}{%\n'+fn+'}\n'
def interpretations(q):
    s=''
    for j,e in enumerate(q['events']):
        if len(q['events'])>1:s+='\\textbf{('+['i','ii'][j]+')} '
        s+=m(event(e)+'='+pf(e['p'])+dec(e['p']))+'.\n\\par\n'
        s+='The '+q['definition'].replace('’',"'")+' is '+C(e['op'])+' '+V(e['bound'])+' '+V('USD')+' with probability '+m(pf(e['p']))+'.\n'
        if q['n']<=2:
            names=[r['name'] for r in q['rows'] if r['x']==e['bound']]
            s+='This occurs exactly for '+', '.join(m(O(a)) for a in names)+'.\n'
        s+='\\par\\smallskip\n'
    return s
def roman(n):return ['I','II','III','IV','V','VI'][n-1]
def payloads(q):
    n=q['n'];prefix='Q'+roman(n);s=''
    if n<=2:
        s+=macro(prefix+'Definition',mapping(q))
        s+=macro(prefix+'Outcomes',outcomes(q))
        s+=macro(prefix+'PMFTable',pmftable(q))
        s+=macro(prefix+'Distribution',rf'\ExamResultPair[.56]{{\{prefix}Outcomes}}{{\{prefix}PMFTable}}')
    else:
        s+=macro(prefix+'Mapping',mapping(q))
        s+=macro(prefix+'PMFTable',pmftable(q))
        s+=macro(prefix+'PMFGraph',graph(q,'pmf'))
        s+=macro(prefix+'Distribution',rf'\ExamResultPair[.36]{{\{prefix}PMFTable}}{{\{prefix}PMFGraph}}')
        s+=macro(prefix+'CDFSteps',steps(q))
        s+=macro(prefix+'CDFPair',cdfpair(q))
        s+=macro(prefix+'CDFGraph',graph(q,'cdf'))
    s+=macro(prefix+'Interpretations',interpretations(q))
    return s
def step(n,t):return '\\KeyStep{'+str(n)+'}{'+t+'}\n'
def unit(s):return '\\par\\noindent\\begin{minipage}{\\linewidth}\n'+s+'\\end{minipage}\\par\\smallskip\n'
def rubric(t):return '\\begin{ProposedPartialCredit}\n\\ExamCreditTable{'+t['total']+'}{%\n'+t['rubric'].strip()+'\n}\n\\end{ProposedPartialCredit}\n'
def nav(q):return '\\par\\smallskip\\hyperref[sec:q'+str(q['n'])+']{Original description}\\quad\\hyperref[sum:q'+str(q['n'])+']{Summarized answer}\n\\secInicio[][sec:q'+str(q['n'])+']\n\n'
def heading(q,t):
    n=q['n'];total=q['tasks'][t-1]['total'];key=roman(n)
    # Original identifiers: (a),(b),(c) for Q1--2; Task 1, Task 2,
    # Task 3 (c) for Q3--6. Preserve source spellings rather than renumber.
    ident='Task '+str(t)+((' ('+'abc'[t-1]+')') if n<=2 or t==3 else '')
    title= ['Random variable, units and support','Probability Mass Function (PMF)','Specific probability'][t-1] if n<=2 else ['Variable, outcome mapping and PMF','Cumulative Distribution Function (CDF)','Cumulative and complementary probabilities'][t-1]
    return '\\ExamTaskHeading{'+ident+' --- '+title+' \\score{'+total+'}}\n\\label{sol:q'+str(n)+'t'+str(t)+'}\n\\noindent\\textbf{\\boldmath '+q['tasks'][t-1]['instruction']+'}\\par\\nopagebreak\n\n'
def grouped_work(q):
    rows=[]
    for x,p in q['pmf'].items():
        rs=[r for r in q['rows'] if r['x']==x]
        names=[r.get('letter',r['name']) for r in rs]
        sums='+'.join(pf(r['p']) for r in rs)
        rows.append([', '.join(m(O(name)) if q['n']<=2 or q['n']>=5 else O(name) for name in names),m(V(x)),m(pm(x)+'='+sums)+'\\newline'+m('='+pf(p)+dec(p))])
    return 'Add probabilities of distinct, mutually exclusive outcomes that yield the same monetary value. For a complete outcome '+m(O(r'\omega'))+',\n'+m(pm()+r'=\sum_{\omega:X(\omega)=x}P(\{\omega\})')+'.\n'+tbl(['Complete outcomes',m(V('x'))+' ('+V('USD')+')','Grouped probability'],rows,'@{}>{\\raggedright\\arraybackslash}p{.32\\linewidth}r >{\\raggedright\\arraybackslash}p{.53\\linewidth}@{}')
def pmfchecks(q,num):
    return step(num,'PMF checks (unscored).')+m('+'.join(pf(p) for p in q['pmf'].values())+'='+P(1))+'. All masses are nonnegative; '+m(pm()+'='+P(0))+' outside the numeric support, so gaps carry no mass.\n\\par\n'+r'\textbf{Scoring note.} These explanatory positivity and final PMF normalization checks carry no separate points; omitting them does not reduce the task score.'+'\n'
def q1task1(q):
    reward,cost=q['reward'],q['cost']
    s=answer('QIDefinition')+step(1,'Count the successful outcomes.')
    s+='Let '+m(S('N'))+' count '+('kept reservations' if q['symbols'][0]=='K' else 'successes, meaning the successful event stated in the scenario')+'. Then '+m(S('N')+r'\in\{'+S('0,1,2,3')+r'\}')+'.\n'
    s+=step(2,'Apply the monetary rule and deduct the fixed cost once.')+m(V('X')+'='+V(reward)+S('N')+'-'+V(cost))+'.\n'
    s+='\\par\\noindent\\begin{minipage}{\\linewidth}\n'+step(3,'Evaluate every feasible count.')+tbl([m(S('N')),'Calculation ('+V('USD')+')',m(V('X'))+' ('+V('USD')+')'],[[m(S(i)),m(V(reward)+'('+S(i)+')-'+V(cost)),m(V(reward*i-cost))] for i in range(4)])+'\\end{minipage}\\par\n'
    return s+'The four distinct results form the support. A negative net contribution means the fixed cost exceeds receipts.\n'
def q2task1(q):
    vals=q['values'];s=answer('QIIDefinition')+step(1,'List each source’s possible monetary outcomes.')
    s+='Each individual amount belongs to '+m(r'\{'+','.join(V(a) for a in vals)+r'\}')+', with units '+V('USD')+'.\n'
    s+=step(2,'Add the ordered amounts and retain distinct sums.')
    s+=tbl(['Ordered pair ('+V('USD')+')','Sum ('+V('USD')+')'],[[m(O(r['name'])),m(V(r['pair'][0])+'+'+V(r['pair'][1])+'='+V(r['x']))] for r in q['rows']])
    return s+'Repeated sums occur only once in the support; the ordering of the two sources remains part of each complete outcome.\n'
def ordered_work(q):
    s=step(1,'Organize the marginal probabilities.')
    if q['n']==1:
        a,b=q['symbols'];s+=m(O(a))+' denotes '+('kept' if a=='K' else 'success')+' and '+m(O(b))+' denotes '+('cancelled' if b=='C' else 'failure')+'. Preserve the original trial order.\n'
        s+=tbl(['Trial',m(P('P(')+O(a)+P(')')),m(P('P(')+O(b)+P(')'))],[[str(j+1),m(pf(p)),m('1-'+pf(p)+'='+pf(1-p))] for j,p in enumerate(q['trial_p'])])
        s+=step(2,'Enumerate ordered outcomes and multiply.')+'There are '+m(S(r'2^3=8'))+' complete ordered outcomes. Independence permits multiplication using each trial’s own probability; the outcomes are not equally likely.\n'
        rows=[]
        for r in q['rows']:
            fs=[p if b==0 else 1-p for p,b in zip(q['trial_p'],r['bits'])]
            rows.append([m(O(r['name'])),m(r'\cdot'.join(P(str(float(a))) for a in fs)),m(pf(r['p'])+dec(r['p'])),m(V(r['x']))])
        s+=tbl(['Ordered outcome','Probability calculation','Exact probability and equivalents',m(V('X'))+' ('+V('USD')+')'],rows)
        s+='Exhaustiveness: '+m(''.join('('+pf(p)+'+'+pf(1-p)+')' for p in q['trial_p'])+'='+P(1))+'.\n'
    else:
        s+='Each source has the three specified possible amounts; retain source 1 then source 2 order.\n'
        s+=tbl(['Source']+[V(a)+' '+V('USD') for a in q['values']],[[str(i+1)]+[m(pf(a)) for a in ps] for i,ps in enumerate(q['marginals'])])
        s+=step(2,'Enumerate ordered pairs and multiply.')+'There are '+m(S(r'3^2=9'))+' complete ordered outcomes. Independence permits products of the marginal probabilities; the ordered pairs are not equally likely.\n'
        rows=[]
        for r in q['rows']:
            a,b=r['pair'];f1=q['marginals'][0][q['values'].index(a)];f2=q['marginals'][1][q['values'].index(b)]
            rows.append([m(O(r['name'])),m(P(str(float(f1)))+r'\cdot'+P(str(float(f2)))),m(pf(r['p'])+dec(r['p'])),m(V(r['x']))])
        s+=tbl(['Ordered pair ('+V('USD')+')','Probability calculation','Exact probability and equivalents',m(V('X'))+' ('+V('USD')+')'],rows)
        s+='Exhaustiveness: '+m(''.join('('+'+'.join(pf(a) for a in ps)+')' for ps in q['marginals'])+'='+P(1))+'. Reversing an ordered pair can preserve the amount while changing its probability.\n'
    s+=step(3,'Group outcomes by monetary value.')+grouped_work(q)+answer('Q'+roman(q['n'])+'Distribution')+pmfchecks(q,4)
    return s
def q5work(q):
    k,l,d=q['k'],q['l'],q['denominator'];ws=q['weights']
    s=step(1,'Express all seven probabilities using the baseline parameter.')
    s+='The sample space is '+m(O(r'\Omega')+r'=\{'+O('A,B,C,D,E,F,G')+r'\}')+'. Set '+m(A('a')+'='+P('P(')+O('A')+P(')'))+', the baseline outcome probability. It differs from the grouped zero-value mass '+m(pm(0))+'.\n'
    rows=[]
    rels=['Baseline',f'{k}P(A)',f'{l}P(A)',f'{k}P(B)','P(B)',f'{k}P(E)','P(F)']
    for r,w,rel in zip(q['rows'],ws,rels):
        rows.append([m(O(r['letter'])),rel if rel=='Baseline' else m(re.sub(r'P\(([A-G])\)',lambda z:P('P(')+O(z[1])+P(')'),rel)),m((str(w) if w!=1 else '')+A('a'))])
    s+=tbl(['Outcome','Supplied relationship','Expression in '+m(A('a'))],rows)
    s+=step(2,'Derive the probabilities by normalization (assessed).')
    s+='Exactly one of the seven exhaustive outcomes occurs, so\n\\[\\begin{aligned}\n'+'+'.join((str(w) if w!=1 else '')+A('a') for w in ws)+'&=1,\\\\\n'+str(d)+A('a')+'&=1,\\\\\n'+A('a')+'&='+pf(F(1,d))+'.\n\\end{aligned}\\]\n'
    s+=step(3,'Substitute and map every named outcome.')+answer('QVMapping')
    s+=step(4,'Group the seven outcomes into three monetary values.')+grouped_work(q)+answer('QVDistribution')+pmfchecks(q,5)
    s+=step(6,'Verify the six likelihood relationships (assessed).')
    pp=lambda o:P('P(')+O(o)+P(')')
    s+=tbl(['Relationship','Common-denominator numerator check'],[[m(pp('B')+'='+str(k)+pp('A')),m(P(f'{k}={k}(1)'))],[m(pp('C')+'='+str(l)+pp('A')),m(P(f'{l}={l}(1)'))],[m(pp('D')+'='+str(k)+pp('B')),m(P(f'{k*k}={k}({k})'))],[m(pp('E')+'='+pp('B')),m(P(f'{k}={k}'))],[m(pp('F')+'='+str(k)+pp('E')),m(P(f'{k*k}={k}({k})'))],[m(pp('G')+'='+pp('F')),m(P(f'{k*k}={k*k}'))]])
    s+='All six relationships hold. The normalization derivation and these relationship checks are assessed; the separate final PMF checks remain unscored.\n'
    return s
def q6work(q):
    z,lo,lv,hv,bonus,cap,d=[q[k] for k in ['z','lo','lv','hv','bonus','cap','denominator']]
    s=step(1,'Identify the physical subsets and feasible compositions.')
    s+='Label distinct items '+m(O(rf'Z_1,\ldots,Z_{{{z}}}'))+', '+m(O(rf'L_1,\ldots,L_{{{lo}}}'))+' and '+m(O('H_1,H_2'))+', worth '+V(0)+', '+V(lv)+' and '+V(hv)+' '+V('USD')+', respectively.\\par\nSelection is '+C('uniform')+' '+C('without replacement')+' and '+C('order is ignored')+'. Physical subsets are equally likely; compositions can represent different numbers of subsets.\n'
    s+=step(2,'Count subsets with combinations.')
    s+='The denominator is '+m(S('D')+'='+S(rf'\binom{{{z+lo+2}}}{{3}}')+'='+S(d))+'; every physical subset has probability '+m(pf(F(1,d)))+'.\n'
    s+='For a feasible composition '+m(O('(a,b,c)'))+', choose separately from the three value groups and multiply:\n\\['+S('N(')+O('(a,b,c)')+S(')')+'='+S(rf'\binom{{{z}}}a\binom{{{lo}}}b\binom2c')+r',\qquad '+P('P(')+O('(a,b,c)')+P(')')+r'=\frac{'+S('N(')+O('(a,b,c)')+S(')')+'}{'+S(d)+'}.\\]\n'
    s+=tbl([m(O('(a,b,c)')),'Subset count calculation'],[[m(O(r['name'])),m(S(rf'\binom{{{z}}}{{{r["comp"][0]}}}\binom{{{lo}}}{{{r["comp"][1]}}}\binom{{2}}{{{r["comp"][2]}}}')+'='+S(r['count']))] for r in q['rows']])
    s+='Listing '+m(S('c')+r'\in\{'+S('0,1,2')+r'\}')+' and all feasible '+m(S('b'))+' gives every composition. Counts sum to '+m('+'.join(S(r['count']) for r in q['rows'])+'='+S(d))+'.\n'
    s+=step(3,'Apply face sum, then the conditional bonus, then the cap.')
    s+=tbl(['Stage','Rule'],[['Face sum',m(V(lv)+S('b')+'+'+V(hv)+S('c'))+' '+V('USD')],['Conditional bonus',m(S('I')+'=1')+' if '+m(C(r'b\geq1'))+' and '+m(C(r'c\geq1'))+'; otherwise '+m(S('I')+'=0')+'. Add '+V(bonus)+' '+V('USD')+' once.'],['Uncapped adjusted amount',m(S('Y')+'='+V(lv)+S('b')+'+'+V(hv)+S('c')+'+'+V(bonus)+S('I'))],['Final payment',m(V('X')+r'=\min\{'+S('Y')+','+V(cap)+r'\}')+'; apply the cap after the bonus.']],'@{}l >{\\raggedright\\arraybackslash}p{.68\\linewidth}@{}')
    s+=answer('QVIMapping',True)
    s+='For example, '+m(O('(1,1,1)'))+' represents '+S(q['rows'][5]['count'])+' subsets, whereas '+m(O('(3,0,0)'))+' represents '+S(q['rows'][0]['count'])+'. Their probabilities therefore differ.\n'
    s+=step(4,'Aggregate equal final payments.')
    for x,p in q['pmf'].items():
        rs=[r for r in q['rows'] if r['x']==x]
        if len(rs)>1:
            s+='The '+V(x)+' '+V('USD')+' payment combines '+', '.join(m(O(r['name']))+' (uncapped '+V(r['y'])+' '+V('USD')+')' for r in rs)+': '+m(pm(x)+r'=\frac{'+ '+'.join(str(r['count']) for r in rs)+'}{'+str(d)+'}='+pf(p))+'.\n\\par\n'
    s+='Every other final payment comes from one composition. The lower combined payment stays below the cap.\n'
    s+=grouped_work(q)+answer('QVIDistribution')+pmfchecks(q,5)
    return s
def categorical(q):
    prefix='Q'+roman(q['n'])
    s=step(1,'Define the variable and map each named category.')
    s+='There are eight distinct, mutually exclusive outcomes. Use their supplied probabilities; the categories are not assumed equally likely. A monetary value can be shared by different categories.\n'+answer(prefix+'Mapping')
    s+=step(2,'Group outcomes with equal monetary values.')+grouped_work(q)+answer(prefix+'Distribution')+pmfchecks(q,3)
    return s
def comparison(q):
    xs=q['support'];xmin,xmax=limits(q);ticks=','.join(map(str,xs));prefix='Q'+roman(q['n'])
    common=f'keyCombined,xmin={xmin},xmax={xmax},xtick={{{ticks}}},'+r'xticklabel={$'+V(r'\pgfmathprintnumber{\tick}')+r'$},xticklabel style={rotate=45,anchor=north east},xlabel={$'+V('x')+'$ ('+V('USD')+')}'
    s='\\begin{center}\\begin{minipage}{.92\\linewidth}\\centering\n\\begin{tikzpicture}\n\\begin{axis}['+common+',name=keyTop,anchor=south west,ylabel={$'+cdf()+r'$},yticklabel={$'+H(r'\pgfmathprintnumber{\tick}')+'$}]\n'
    for x,p,y in zip(xs,q['pmf'].values(),[F(0)]+q['cdf'][:-1]):s+=rf'\keyPhantom{{{x}}}{{{p}}}{{{y}}}'+'\n'
    s+=inv(prefix+'CDFSteps')+'\\end{axis}\n\\begin{axis}['+common+r',at={(keyTop.south west)},anchor=north west,yshift=-1.65cm,ylabel={$'+pm()+r'$},yticklabel={$'+P(r'\pgfmathprintnumber{\tick}')+'$}]\n'
    for x,p in q['pmf'].items():s+=rf'\keyMass{{{x}}}{{{p}}}'+'\n'
    s+=r'\addlegendimage{keyStep}\addlegendentry{Top: '+H('CDF')+' steps}\n'+r'\addlegendimage{keyPhantom,mark=*}\addlegendentry{Top: '+P('PMF')+' shadows (jumps)}\n'+r'\addlegendimage{keyMass,mark=*}\addlegendentry{Bottom: '+P('PMF')+' stems}\n'+r'\addlegendimage{keyCorrespondence}\addlegendentry{Midpoint correspondence}'+'\n\\end{axis}\n'
    for x in xs:s+=rf'\keyCorrespondence{{{x}}}'+'\n'
    return s+'\\end{tikzpicture}\\end{minipage}\\end{center}\n\\keyConnectionReading\n'
def cdfwork(q):
    prefix='Q'+roman(q['n']);s=step(1,'Accumulate point masses in increasing monetary order.')
    s+='Use '+m(cdf()+'='+P('P(')+V('X')+r'\leq '+V('x')+P(')'))+'. Below the first support point no value is included. At each support point, add its mass to the preceding height.\n'
    rows=[];prev=F(0)
    for x,p,cur in zip(q['support'],q['pmf'].values(),q['cdf']):
        rows.append([m(V(x)),m(hf(prev)),m(pf(p)),m(hf(prev)+'+'+pf(p)+'='+hf(cur))]);prev=cur
    s+=tbl(['New cutoff ('+V('USD')+')','Previous height','Added mass','Cumulative calculation'],rows)
    s+=unit(step(2,'Write the complete CDF table and piecewise function.')+answer(prefix+'CDFPair'))
    s+='Between support values the CDF stays constant. Each interval includes its left endpoint and excludes the next support point; the table and function include both tails.\n'
    s+=unit(step(3,'Draw the step graph with correct endpoints.')+answer(prefix+'CDFGraph'))
    s+=unit(step(4,'Compare CDF jumps with the PMF masses.')+'\\textbf{Same distribution: CDF above, PMF below.}\n'+comparison(q))
    checks=step(5,'Verify the CDF properties and every jump (assessed).')
    checks+=r'''\begin{itemize}
\item The intervals cover every real cutoff. All cumulative heights lie in $[0,1]$ and never decrease.
\item Each plateau includes its left endpoint and excludes its right endpoint. The filled endpoint gives the value at a jump, so the CDF is right-continuous.
\item The lower-tail limit is 0 and the upper-tail limit is 1; arrows extend both tails.
\item Unsupported cutoffs have zero jump and zero mass. At every support point the jump recovers its PMF mass:
\end{itemize}
'''
    rows=[];prev=F(0)
    for x,y,p in zip(q['support'],q['cdf'],q['pmf'].values()):
        rows.append([m(V(x)),m(hf(prev)),m(hf(y)),m(hf(y)+'-'+hf(prev)+'='+pf(p))]);prev=y
    checks+=tbl([m(V('a'))+' ('+V('USD')+')',m(cdf('a^-')),m(cdf('a')),'Jump = point mass'],rows)
    checks+=m(cdf('a')+'-'+cdf('a^-')+'='+pm('a'))+'. The displayed differences verify the complete set of jumps.\n'
    s+=unit(checks)
    return s
def eventwork(q):
    s=step(1,'Identify the event and its boundary.')
    rows=[]
    for e in q['events']:
        rows.append([m(event(e)),m(r'\{'+','.join(V(x) for x in e['chosen'])+r'\}'),C(('Exclude ' if e['op']=='less than' else 'Include ')+str(e['bound']))])
    s+=tbl(['Requested event','Included support values ('+V('USD')+')','Boundary rule'],rows)
    s+=step(2,'Add the selected masses and interpret in context.')
    if q['n']>=3:s+='\\textbf{Allocation:} (i) 0.5 points; (ii) '+('1' if q['n']==6 else '0.5')+' points.\n'
    for j,e in enumerate(q['events']):
        if len(q['events'])>1:s+='\\textbf{('+['i','ii'][j]+')}\n'
        s+='\\[\\begin{aligned}\n'+event(e)+'&='+'+'.join(pm(x) for x in e['chosen'])+r'\\'+'\n&='+'+'.join(pf(q['pmf'][x]) for x in e['chosen'])+r'\\'+'\n&='+pf(e['p'])+dec(e['p'])+'.\n\\end{aligned}\\]\n'
        if q['n']>=3:
            # Explain the same strict/inclusive events with CDF values; no
            # extra task or extra scoring allocation is introduced.
            b=e['bound']
            s+=('The strict boundary uses the height just before the cutoff: '+m(event(e)+'='+cdf(str(b)+'^-'))+'.' if e['op']=='less than' else 'The inclusive upper event is the complement of the lower strict event: '+m(event(e)+'=1-'+cdf(str(b)+'^-'))+'.')+'\n'
    return s+answer('Q'+roman(q['n'])+'Interpretations')
def front(raw):
    ref=(DIR/'G10_T2_L1_C1C2_exam_solution_1_1.tex').read_text(encoding='utf-8')
    body=raw.split('\\begin{document}',1)[1].split('\\sectionScored',1)[0]
    # Preserve source objective, assessment instructions, criteria and policy.
    start=body.index('\\section*{Learning objective}')
    body=body[start:]
    evaluated=body.index('\\section*{Evaluated criteria}')
    end=body.index('\\end{description}',evaluated)+len('\\end{description}')
    headings=body[:end]
    policy=re.search(r'\\textbf\{Marking policy\.\}(.*?)(?=\\clearpage|\\section\*\{Highlight legend)',body,re.S)[1].strip()
    overview=ref[ref.index('\\noindent\\begin{minipage}{\\linewidth}',ref.index('\\section*{Evaluated criteria}')):ref.index('\\textbf{Marking policy.}')]
    legend=ref[ref.index('\\section*{Highlight legend}'):ref.index('\\sectionScored{Workshop')]
    return '\\maketitle\n\\ExamSolutionBody\n\\setcounter{tocdepth}{1}\n\\phantomsection\\label{toc}\n\\tableofcontents\n'+headings+'\n\n'+overview+'\n\\Needspace{11\\baselineskip}\n\\textbf{Marking policy.} '+policy+'\n\n'+legend
def build_file(v,qs):
    p=DIR/f'G10_T2_L1_C1C2_exam_solution_{v}.tex';raw=(WORK/(p.name+'.original')).read_text(encoding='utf-8')
    title=re.search(r'\\title\{(.*?)\}\s*\\author',raw,re.S)[1]
    s=raw.splitlines()[0]+'\n% Build from this source directory; validation outputs belong outside this folder.\n'
    s+=r'''\def\ExamRepositoryRoot{../../../../}
\makeatletter
\def\input@path{{../../../preamble/}}
\makeatother
\input{preamble_exams.tex}
\input{\ExamRepositoryRoot.agents/skills/global-economics-exam-solution/assets/exam_solution_support.tex}
\CoordinatedTermTwoPalette
% \GTenHighlightsfalse % All notation, table values and graph data survive.
\ExamSolutionSetup{variable=X,argument=x,units=USD,result fraction=.86,rubric fraction=.62}
'''
    s+='\\title{'+title+'}\n\\author{}\n\\date{}\n'+re.search(r'\\hypersetup\{[^\n]+',raw)[0]+'\n\n'
    s+='% Canonical required answers: plain content reused in framed detail and unframed summary.\n'
    for q in qs:s+=payloads(q)
    s+='\\begin{document}\n'+front(raw)
    for q in qs:
        n=q['n'];criterion='C1' if n<=2 else 'C2';total=sum(F(t['total']) for t in q['tasks'])
        s+='\\Needspace{10\\baselineskip}\n\\sectionScored{'+q['title']+'}{'+criterion+'-\\sml{'+str(total)+'}}{sec:q'+str(n)+'}\n\n'+q['description']+'\n\n'
        s+='\\subsection*{Revised description}\n{\\raggedright '+annotate(q['description'],q)+'\\par}\n'
        s+='\\TaskHyperref{sol:q'+str(n)+'t1}{Task 1}\\quad\\TaskHyperref{sol:q'+str(n)+'t2}{Task 2}\\quad\\TaskHyperref{sol:q'+str(n)+'t3}{Task 3}\\quad\\hyperref[sum:q'+str(n)+']{Summarized answer}\n\n'
        for t in [1,2,3]:
            if t==1:s+='\\Needspace{'+str(18 if n<=2 else 32 if n in [3,4] else 22 if n==5 else 17)+'\\baselineskip}\n'
            elif t==2:s+='\\Needspace{'+str(18 if n<=2 else 28 if n==6 else 22)+'\\baselineskip}\n'
            else:s+='\\Needspace{'+str(13 if n<=2 else 18)+'\\baselineskip}\n'
            s+=heading(q,t)
            if n==5 and t==1 and v in ['1_5','1_6','1_7']:
                s+='\\textbf{Source wording note.} The original instruction says ``credit value'', while this question defines a cost. The solution uses the scenario’s stated cost amounts; the instruction above is retained verbatim.\n'
            if t==1:s+=q1task1(q) if n==1 else q2task1(q) if n==2 else categorical(q) if n in [3,4] else q5work(q) if n==5 else q6work(q)
            elif t==2:s+=ordered_work(q) if n<=2 else cdfwork(q)
            else:s+=eventwork(q)
            s+=rubric(q['tasks'][t-1])+nav(q)
        s+='\\textbf{Question total:} '+m('+'.join(t['total'] for t in q['tasks'])+'='+str(total))+' points for '+criterion+'.\n\n'
    s+=r'''\textbf{Scoring reconciliation.} C1 gives $4+4=8$ points; C2 gives $3+3+5+7=18$ points. The overall total is $8+18=26$. Each criterion has its independent 4-point passing threshold; points cannot transfer between criteria.
\clearpage
\section*{Summarized solutions}
\label{sec:summarized-solutions}
\addcontentsline{toc}{section}{Summarized solutions}
\begin{ExamSolutionSummary}
'''
    for q in qs:
        n=q['n'];pre='Q'+roman(n)
        s+='\\par\\smallskip\\begin{minipage}{\\linewidth}\n\\subsection*{Question '+str(n)+' --- '+q['title']+'}\n\\label{sum:q'+str(n)+'}\n'
        s+='\\textbf{Task 1'+(' (a)' if n<=2 else '')+' --- '+('Random variable, units and support' if n<=2 else 'Variable and complete outcome mapping')+'.}\\par\\nopagebreak\n'
        s+=inv(pre+('Definition' if n<=2 else 'Mapping'))+'\\end{minipage}\\par\\smallskip\n'
        s+='\\begin{minipage}{\\linewidth}\n\\textbf{'+('Task 2 (b)' if n<=2 else 'Task 1 (continued)')+' --- Grouped PMF'+('.' if n<=2 else ' and graph.')+'}\\par\\nopagebreak\n'+inv(pre+'Distribution')+'\\end{minipage}\\par\\smallskip\n'
        if n>=3:
            s+='\\begin{minipage}{\\linewidth}\n\\textbf{Task 2 --- Complete CDF table and function.}\\par\\nopagebreak\n'+inv(pre+'CDFPair')+'\\end{minipage}\\par\\smallskip\n'
            s+='\\begin{minipage}{\\linewidth}\n\\textbf{Task 2 (continued) --- CDF step graph.}\\par\\nopagebreak\n'+inv(pre+'CDFGraph')+'\\end{minipage}\\par\\smallskip\n'
        s+='\\begin{minipage}{\\linewidth}\n\\textbf{Task 3 (c) --- Contextual '+('probability.' if n<=2 else 'probabilities.')+'}\\par\\nopagebreak\n'+inv(pre+'Interpretations')
        s+='\\hyperref[sol:q'+str(n)+'t1]{Detailed solution}\\quad\\hyperref[sec:q'+str(n)+']{Original description}\n\\secInicio[][sec:q'+str(n)+']\n\n'
        s+='\\end{minipage}\\par\\smallskip\n'
    s+='\\end{ExamSolutionSummary}\n\\end{document}\n'
    return p,s
if __name__=='__main__':
    # Hash all files that must remain unchanged, including supplied PDFs,
    # unlisted solution keys, student exams and shared infrastructure.
    baseline=WORK/'protected-hashes.json'
    if not baseline.exists():
        targets={f'G10_T2_L1_C1C2_exam_solution_{v}.tex' for v in VERSIONS}
        protected=list(DIR.glob('*'))+list((ROOT/'book/preamble').rglob('*'))+list((ROOT/'.agents/skills/global-economics-exam-solution').rglob('*'))
        baseline.write_text(json.dumps({str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in protected if p.is_file() and p.name not in targets},indent=2))
    for v,qs in MODELS.items():
        p,s=build_file(v,qs);p.write_text(s,encoding='utf-8');print(p.name,len(s))
