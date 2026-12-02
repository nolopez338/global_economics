from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
import ast, re, json, hashlib, random, sys

ROOT=Path.cwd()
DEST=ROOT/'book/grade10/term_2/4-learning_evidences'
WORK=ROOT/'.build/g10_t2_versions_1_5_1_7'
EXAM=(DEST/'G10_T2_L1_C1C2_exam_1.tex').read_text(encoding='utf-8')
SOL=(DEST/'G10_T2_L1_C1C2_exam_solution_1.tex').read_text(encoding='utf-8')
# Reuse arithmetic/rendering helpers only; never execute the old generator.
tree=ast.parse((ROOT/'.build/create_exam_alternates.py').read_text(encoding='utf-8'))
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef)],type_ignores=[]),'reused_helpers','exec'))

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def snapshot():
    files=set(ROOT.rglob('*.tex'))|set((ROOT/'book/preamble').rglob('*'))|set(DEST.iterdir())
    hashes={str(p.relative_to(ROOT)):digest(p) for p in files if p.is_file() and '.git' not in p.parts and '.build' not in p.parts}
    with (WORK/'baseline.json').open('x',encoding='utf-8') as f:json.dump(hashes,f,indent=2)
    for v in range(1,5):
        p=DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex'
        (WORK/p.name).write_bytes(p.read_bytes())

def collisions():
    for v in (5,6,7):
        for kind in ('exam','exam_solution'):
            name=f'G10_T2_L1_C1C2_{kind}_1_{v}'
            hits=list(ROOT.rglob(name+'.*'))
            if hits: raise RuntimeError(f'Exact requested basename occupied: {hits}')

def questions(s):
    return [x.split('\n\nComplete general tasks')[0].strip() for x in re.split(r'\\QuestionLabel\{q:\d\}\s*',s)[1:]]

def nums(s):return [F(x) for x in re.findall(r'(?<![A-Za-z])\d*\.\d+|\d+',s)]
def number(x):
    return {'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9}.get(x,int(x) if x.isdigit() else None)

def parse_live(s):
    qs=questions(s); d={}
    p=nums(re.search(r'probabilities.*?are (.*?), respectively',qs[0]).group(1))
    unit=int(re.search(r'(?:contributes|earns) (\d+) USD',qs[0]).group(1))
    cost=int(re.search(r'cost of (\d+) USD',qs[0]).group(1))
    d[1]=dict(p=p,unit=unit,cost=cost)
    # The original uses a common Bernoulli probability and is parsed separately.
    q=qs[1]
    vals=nums(re.search(r'(?:no credit|no payment), (.*?)\. For',q).group(1))
    pp=re.findall(r'(?:these probabilities|they) are (.*?), respectively',q)
    d[2]=dict(values=[0]+list(map(int,vals)),p=nums(pp[0]),r=nums(pp[1]))
    for n in (3,4):
        q=qs[n-1]
        p=nums(re.search(r'(?:Their probabilities|probabilities) are (.*?), respectively',q).group(1))
        values=nums(re.search(r'The corresponding (.*?) USD, respectively',q).group(1))
        d[n]=dict(p=p,values=list(map(int,sorted(set(values)))))
    q=qs[4]
    rr=[]
    for a,b in [('B','A'),('C','A'),('D','B'),('F','E')]:
        t=re.search(a+r' is (.*?) as likely as '+b,q).group(1)
        rr.append({'twice':2,'three times':3}.get(t,int(t.split()[0]) if t[0].isdigit() else None))
    money=list(map(int,re.findall(r'(\d+) USD',q)))[:3]
    d[5]=dict(ratios=rr,values=money)
    q=qs[5]
    counts=re.findall(r'(\w+) (?:worth|yield) (\d+) USD',q)
    d[6]=dict(counts=[number(a) for a,b in counts],values=[int(b) for a,b in counts],
        bonus=int(re.search(r'(?:bonus|incentive) of (\d+) USD',q).group(1)),cap=int(re.search(r'exceeds (\d+) USD',q).group(1)))
    return d

def fixed(q,t,field):
    role=t['role'];result=field=='result';i=None if result else int(field.split('.')[1])
    if role=='pmf.normalization' and result:return 'PMF normalization is one.'
    if q==1:
        if role.startswith('complement') and i==0:return 'Probability complement uses one.'
        if role.startswith('support.multiply') and i==1:return 'Success count 0–3 is structural.'
        if role=='support.multiply.0' and result:return 'Zero successes gives zero gross receipts.'
        if role=='support.subtract.0' and i==0:return 'Zero gross receipts is fixed.'
    if q==2 and role.startswith('outcome.money'):
        oi=int(role.split('.')[-1]);a,b=list(product(range(3),repeat=2))[oi]
        if (result and a==b==0) or (i==0 and a==0) or (i==1 and b==0):return 'The no-payment outcome is zero.'
    if q==5:
        if role in ('weight.1','weight.2') and i==1:return 'Baseline coefficient of a=P(A) is one.'
        if role=='normalization.coefficient' and i==0:return 'Baseline coefficient of A is one.'
        if role=='normalization.solve' and i==0:return 'Normalize probabilities to one.'
        if role=='probability.0' and i==0:return 'Baseline coefficient of A is one.'
    if q==6:
        if role=='population' and i==2:return 'High-value inventory two preserves exactly nine compositions.'
        if role=='denominator' and i==1:return 'Draw size three is structural.'
        if role.startswith('composition.'):
            parts=role.split('.');oi=int(parts[1]);o=[(3,0,0),(2,1,0),(1,2,0),(0,3,0),(2,0,1),(1,1,1),(0,2,1),(1,0,2),(0,1,2)][oi]
            if '.choose.' in role:
                j=int(parts[-1])
                if i==1:return 'Composition coordinate is structural.'
                if i==0 and j==2:return 'High-value inventory two preserves exactly nine compositions.'
                if result and (o[j]==0 or j==2):return 'Binomial identity at zero, or fixed high-value inventory.'
            if parts[-1]=='count' and i is not None:
                if o[i]==0 or i==2:return 'Binomial identity at zero, or fixed high-value inventory.'
            if '.face.term.' in role:
                j=int(parts[-1])
                if i==1:return 'Composition coordinate is structural.'
                if result and o[j]==0:return 'Absent category contributes zero.'
            if parts[-1]=='face':
                if (i is not None and o[i+1]==0) or (result and o[1]==o[2]==0):return 'Absent positive-value categories contribute zero.'
            if '.bonus.term' in role:
                if i==1:return 'The required mixed-category indicator is zero or one.'
                if result and not(o[1]>0 and o[2]>0):return 'No mixed-category bonus is zero.'
            if parts[-1]=='adjust':
                if i==1 and not(o[1]>0 and o[2]>0):return 'No mixed-category bonus is zero.'
                if (i==0 or result) and o[1]==o[2]==0:return 'All zero-value items yield zero.'
            if parts[-1]=='cap' and (result or i==0) and o[1]==o[2]==0:return 'All zero-value items yield zero.'
    if q>=3:
        if role.startswith('cdf.') and result and int(role.split('.')[-1])=={3:3,4:3,5:2,6:6}[q]:return 'Upper CDF tail equals one.'
        if role.startswith('jump.'):
            if i==0 and int(role.split('.')[-1])=={3:3,4:3,5:2,6:6}[q]:return 'Upper CDF tail equals one.'
            if i==1 and role=='jump.0':return 'Lower CDF tail equals zero.'
    return None

def differences(q,cand,old):
    a=trace(q,model(q,cand));bad=[]
    for name,other in old.items():
        b=trace(q,model(q,other))
        for t,u in zip(a,b):
            assert (t['role'],t['operation'],t['operand_count'],t['dependencies'],t['reasoning'])==(u['role'],u['operation'],u['operand_count'],u['dependencies'],u['reasoning'])
            for field,x,y in [('result',t['result'],u['result'])]+[(f'operand.{i}',x,y) for i,(x,y) in enumerate(zip(t['operands'],u['operands']))]:
                if x==y and not fixed(q,t,field):bad.append((name,t['role'],field,x))
    return bad

def establish_data():
    old={'base':parse_live(EXAM)}
    for v in range(1,5):old[f'1.{v}']=parse_live((DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex').read_text(encoding='utf-8'))
    # The original has different Q3–5 structures. Compare corresponding givens
    # there separately; use common structures in Q1, Q2 and Q6 for full traces.
    orig=(DEST/'G10_T2_L1_C1C2_exam.tex').read_text(encoding='utf-8')
    original={1:dict(p=[F('.6')]*3,unit=5,cost=4),2:dict(values=[0,3,8],p=list(map(F,['.2','.5','.3'])),r=list(map(F,['.4','.4','.2']))),6:dict(counts=[4,3,2],values=[0,5,12],bonus=7,cap=25)}
    assert all(q in orig for q in ['0.6','0.4','four worth 0 USD','three worth 5 USD','two worth 12 USD'])
    data={v:{} for v in (5,6,7)};rng=random.Random(20261202)
    for v in (5,6,7):
        data[v][1]=dict(unit={5:19,6:17,7:20}[v],cost={5:8,6:9,7:13}[v])
        data[v][2]=dict(values=[0,{5:8,6:9,7:10}[v],{5:18,6:20,7:23}[v]])
        data[v][3]=dict(values=[0,9+v-5,17+v-5,31+2*(v-5)])
        data[v][4]=dict(values=[0,12+v-5,23+v-5,37+2*(v-5)])
        data[v][5]=dict(ratios=[v+2,{5:6,6:7,7:10}[v],v+2,v+2],values=[0,13+v-5,23+2*(v-5)])
        data[v][6]=dict(values=[0,9+v-5,22+2*(v-5)],bonus=13+v-5,cap=47+4*(v-5))
        for q in range(1,7):
            refs={k:d[q] for k,d in old.items()}
            if q in original:refs['original']=original[q]
            for attempts in range(200000):
                d=data[v][q].copy()
                if q==1:
                    d['p']=[F(rng.randrange(15,86),100) for _ in range(3)]
                    if len(set(d['p']))<3:continue
                if q==2:
                    for key in ('p','r'):
                        cuts=sorted(rng.sample(range(8,93),2));d[key]=[F(cuts[0],100),F(cuts[1]-cuts[0],100),F(100-cuts[1],100)]
                        if min(d[key])<F('.08'):break
                    if min(d.get('r',[0]))<F('.08') or min(d['p'])<F('.08'):continue
                if q in (3,4):
                    cuts=[0]+sorted(rng.sample(range(3,98),7))+[100]
                    d['p']=[F(b-a,100) for a,b in zip(cuts,cuts[1:])]
                    if min(d['p'])<F('.03') or max(d['p'])>F('.25'):continue
                    # Corresponding original category probabilities must change too.
                    op=list(map(F,['.10','.10','.15','.20','.15','.10','.10','.10'] if q==3 else ['.20','.10','.15','.15','.10','.15','.05','.10']))
                    if any(a==b for a,b in zip(d['p'],op)):continue
                if q==6:
                    count_candidates=sorted(product(range(8,17),range(5,17)),key=lambda z:(sum(z),z))
                    if attempts>=len(count_candidates):raise RuntimeError('No count candidate')
                    d['counts']=[*count_candidates[attempts],2]
                m=model(q,d)
                if m['groups']!=model(q,old['base'][q])['groups']:continue
                if not differences(q,d,refs):break
            else:raise RuntimeError(('No distinct data',v,q,differences(q,d,refs)[:12]))
            data[v][q]=d
        old[f'1.{v}']=data[v]
    return data,old,original

TITLES={
5:['Winter beehive rental income','Two vending-machine takings','Telescope operating charges','Wildlife photography awards','Drill-bit refurbishment costs','Returnable-bottle refunds'],
6:['Egg-sale contribution','Two wind-turbine earnings','Water treatment costs','Rental-deposit settlements','Forest restoration costs','Stamp collection purchases'],
7:['Exploration sample proceeds','Two fishing-trap proceeds','Fabric dye costs','Cooperative dividend payments','Cybersecurity response costs','Equipment rental payments']}
LABELS={
5:{3:['Finder','Alignment','Lunar','Planetary','Stellar','Nebular','Galactic','Deep-field'],4:['Unranked','Commended','Habitat','Behaviour','Portrait','Landscape','Print voucher','Cash prize']},
6:{3:['Clear','Trace minerals','Mild sediment','Mild algae','Heavy sediment','Heavy algae','Organic residue','Mixed residue'],4:['Forfeited','Unclaimed','Basic return','Early return','Standard return','Full return','Housing voucher','Cash return']},
7:{3:['Undyed','Bleached','Blue','Green','Red','Violet','Gold','Silver'],4:['Ineligible','Deferred','New member','Associate','Standard member','Senior member','Shop voucher','Cash dividend']}}

def new_statements(v,ms):
    qs={};cs={}
    d=ms[1];p=', '.join(dec(x) for x in d['p']);u=d['unit'];c=d['cost']
    opening={
5:'A beekeeper rents out three colonies for one winter. Their survival events are independent. Each colony either survives or dies, two mutually exclusive and exhaustive outcomes. The survival probabilities for colonies 1, 2 and 3',
6:'A farmer observes three hens on one morning. Their laying events are independent. Each hen either lays one saleable egg or lays none, two mutually exclusive and exhaustive outcomes. The laying probabilities for hens 1, 2 and 3',
7:'A mineral explorer assays three rock samples. Their gem discoveries are independent. Each sample either yields one saleable gem or yields none, two mutually exclusive and exhaustive outcomes. The discovery probabilities for samples 1, 2 and 3'}[v]
    receipt={5:'Each surviving colony earns',6:'Each saleable egg earns',7:'Each gem earns'}[v]
    fee={5:'veterinary',6:'feed',7:'assay'}[v]
    qs[1]=f'{opening} are {p}, respectively. {receipt} {u} USD and each unsuccessful outcome earns no money. A fixed {fee} cost of {c} USD is then deducted once from the combined earnings. There are no other receipts or costs. Record the net contribution for the three '+{5:'colonies.',6:'hens.',7:'samples.'}[v]
    cs[1]=f'Calculate and interpret the probability that the net contribution is exactly {d["support"][2]} USD.'
    d=ms[2];lo,hi=d['values'][1:]
    context={5:'An operator records one day of takings from two vending machines at separate sites. The two machines\' takings are independent. Each machine',6:'An energy cooperative records one day of earnings from two wind turbines in separate regions. The two turbines\' earnings are independent. Each turbine',7:'A fisher empties two fishing traps in separate waters. The sale proceeds from the two traps are independent. Each trap'}[v]
    entities={5:'machine',6:'turbine',7:'trap'}[v]
    qs[2]=f'{context} has exactly three mutually exclusive possible outcomes: no payment, a {lo} USD payment, or a {hi} USD payment. For {entities} 1 these probabilities are '+', '.join(dec(x) for x in d['p'])+f', respectively. For {entities} 2 they are '+', '.join(dec(x) for x in d['r'])+f', respectively. Add both payments; there are no other adjustments. Record the total payment, keeping {entities} 1 then {entities} 2 order.'
    cs[2]=f'Calculate and interpret the probability that the total payment is exactly {lo+hi} USD.'
    for q in (3,4):
        d=ms[q];labels=', '.join(d['labels'][:-1])+' or '+d['labels'][-1]
        pp=', '.join(dec(x) for x in d['p']);xx=', '.join(map(str,d['xs']))
        if q==3:
            context={5:'An observatory conducts one telescope session in exactly one of eight exhaustive, mutually exclusive observing modes',6:'A water utility classifies one reservoir sample in exactly one of eight exhaustive, mutually exclusive treatment categories',7:'A textile workshop dyes one fabric batch using exactly one of eight exhaustive, mutually exclusive colour recipes'}[v]
            quantity={5:'operating charge',6:'treatment cost',7:'dye cost'}[v]
            qs[q]=f'{context}: {labels}. Their probabilities are {pp}, respectively. The corresponding fixed {quantity}s are {xx} USD, respectively. No other charges apply. Record the {quantity} for this case.'
            cs[q]=f'Calculate and interpret (i) the probability that the {quantity} is less than {d["support"][2]} USD and (ii) the probability that it is at least {d["support"][3]} USD.'
        else:
            context={5:'A wildlife photography competition assigns one entry to exactly one of eight exhaustive, mutually exclusive award categories',6:'A housing agency classifies one ended tenancy in exactly one of eight exhaustive, mutually exclusive deposit-settlement categories',7:'A community cooperative assigns one member to exactly one of eight exhaustive, mutually exclusive dividend categories'}[v]
            quantity={5:'award payment',6:'deposit return',7:'dividend payment'}[v]
            voucher={5:'print',6:'housing',7:'shop'}[v]
            qs[q]=f'{context}: {labels}. These eight named categories are the distinct outcomes in the sample space. Their probabilities are {pp}, respectively; do not assume equal likelihood. The corresponding {quantity}s are {xx} USD, respectively. Count the {voucher} voucher at its face value as a payment. Each amount is fixed for its category, and no additional payments apply. Record the {quantity} for one case.'
            cs[q]=f'Calculate and interpret (i) the probability that the {quantity} is less than {d["support"][1]} USD and (ii) the probability that it is at least {d["support"][2]} USD.'
    d=ms[5];b,c,dd,f=d['ratios'];lo,hi=d['values'][1:]
    context={
5:'For one used drill bit, an industrial workshop records exactly one of seven distinct, mutually exclusive and exhaustive wear categories: A (unused); B (superficial marks); C (blunt edge); D (chipped edge); E (worn coating); F (bent shaft); G (broken tip)',
6:'For one forest parcel after a storm, a land manager records exactly one of seven distinct, mutually exclusive and exhaustive damage categories: A (unaffected); B (fallen leaves); C (small branches); D (blocked path); E (damaged saplings); F (fallen mature tree); G (eroded bank)',
7:'For one security alert, a computing centre records exactly one of seven distinct, mutually exclusive and exhaustive incident categories: A (false alarm); B (blocked scan); C (suspicious login); D (malware warning); E (account takeover); F (data exposure); G (service outage)'}[v]
    quantity={5:'refurbishment cost',6:'restoration cost',7:'response cost'}[v]
    qs[5]=f'{context}. These named outcomes form the sample space. Categories A and B cost 0 USD; C and D cost {lo} USD; E, F and G cost {hi} USD. Thus seven outcomes map to three possible costs. B is {b} times as likely as A; C is {c} times as likely as A; D is {dd} times as likely as B; E is as likely as B; F is {f} times as likely as E; G is as likely as F. There are no other payments or adjustments. Determine the outcome probabilities from these likelihood relationships and record the {quantity}.'
    cs[5]=f'Calculate and interpret (i) the probability that the {quantity} is less than {lo} USD and (ii) the probability that it is at least {hi} USD.'
    d=ms[6];a,b,c=d['counts'];lo,hi=d['values'][1:];bonus,cap=d['bonus'],d['cap']
    context={5:'A bottle-return depot has',6:'A stamp dealer has',7:'A sound engineer has'}[v]
    item={5:'returned bottles',6:'collectible stamps',7:'rental modules'}[v]
    value={5:'refund',6:'purchase value',7:'rental payment'}[v]
    qs[6]=f'{context} {a+b+c} physically distinct {item}: {a} worth 0 USD each, {b} worth {lo} USD each and {c} worth {hi} USD each. Choose a subset of three uniformly without replacement, so every subset of three physically distinct items has the same chance. Ignore selection order. First add the {value}s. Then add one '+{5:'sorting incentive',6:'collection bonus',7:'equipment bonus'}[v]+f' of {bonus} USD if the selected subset contains at least one {lo} USD item and at least one {hi} USD item; otherwise add no bonus. Finally, if this adjusted amount exceeds {cap} USD, pay only {cap} USD; otherwise pay the adjusted amount. No other payments or deductions apply. Record the final payment.'
    cs[6]=f'Calculate and interpret (i) the probability that the final payment is less than {hi} USD and (ii) the probability that it is at least {2*hi} USD.'
    return qs,cs

def load_data():
    raw=json.loads((WORK/'data.json').read_text())
    return {int(v):{int(q):{k:[F(x) for x in value] if k in ('p','r') else value for k,value in d.items()} for q,d in qs.items()} for v,qs in raw.items()}

def verify_math(q,d):
    # Independent convolution for Q1 and Q2, enumeration for Q6 is in model().
    if q==1:
        polynomial=[F(1)]
        for p in d['p']:
            nxt=[F(0)]*(len(polynomial)+1)
            for i,c in enumerate(polynomial):nxt[i]+=c*(1-p);nxt[i+1]+=c*p
            polynomial=nxt
        assert polynomial==d['masses']
    if q==2:
        convolution={}
        for i,p in zip(d['values'],d['p']):
            for j,r in zip(d['values'],d['r']):convolution[i+j]=convolution.get(i+j,F(0))+p*r
        assert [convolution[x] for x in d['support']]==d['masses']
    assert sum(d['masses'])==1
    assert [d['cumulative'][i]-(d['cumulative'][i-1] if i else 0) for i in range(len(d['masses']))]==d['masses']

def adapt_body(q,t,d,v):
    body=task1(q,d) if t==1 else (c1outcomes(q,d) if q<=2 else cdfwork(q,d)) if t==2 else cwork(q,d)
    if q==1:
        body=body.replace('number kept','number of successes').replace('setup cost','fixed cost')
        body=body.replace('for kept','for success').replace('for cancelled','for failure')
        body=body.replace(out('K'),out('S')).replace(out('C'),out('F')).replace('P(C_','P(F_').replace('P(K_','P(S_')
    if q==2:body=body.replace("two providers' payments","two independent payments").replace('Each provider','Each source').replace('first-provider then second-provider','source 1 then source 2')
    if q>=3:
        body=body.replace('service credit',d['quantity'].replace(' for one case','')).replace('The charge for one case',f'The {d["quantity"]}').replace('The payout for one case',f'The {d["quantity"]}')
    if q==6:body=body.replace('The payout for one selected','The final payment for one selected')
    # Long jump-check lists wrap as aligned equalities, preserving each subtraction.
    if q>=3 and t==2:
        a=body.index('Successive differences recover the PMF: ')
        b=body.index(' Thus $F_X(a)',a)
        checks=[]
        for i,p in enumerate(d['masses']):checks.append(frac(d['cumulative'][i])+'-'+frac(d['cumulative'][i-1] if i else 0)+'='+frac(p))
        wrapped=r'\[\begin{aligned}'+r'\\'.join('&'+',\qquad '.join(checks[i:i+2]) for i in range(0,len(checks),2))+r'.\end{aligned}\]'
        body=body[:a]+'Successive differences recover the PMF: '+wrapped+body[b:]
    return body

def write_versions():
    collisions()
    data=load_data();models={v:{q:model(q,d) for q,d in qs.items()} for v,qs in data.items()}
    for v,ms in models.items():
        ms[1]['things']={5:'colonies',6:'hens',7:'samples'}[v]
        ms[1]['labels']=[x.replace('K','S').replace('C','F') for x in ms[1]['labels']]
        for q in (3,4):ms[q]['labels']=LABELS[v][q]
        for q in (3,4,5,6):ms[q]['quantity']={3:{5:'operating charge for one case',6:'treatment cost for one case',7:'dye cost for one case'}[v],4:{5:'award payment for one case',6:'deposit return for one case',7:'dividend payment for one case'}[v],5:{5:'refurbishment cost for one case',6:'restoration cost for one case',7:'response cost for one case'}[v],6:'final payment for one three-item subset'}[q]
        for q,d in ms.items():verify_math(q,d)
        qs,cs=new_statements(v,ms)
        # Every original statement must agree between the explicit source pair.
        assert all(q in SOL for q in questions(EXAM))
        sections=[]
        chunks=re.split(r'(?=\\sectionScored\{)',SOL)
        for q,section in enumerate(chunks[1:],1):
            opening=section.index(r'\Needspace{8\baselineskip}')
            section=r'\sectionScored{'+TITLES[v][q-1]+'}{'+('C1' if q<=2 else 'C2')+r'-\sml{'+str([4,4,3,3,5,7][q-1])+'}}{sec:q'+str(q)+'}\n\n'+qs[q]+'\n\n'+section[opening:]
            # Compute all three worked bodies, then retain/update supplied rubrics.
            bodies=[adapt_body(q,t,ms[q],v) for t in (1,2,3)]
            for t,body in enumerate(bodies,1):
                section=replace_task(section,q,t,body)
            if q>=3:
                # Reused helper had obsolete (c) splits; live source governs.
                allocation='(i) 0.5 points; (ii) '+('1 point.' if q==6 else '0.5 points.')
                section=re.sub(r'\\textbf\{Allocation:\} \(i\) [\d.]+ points; \(ii\) [\d.]+ points\.',lambda m:r'\textbf{Allocation:} '+allocation,section)
            lab=section.index(r'\label{sol:q'+str(q)+'t3}')
            a=section.index(r'\noindent\textbf{\boldmath ',lab)+len(r'\noindent\textbf{\boldmath ');b=section.index(r'}\par\nopagebreak',a)
            section=section[:a]+cs[q]+section[b:]
            if q<=2:section=section.replace(f'Selecting the correct mass at $X={9 if q==1 else 13}$',f'Selecting the correct mass at $X={ms[q]["support"][2 if q==1 else 4]}$')
            sections.append(section)
        sol=chunks[0]+''.join(sections)
        sol=sol.replace('Grade 10 --- Term 2 --- C1 and C2}',f'Grade 10 --- Term 2 --- C1 and C2\\\\VERSION 1.{v}'+'}')
        sol=sol.replace('% Alternate 1, derived directly from the original exam-solution pair.',f'% Version 1.{v}, derived directly from exam_1 and exam_solution_1.')
        sol=sol.replace('Grade 10 Term 2 C1 and C2 Exam Solutions}',f'Grade 10 Term 2 C1 and C2 Exam Solutions - V1.{v}'+'}')
        # Retain exactly the 18 governing source rubrics and reconcile their sums.
        rubrics=re.findall(r'\\textbf\{Proposed partial credit\.\}(.*?)\\end\{minipage\}',sol,re.S)
        assert len(rubrics)==18
        for idx,rubric in enumerate(rubrics):
            values=list(map(F,re.findall(r' & (?:\\textbf\{)?([\d.]+)\}?\\\\',rubric)))
            assert sum(values[:-1])==values[-1]==[1,F('1.5'),F('1.5'),1,F('1.5'),F('1.5'),F('.5'),F('1.5'),1,F('.5'),F('1.5'),1,2,2,1,F('2.5'),3,F('1.5')][idx]
        path=DEST/f'G10_T2_L1_C1C2_exam_solution_1_{v}.tex'
        with path.open('x',encoding='utf-8',newline='\n') as f:f.write(sol)
        readback=path.read_text(encoding='utf-8')
        assert all(readback.count(qs[q])==1 and readback.count(cs[q])==1 for q in range(1,7))
        # Derive student questions only after complete solution verification.
        exam=EXAM
        starts=list(re.finditer(r'\\SubsectionBox\{',exam))
        for q in range(6,0,-1):
            start=starts[q-1].start();end=starts[q].start() if q<6 else exam.index(r'\end{multicols*}')
            section=exam[start:end];h_end=section.index(r'\QuestionLabel')
            section=r'\SubsectionBox{'+TITLES[v][q-1]+r'\score{'+('C1' if q<=2 else 'C2')+r'-\sml{'+str([4,4,3,3,5,7][q-1])+'}}}\n'+section[h_end:]
            a=section.index('\n',section.index(r'\QuestionLabel'))+1;b=section.index('\n\nComplete general tasks',a)
            section=section[:a]+qs[q]+section[b:]
            a=section.index(' Calculate and interpret');b=section.index('\n',a)
            section=section[:a]+' '+cs[q]+section[b:]
            exam=exam[:start]+section+exam[end:]
        exam=exam.replace('distinct-ticket subsets','distinct-item subsets')
        lo,hi=ms[6]['values'][1:];exam=exam.replace('Counts (0,6,14)',f'Counts (0,{lo},{hi})')
        for q,oldrange in [(3,30),(4,45),(5,30),(6,40)]:
            newrange=((ms[q]['support'][-1]+9)//5)*5+5
            tail={3:'{4}{5}',4:'{4}{5}',5:'{3}{4}',6:'{7}{8}'}[q]
            exam=exam.replace(f'\\DistributionBlock{{{q}}}'+tail+f'{{{oldrange}}}',f'\\DistributionBlock{{{q}}}'+tail+f'{{{newrange}}}')
        exam=exam.replace(r'\textbf{2026--2027}}',r'\textbf{2026--2027}\par\textbf{VERSION 1.'+str(v)+'}}')
        exam=exam.replace('% Alternate 1, derived from the verified alternate worked solution.',f'% Version 1.{v}, derived from its verified solution; original source is exam_1.')
        assert questions(exam)==[qs[q] for q in range(1,7)]
        assert all(exam.count(cs[q])==1 for q in range(1,7))
        assert 'GTenHL' not in exam and 'Proposed partial credit' not in exam
        with (DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex').open('x',encoding='utf-8',newline='\n') as f:f.write(exam)
        (WORK/f'statements_{v}.json').write_text(json.dumps({'questions':qs,'task_c':cs},indent=2))
        print(f'Wrote solution first, verified, then derived exam 1.{v}')
    for v in range(1,5):
        path=DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex';old=path.read_bytes()
        before=b'\\textbf{2026--2027}}';after=before[:-1]+('\\par\\textbf{VERSION 1.'+str(v)+'}}').encode()
        assert old.count(before)==1
        path.write_bytes(old.replace(before,after))
        assert path.read_bytes().replace(after,before)==old
    (WORK/'models.json').write_text(json.dumps(models,indent=2,default=str))

if __name__=='__main__':
    if '--plan' in sys.argv:
        collisions()
        if not (WORK/'baseline.json').exists():snapshot()
        data,old,original=establish_data()
        (WORK/'data.json').write_text(json.dumps(data,indent=2,default=str))
        (WORK/'comparisons.json').write_text(json.dumps(old,indent=2,default=str))
        print(json.dumps(data,indent=2,default=str))
    if '--write' in sys.argv:write_versions()
