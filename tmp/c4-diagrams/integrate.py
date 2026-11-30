from pathlib import Path
from decimal import Decimal as D
import re

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT / 'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex'
original = (Path(__file__).parent / 'original.tex').read_text(encoding='utf-8')
s = original

declarations = r'''
% Procedure families: declarations contain stage identities, never example data.
% Related families preserve known/center/recover/rebuild/decision identities.
\input{practice_procedure_diagrams.tex}
\newcommand{\CfourForwardStart}{%
  \PPStage{known}{Knowns and confidence}%
  \PPStage{cutoff}{Construction cutoff}%
  \PPStage{uncertainty}{SE and margin}}
\newcommand{\CfourForwardEnd}{%
  \PPStage{bounds}{Endpoints and width}%
  \PPStage{decision}{Interpret and check}}
\PPDeclareFamily{c4-forward}{\CfourForwardStart\CfourForwardEnd}
\PPDeclareFamily{c4-forward-start}{\CfourForwardStart}
\PPDeclareFamily{c4-forward-end}{\CfourForwardEnd}
\newcommand{\CfourInverseStart}{%
  \PPStage{known}{Report knowns}%
  \PPStage{center}{Midpoint and half-width}}
\newcommand{\CfourRecoverN}{\PPStage{recover}{Recover sample size}}
\newcommand{\CfourRecoverSD}{\PPStage{recover}{Recover population SD}}
\newcommand{\CfourInverseEnd}{%
  \PPStage{rebuild}{Reconstruct endpoints}%
  \PPStage{decision}{Interpret and check}}
\PPDeclareFamily{c4-recover-n}{\CfourInverseStart\CfourRecoverN\CfourInverseEnd}
\PPDeclareFamily{c4-recover-sd}{\CfourInverseStart\CfourRecoverSD\CfourInverseEnd}
\PPDeclareFamily{c4-recover-n-start}{\CfourInverseStart\CfourRecoverN}
\PPDeclareFamily{c4-recover-sd-start}{\CfourInverseStart\CfourRecoverSD}
\PPDeclareFamily{c4-inverse-end}{\CfourInverseEnd}
\newcommand{\CfourRoundedStart}{%
  \PPStage{known}{Report precision}%
  \PPStage{center}{Midpoint and half-width}%
  \PPExtension{test}{Candidate construction}{Forward check}}
\newcommand{\CfourRoundedEnd}{%
  \PPStage{rounded}{Compare rounded outputs}%
  \PPStage{decision}{Interpret and check}}
\PPDeclareFamily{c4-rounded}{\CfourRoundedStart\CfourRoundedEnd}
\PPDeclareFamily{c4-rounded-start}{\CfourRoundedStart}
\PPDeclareFamily{c4-rounded-end}{\CfourRoundedEnd}
'''
s=s.replace(r'\usepackage{needspace}', declarations+'\n'+r'\usepackage{needspace}',1)

roles = dict(x='HLSampleMean',sd='HLPopulationSD',n='HLObservationCount',c='HLConfidence',z='HLCriticalValue',se='HLStandardError',e='HLMarginOfError',b='HLIntervalBounds',mu='HLPopulationMean')
def h(role,value): return '\\'+roles[role]+'{'+str(value)+'}'
def m(value): return '$'+value+'$'
def eq(role,symbol,value): return m(h(role,symbol)+'='+h(role,value))
def f(value):
    val=D(str(value))
    return format(val,'f').rstrip('0').rstrip('.') if '.' in format(val,'f') else str(val)
def cell(stage,lane,content): return f'  \\PPCell{{{stage}}}{{{lane}}}{{{content}}}\n'
def edge(a,b,i): return f'  \\PPConnect[shorten <=3mm,shorten >=3mm]{{{a}-{i}}}{{{b}-{i}}}{{}}\n'
def diagram(family,contents,lanes=1,height=40,mode='compact'):
    return f'\\begin{{PracticeProcedure}}[mode={mode},lane height={height}mm,heading height=18mm]{{{family}}}{{{lanes}}}\n'+contents+'\\end{PracticeProcedure}\n'
def heading(title,space=28): return f'\\Needspace{{{space}mm}}\n\\par\\noindent\\textbf{{{title}}}\n'
def panel(title,number,continuation): return heading(f'{title}: panel {number} of 2 --- {continuation}')
BR=r'\\'

# Detailed forward diagram, immediately after the original courier reasoning.
intro1 = r'''
\phantomsection\label{diag:intro-forward}
\textbf{Reading a forward construction.} Here $\bar x$ is the sample mean,
$\sigma$ the known population SD of individual earnings, and $n$ the number
of couriers. The response quantities $\bar x,\sigma,\mathrm{SE},E,L,U,W$
are in thousand COP per courier; $C$ and the cutoff $z^*$ have no units.
SE measures the sampling spread of the mean; $E=z^*\mathrm{SE}$ measures
the distance from that mean to either endpoint, and $W=2E$ is the full width.
Each rectangle names a stage. Read its single lane from left to right:
arrows carry the preceding results into the next calculation or check.
The two panels are one procedure: carry $\bar x=420$ and $E=9.8$ into
the second panel, with the same units. Confidence $C=0.95$ corresponds to
significance $\alpha=1-C=0.05$, not $0.95$.
'''
c=cell('known',1,eq('x',r'\bar x','420')+BR+eq('sd',r'\sigma','50')+BR+eq('n','n','100')+' couriers'+BR+eq('c','C','0.95')+BR+m(r'\alpha=0.05'))
c+=cell('cutoff',1,r'Rule: $z^*=\Phi^{-1}((1+C)/2)$'+BR+r'Left area: $(1+0.95)/2=0.975$'+BR+'Use '+eq('z','z^*','1.96'))
c+=cell('uncertainty',1,m(h('se',r'\mathrm{SE}')+'='+r'\frac{'+h('sd','50')+r'}{\sqrt{'+h('n','100')+r'}}= '+h('se','5'))+BR+m(h('e','E')+'='+h('z','1.96')+'('+h('se','5')+')')+BR+m('='+h('e','9.8')))
c+=edge('known','cutoff',1)+edge('cutoff','uncertainty',1)
intro1+=panel('Courier construction',1,'continues with $\bar x=420$, $E=9.8$')+diagram('c4-forward-start',c,height=57,mode='detailed')
c=cell('bounds',1,m('L=420-9.8='+h('b','410.2'))+BR+m('U=420+9.8='+h('b','429.8'))+BR+m('W=2(9.8)=19.6')+' thousand COP')
c+=cell('decision',1,r'The bounds estimate $\mu$, the population mean.'+BR+r'Check center: $(410.2+429.8)/2=420$.'+BR+r'Check width: $429.8-410.2=19.6$.'+BR+r'Individual earnings need not lie inside.')+edge('bounds','decision',1)
intro1+=panel('Courier construction',2,'continues from $\bar x=420$, $E=9.8$')+diagram('c4-forward-end',c,height=43,mode='detailed')
s=s.replace(r'\subsection{Introductory example 2:',intro1+'\n'+r'\subsection{Introductory example 2:',1)

def inverse_summary(kind,records,title,units,countunit,detail=False,break_before=False):
    # Each record is independent: label,L,U,C,z,known,n,sd,x,E,SE,decision.
    out=('\\clearpage\n' if break_before else '')+heading(title)
    out+=f'All response quantities are in {units}; $n$ counts {countunit}. '
    out+=r'Each lane is one independent report, with its own knowns and unknowns.'+'\n'
    out+=panel(title,1,r'continues with each lane\textquotesingle s recovered record')
    c=''
    for i,r in enumerate(records,1):
        label,L,U,C,z,known,n,sd,x,E,SE,decision=r
        givens = r'\textbf{'+label+'}'+BR+eq('b','L',L)+BR+eq('b','U',U)+BR+eq('c','C',C)+', '+eq('z','z^*',z)+BR
        givens+=eq('sd',r'\sigma',sd) if kind=='n' else eq('n','n',n)
        givens+=BR+(r'Unknown: $\bar x,n$' if kind=='n' else r'Unknown: $\bar x,\sigma$')
        c+=cell('known',i,givens)
        center=m('L+U='+f(D(L)+D(U)))+BR+m(h('x',r'\bar x')+'='+r'\frac{'+f(D(L)+D(U))+'}{2}='+h('x',x))+BR+m('U-L='+f(D(U)-D(L)))+BR+m(h('e','E')+'='+r'\frac{'+f(D(U)-D(L))+'}{2}='+h('e',E))
        c+=cell('center',i,center)
        if kind=='n':
            calc=m('n='+r'\left(\frac{z^*\sigma}{E}\right)^2')+BR+m('='+r'\left(\frac{'+h('z',z)+r'\cdot'+h('sd',sd)+'}{'+h('e',E)+r'}\right)^2')+BR+m('='+f(D(n).sqrt())+'^2='+h('n',n))+BR+countunit+'; exact integer'
        else:
            calc=m(r'\sigma=\frac{E\sqrt n}{z^*}')+BR+m('='+r'\frac{'+h('e',E)+r'\sqrt{'+h('n',n)+'}}{'+h('z',z)+'}')+BR+m('='+h('sd',sd))+BR+r'Population SD, not SE'
        c+=cell('recover',i,calc)
        c+=edge('known','center',i)+edge('center','recover',i)
    out+=diagram('c4-recover-'+('n' if kind=='n' else 'sd')+'-start',c,len(records),height=54 if detail else 44,mode='detailed' if detail else 'compact')
    out+=panel(title,2,r'continues from each lane\textquotesingle s $\bar x,n,\sigma$')
    c=''
    for i,r in enumerate(records,1):
        label,L,U,C,z,known,n,sd,x,E,SE,decision=r
        rebuild=r'\textbf{'+label+'}'+BR+m(h('se',r'\mathrm{SE}')+'='+r'\frac{'+h('sd',sd)+r'}{\sqrt{'+h('n',n)+'}}='+h('se',SE))+BR+m(h('e','E')+'='+h('z',z)+'('+h('se',SE)+')='+h('e',E))+BR+m('L='+x+'-'+E+'='+h('b',L))+BR+m('U='+x+'+'+E+'='+h('b',U))
        c+=cell('rebuild',i,rebuild)
        c+=cell('decision',i,decision+BR+f'Both endpoints reproduced at $C={C}$.')+edge('rebuild','decision',i)
    out+=diagram('c4-inverse-end',c,len(records),height=39 if detail else 35,mode='detailed' if detail else 'compact')
    return out

intro2=r'''
\phantomsection\label{diag:intro-sd}
\textbf{Inverse reasoning: recover the center and population SD.}
The warehouse report gives $L=48.355$, $U=51.645$, $n=100$, $C=0.90$
and the construction cutoff $z^*=1.645$; its unknowns are $\bar x$ and $\sigma$.
Adding symmetric endpoints cancels the margin, so
$\bar x=(L+U)/2=(48.355+51.645)/2=50$ USD per pallet.
Subtracting them gives twice the margin, so
$E=(U-L)/2=(51.645-48.355)/2=1.645$ USD per pallet.
Rearrange the construction equation before substituting:
\[
 E=\frac{z^*\sigma}{\sqrt n}
 \quad\Longrightarrow\quad E\sqrt n=z^*\sigma
 \quad\Longrightarrow\quad \sigma=\frac{E\sqrt n}{z^*}
 =\frac{1.645\sqrt{100}}{1.645}=10\text{ USD per pallet}.
\]
This recovers the population SD already used by the analyst, not a sample SD.
It differs from $\mathrm{SE}=10/\sqrt{100}=1$ USD per pallet.
Arrows now mean: read this report's knowns, extract center and half-width,
solve for its missing quantity, then run the construction forward to check.
The recovered record passes between panels; it is not a second report.
'''
warehouse=('Warehouse report','48.355','51.645','0.90','1.645','100','100','10','50','1.645','1',r'This 90\% interval estimates the population mean charge. A USD 52 individual charge does not contradict it.')
intro2+=inverse_summary('sd',[warehouse],'Warehouse inverse construction','USD per pallet','pallets',detail=True)
intro2+=r'''
\phantomsection\label{diag:intro-n}
\textbf{Reverse check of existing introductory data: recover $n$.}
Use the very same warehouse record, with the recovered population SD
$\sigma=10$ USD per pallet now treated as known, and temporarily hide its
stated count of 100 pallets. This is a reverse check, not a new scenario
or a second report. The knowns are its endpoints, $C=0.90$, $z^*=1.645$
and $\sigma=10$; the unknowns are $\bar x,n$. The midpoint and half-width
remain 50 and 1.645 USD per pallet. Algebra gives
\[
 E\sqrt n=z^*\sigma\ \Longrightarrow\ \sqrt n=\frac{z^*\sigma}{E}
 \ \Longrightarrow\ n=\left(\frac{z^*\sigma}{E}\right)^2
 =\left(\frac{1.645(10)}{1.645}\right)^2=100\text{ pallets}.
\]
The response units cancel inside the ratio; $n$ is a count. The forward
check must reproduce both original endpoints. In later audits, use only
each report's own knowns; two independent reports never supply simultaneous
equations for shared unknowns.
'''
warehousen=list(warehouse); warehousen[-1]=r'The recovered 100 pallets matches the stated count. The recovered center is 50 USD per pallet. No upward rounding is needed.'
intro2+=inverse_summary('n',[tuple(warehousen)],'Warehouse reverse check','USD per pallet','pallets',detail=True)
intro2+=r'''
\phantomsection\label{diag:intro-rounded}
\textbf{Rounded-report extension of the same warehouse data.}
The original warehouse endpoints above are exact relative to the stated
cutoff. If that same report were instead published to the nearest whole
USD, it would display $[48,52]$. A displayed lower limit of 48 represents
an underlying limit in $[47.5,48.5)$, and 52 represents $[51.5,52.5)$,
under ordinary nearest-integer rounding away from zero at positive ties.
Consequently its displayed midpoint and half-width, 50 and 2 USD, need
not equal the exact underlying center and margin. Pretending they were
exact would give $n=(1.645(10)/2)^2=67.650625$, which does not recover
a historical integer count.

Test candidate records by the forward construction, then round only the
endpoints. Keeping $\bar x=50$, $\sigma=10$ and $z^*=1.645$, $n=100$
gives $50\pm1.645=[48.355,51.645]$; $n=64$ gives
$50\pm2.05625=[47.94375,52.05625]$. Both display $[48,52]$.
Even with $n=100$, $\bar x=50.05$ gives $[48.405,51.695]$, again displaying
$[48,52]$. These are candidate checks of the existing introductory data,
not additional claims about the original warehouse sample.
The arrows in this family distinguish the provisional exact inversion
from the candidate forward checks; equality of rounded outputs is a
compatibility test, not proof of a unique original record.
'''
c=cell('known',1,r'Warehouse extension'+BR+m('[L_r,U_r]=[48,52]')+BR+r'Nearest whole USD'+BR+eq('sd',r'\sigma','10')+BR+eq('z','z^*','1.645'))
c+=cell('center',1,r'If treated as exact:'+BR+m(r'\bar x=(48+52)/2=50')+BR+m('E=(52-48)/2=2')+BR+m(r'n=(16.45/2)^2')+BR+m('=67.650625')+BR+r'Provisional, not recovery')
c+=cell('test',1,m(r'\bar x=50,\ n=100')+':'+BR+m('E=1.645(10)/10')+BR+m('=1.645')+BR+m(r'\bar x=50,\ n=64')+':'+BR+m('E=1.645(10)/8')+BR+m('=2.05625'))
c+=edge('known','center',1)+edge('center','test',1)
intro2+=panel('Rounded warehouse extension',1,'continues with candidate records and margins')+diagram('c4-rounded-start',c,height=62,mode='detailed')
c=cell('rounded',1,m('n=100:')+BR+m('[48.355,51.645]')+BR+m(r'\longrightarrow[48,52]')+BR+m('n=64:')+BR+m('[47.94375,52.05625]')+BR+m(r'\longrightarrow[48,52]')+BR+r'Round endpoints only')
c+=cell('decision',1,r'The same display fits two counts.'+BR+m(r'n=100,\ \bar x=50.05')+BR+m('[48.405,51.695]')+BR+m(r'\longrightarrow[48,52]')+BR+r'Neither the exact count nor the exact center is unique. Do not round $n$ upward to infer history.')+edge('rounded','decision',1)
intro2+=panel('Rounded warehouse extension',2,'continues from candidate endpoints in USD')+diagram('c4-rounded-end',c,height=56,mode='detailed')
needle=r'\clearpage'+'\n'+r'\section{Notation Reference and Practice Procedure}'
s=s.replace(needle,intro2+'\n'+needle,1)

# Symbolic family chain, with stable links to the detailed introductions.
symbolic=r'''
\phantomsection\label{diag:symbolic-families}
\textbf{Four reusable families.} The written steps above select a family
by its knowns and unknowns. Within each family, follow the named stages
in order; each arrow transfers results used by the next stage. Linked
panels retain the same lane and carry the explicitly named quantities,
in the response units. A $2\times2$ forward grid uses four aligned lanes;
each inverse lane remains a separate report. The stage headings below
match the detailed introductory diagrams.
'''
symbolic+=heading(r'Forward construction: \hyperref[diag:intro-forward]{courier explanation}')
c=cell('known',1,m(h('x',r'\bar x')+', '+h('sd',r'\sigma')+', '+h('n','n'))+BR+m(h('c','C')+r'=1-\alpha')+BR+r'Define population and units')
c+=cell('cutoff',1,m(r'z^*=\Phi^{-1}((1+C)/2)')+BR+r'Use the stated approximation when supplied')
c+=cell('uncertainty',1,m(h('se',r'\mathrm{SE}')+r'=\frac{'+h('sd',r'\sigma')+r'}{\sqrt{'+h('n','n')+'}}')+BR+m(h('e','E')+'='+h('z','z^*')+h('se',r'\mathrm{SE}')))
c+=edge('known','cutoff',1)+edge('cutoff','uncertainty',1)
symbolic+=panel('Forward family',1,r'continues with $\bar x,E$')+diagram('c4-forward-start',c,height=39)
c=cell('bounds',1,m(h('b','L')+'='+h('x',r'\bar x')+'-'+h('e','E'))+BR+m(h('b','U')+'='+h('x',r'\bar x')+'+'+h('e','E'))+BR+m('W=U-L=2E'))
c+=cell('decision',1,r'Estimate $\mu$, not individual observations.'+BR+r'Check midpoint and width; apply the stated precision rule.')+edge('bounds','decision',1)
symbolic+=panel('Forward family',2,r'continues from $\bar x,E$')+diagram('c4-forward-end',c,height=31)

for kind,title,link in [('n',r'Recover $\bar x,n$','diag:intro-n'),('sd',r'Recover $\bar x,\sigma$','diag:intro-sd')]:
    symbolic+=heading(title+r': \hyperref['+link+r']{warehouse explanation}')
    c=cell('known',1,m(h('b','L')+', '+h('b','U')+', '+h('c','C')+', '+h('z','z^*'))+BR+(r'Known $\sigma$; unknown $\bar x,n$' if kind=='n' else r'Known $n$; unknown $\bar x,\sigma$')+BR+r'Stated cutoff; exact endpoints')
    c+=cell('center',1,m(h('x',r'\bar x')+r'=\frac{L+U}{2}')+BR+m(h('e','E')+r'=\frac{U-L}{2}'))
    c+=cell('recover',1,(m(h('n','n')+r'=\left(\frac{z^*\sigma}{E}\right)^2')+BR+r'Require a positive integer') if kind=='n' else (m(h('sd',r'\sigma')+r'=\frac{E\sqrt n}{z^*}')+BR+r'Require $\sigma>0$; known-$\sigma$ model'))
    c+=edge('known','center',1)+edge('center','recover',1)
    symbolic+=panel(title,1,r'continues with this report\textquotesingle s recovered record')+diagram('c4-recover-'+kind+'-start',c,height=40)
    c=cell('rebuild',1,m(r'\mathrm{SE}=\sigma/\sqrt n')+BR+m(r'E=z^*\mathrm{SE}')+BR+m(r'[L,U]=[\bar x-E,\bar x+E]'))
    c+=cell('decision',1,r'Reproduce both supplied endpoints.'+BR+(r'Apply requirements to recovered $n,\bar x$.' if kind=='n' else r'Interpret $\bar x$ and individual spread $\sigma$ separately.')+BR+r'The interval estimates $\mu$.')+edge('rebuild','decision',1)
    symbolic+=panel(title,2,r'continues from this report\textquotesingle s $\bar x,n,\sigma$')+diagram('c4-inverse-end',c,height=33)

symbolic+=r'''
\phantomsection\label{diag:symbolic-rounded}
\textbf{Rounded-report checks: an extension, not exact inversion.}
See the \hyperref[diag:intro-rounded]{warehouse precision explanation}.
The subscript $r$ denotes displayed, rounded limits. If the reporting
increment is $q$, an underlying endpoint generally lies within $q/2$
of its display, subject to the stated tie convention. Thus the midpoint
and half-width of $[L_r,U_r]$ are only provisional. A noninteger inverse
result warns against treating the display as exact; even an integer
does not prove uniqueness. Test candidate underlying records by
$\mathrm{SE}=\sigma/\sqrt n$, $E=z^*\mathrm{SE}$ and $\bar x\pm E$,
then round each endpoint exactly as the report did. More than one match
is a counterexample to unique recovery. Historical recovery never uses
the upward-rounding rule for a planned minimum sample size.
'''
c=cell('known',1,m('[L_r,U_r]')+BR+r'Reporting increment $q$'+BR+r'Known $\sigma,C,z^*$; distinguish exact from rounded limits')
c+=cell('center',1,r'Provisional exact assumption:'+BR+m(r'\bar x_r=(L_r+U_r)/2')+BR+m('E_r=(U_r-L_r)/2')+BR+m(r'n_r=(z^*\sigma/E_r)^2'))
c+=cell('test',1,r'Candidate $(\bar x_i,n_i)$:'+BR+m(r'\mathrm{SE}_i=\sigma/\sqrt{n_i}')+BR+m(r'E_i=z^*\mathrm{SE}_i')+BR+m(r'[L_i,U_i]=[\bar x_i-E_i,')+BR+m(r'\bar x_i+E_i]'))
c+=edge('known','center',1)+edge('center','test',1)
symbolic+=panel('Rounded family',1,'continues with candidate endpoints')+diagram('c4-rounded-start',c,height=49)
c=cell('rounded',1,m(r'R_q(L_i)=L_r')+BR+m(r'R_q(U_i)=U_r')+BR+r'$R_q$ rounds to increment $q$ using the report\textquotesingle s rule.')
c+=cell('decision',1,r'Two matching records disprove unique recovery.'+BR+r'Request original count or finer precision; interpret an approximate interval for $\mu$.')+edge('rounded','decision',1)
symbolic+=panel('Rounded family',2,'continues from candidate endpoints and reporting rule')+diagram('c4-rounded-end',c,height=34)
s=s.replace(r'\secInicio[][sec:notation-and-procedure]',symbolic+'\n'+r'\secInicio[][sec:notation-and-procedure]',1)

forward_data=[
 ('1','410','80',['64','256'],[('0.95','1.96'),('0.99','2.576')],'thousand COP per courier','couriers','30'),
 ('2','74','12',['36','144'],[('0.95','1.96'),('0.99','2.576')],'USD per pallet','pallets','6'),
 ('3','120','27',['81','324'],[('0.90','1.645'),('0.95','1.96')],'USD per shipment','shipments','6')]
summaries={}
for idx,x,sd,ns,cz,units,countunit,limit in forward_data:
    out=heading(r'Actual-value summary: forward construction')
    out+=r'See the \hyperref[diag:intro-forward]{introduction} and \hyperref[diag:symbolic-families]{symbolic procedure}. '+f'All response quantities are in {units}.\n'
    # Two linked panels per sample size keep all four combinations on aligned lanes.
    for n in ns:
        out+=panel(f'Forward cases for $n={n}$',1,r'continues with the same $\bar x,E$ in each lane')
        c=''; records=[]
        for i,(C,z) in enumerate(cz,1):
            se=f(D(sd)/D(n).sqrt()); E=f(D(z)*D(se)); L=f(D(x)-D(E)); U=f(D(x)+D(E)); W=f(2*D(E))
            records.append((C,z,se,E,L,U,W))
            c+=cell('known',i,eq('x',r'\bar x',x)+BR+eq('sd',r'\sigma',sd)+BR+eq('n','n',n)+BR+eq('c','C',C))
            c+=cell('cutoff',i,m(r'\alpha=1-'+C+'='+f(1-D(C)))+BR+eq('c','C',C)+BR+eq('z','z^*',z)+BR+r'Stated construction cutoff')
            c+=cell('uncertainty',i,m(h('se',r'\mathrm{SE}')+r'=\frac{'+h('sd',sd)+r'}{\sqrt{'+h('n',n)+'}}='+h('se',se))+BR+m(h('e','E')+'='+h('z',z)+'('+h('se',se)+')')+BR+m('='+h('e',E)))
            c+=edge('known','cutoff',i)+edge('cutoff','uncertainty',i)
        out+=diagram('c4-forward-start',c,2,height=33)
        out+=panel(f'Forward cases for $n={n}$',2,r'continues from the same $\bar x,E$ in each lane')
        c=''
        for i,(C,z,se,E,L,U,W) in enumerate(records,1):
            c+=cell('bounds',i,m('C='+C)+BR+m('L='+x+'-'+E+'='+h('b',L))+BR+m('U='+x+'+'+E+'='+h('b',U))+BR+m('W=2('+E+')='+W))
            passes=D(W)<=D(limit)
            c+=cell('decision',i,m(W+(r'\leq ' if passes else '>')+limit)+BR+('Meets' if passes else 'Fails')+' the width requirement.'+BR+r'Check: midpoint $='+x+r'$.'+BR+f'At $C={C}$, bounds estimate $\mu$, not individuals.')+edge('bounds','decision',i)
        out+=diagram('c4-forward-end',c,2,height=32)
    out+=f'Choose {ns[-1]} {countunit}: both widths meet the limit of {limit} {units}.\n'
    summaries[f'sol:c4-{idx}-a']=out

# label,L,U,C,z,known,n,sd,x,E,SE,decision
inverse_n={
'1':[
('Report 1','390.4','429.6','0.95','1.96','80','64','80','410','19.6','10',r'$64<100$ and $410<420$: fails both briefing requirements.'),
('Report 2','404.392','445.608','0.99','2.576','80','100','80','425','20.608','8',r'$100\geq100$ and $425\geq420$: qualifies for the briefing.')],
'2':[
('Report 1','68.848','79.152','0.99','2.576','12','36','12','74','5.152','2',r'$36<64$ and $74<76$: fails both supplier-review requirements.'),
('Report 2','75.5325','80.4675','0.90','1.645','15','100','15','78','2.4675','1.5',r'$100\geq64$ and $78\geq76$: qualifies for the supplier review.')],
'3':[
('Report 1','115.065','124.935','0.90','1.645','27','81','27','120','4.935','3',r'$81<100$ and $120<125$: fails both briefing requirements.'),
('Report 2','121.1','130.9','0.95','1.96','30','144','30','126','4.9','2.5',r'$144\geq100$ and $126\geq125$: qualifies for the high-cost briefing.')]}
inverse_sd={
'1':[
('Report 3','416.84','443.16','0.90','1.645','100','100','80','430','13.16','8',r'$\bar x=430>415$ and $\sigma=80>60$: prioritize Report 3.'),
('Report 4','405.2','424.8','0.95','1.96','144','144','60','415','9.8','5',r'$\bar x=415$, $\sigma=60$: lower center and individual spread.')],
'2':[
('Report 3','69.06','74.94','0.95','1.96','64','64','12','72','2.94','1.5',r'$\bar x=72$, $\sigma=12$: lower center and individual spread.'),
('Report 4','76.136','83.864','0.99','2.576','144','144','18','80','3.864','1.5',r'$\bar x=80>72$ and $\sigma=18>12$: prioritize Report 4.')],
'3':[
('Report 3','117.065','126.935','0.90','1.645','64','64','24','122','4.935','3',r'$\bar x=122$, $\sigma=24$: lower center and individual spread.'),
('Report 4','124.848','135.152','0.99','2.576','256','256','32','130','5.152','2',r'$\bar x=130>122$ and $\sigma=32>24$: prioritize Report 4.')]}
for idx,x,sd,ns,cz,units,countunit,limit in forward_data:
    summaries[f'sol:c4-{idx}-b']=inverse_summary('n',inverse_n[idx],r'Actual-value summary: recover $\bar x,n$',units,countunit)
    summaries[f'sol:c4-{idx}-b']+=r'Eligibility concerns the observed evidence; it does not prove that $\mu$ exceeds the reporting threshold.'+'\n'
    summaries[f'sol:c4-{idx}-c']=inverse_summary('sd',inverse_sd[idx],r'Actual-value summary: recover $\bar x,\sigma$',units,countunit)
    summaries[f'sol:c4-{idx}-c']+=r'Compare centers and individual variability only after each independent recovery. The intervals do not prove an ordering of population means or individual values.'+'\n'

audit_a=('Audit A','56.08','63.92','0.95','1.96','16','64','16','60','3.92','2',r'$\bar x_A=60$, $n_A=64$ pallets; $W_A=2(3.92)=7.84$ USD per pallet.')
audit_b=('Audit B','57.06','62.94','0.95','1.96','64','64','12','60','2.94','1.5',r'$\bar x_B=60$, $\sigma_B=12$ USD per pallet; $W_B=5.88$ USD per pallet.')
adv=inverse_summary('n',[audit_a],'Audit A: independent recovery','USD per pallet','pallets')
adv+=inverse_summary('sd',[audit_b],'Audit B: independent recovery','USD per pallet','pallets')
adv+=heading('Audit B: subsequent 99\% construction and width comparison')
c=cell('known',1,eq('x',r'\bar x','60')+BR+eq('sd',r'\sigma','12')+BR+eq('n','n','64')+' pallets'+BR+eq('c','C','0.99'))
c+=cell('cutoff',1,m(r'\alpha=0.01')+BR+eq('z','z^*','2.576')+BR+r'Stated 99\% cutoff')
c+=cell('uncertainty',1,m(h('se',r'\mathrm{SE}')+r'=12/\sqrt{64}='+h('se','1.5'))+BR+m(h('e','E')+'=2.576(1.5)')+BR+m('='+h('e','3.864')))+edge('known','cutoff',1)+edge('cutoff','uncertainty',1)
adv+=panel('Audit B at 99\%',1,r'continues with $\bar x_B=60$, $E=3.864$ USD')+diagram('c4-forward-start',c,height=36)
c=cell('bounds',1,m('L=60-3.864='+h('b','56.136'))+BR+m('U=60+3.864='+h('b','63.864'))+BR+m('W=2(3.864)=7.728'))
c+=cell('decision',1,r'Check center: 60 USD.'+BR+m('5.88<7.728<7.84')+BR+r'B at 99\% is wider than B at 95\%, but narrower than A at 95\%.')+edge('bounds','decision',1)
adv+=panel('Audit B at 99\%',2,r'continues from $\bar x_B=60$, $E=3.864$ USD')+diagram('c4-forward-end',c,height=33)
adv+=r'At 95\%, $W_B/W_A=5.88/7.84=12/16=0.75$: equal $n,C$ isolate the population SD effect. Each audit estimates its own $\mu$; $\bar x_A=\bar x_B=60$ does not establish $\mu_A=\mu_B$.'+'\n'
summaries['sol:c4-advanced-1']=adv

adv=heading('Actual-value summary: rounded courier report')
adv+=r'See the \hyperref[diag:intro-rounded]{detailed rounded-report introduction}. All response quantities are in thousand COP per courier; $n$ counts couriers.'+'\n'
c=cell('known',1,m('[L_r,U_r]=[390,430]')+BR+r'Nearest whole thousand COP'+BR+eq('sd',r'\sigma','80')+BR+eq('c','C','0.95')+BR+eq('z','z^*','1.96'))
c+=cell('center',1,r'If displayed limits were exact:'+BR+m(r'\bar x_r=(390+430)/2')+BR+m('=410')+BR+m('E_r=(430-390)/2=20')+BR+m('n_r=(1.96(80)/20)^2')+BR+m('=61.4656')+BR+r'Not an integer recovery')
c+=cell('test',1,r'With $\bar x=410$, $\sigma=80$:'+BR+m(r'n=60:\ \mathrm{SE}=80/\sqrt{60}')+BR+m(r'\approx10.32796')+BR+m(r'E=1.96(80)/\sqrt{60}')+BR+m(r'\approx20.24279')+BR+m(r'n=64:\ \mathrm{SE}=80/8=10')+BR+m('E=1.96(10)=19.6'))
c+=edge('known','center',1)+edge('center','test',1)
adv+=panel('Rounded courier report',1,'continues with candidate centers and margins')+diagram('c4-rounded-start',c,height=67)
c=cell('rounded',1,m(r'n=60,\ \bar x=410:')+BR+m(r'\approx[389.75721,430.24279]')+BR+m(r'\longrightarrow[390,430]'))
c+=cell('decision',1,r'Compatible count: 60.'+BR+r'Unrounded width $\approx40.48558$.')
c+=cell('rounded',2,m(r'n=64,\ \bar x=410:')+BR+m('[390.4,429.6]')+BR+m(r'\longrightarrow[390,430]'))
c+=cell('decision',2,r'Compatible count: 64.'+BR+r'Unrounded width $=39.2$; the display hides the difference.')
c+=cell('rounded',3,m(r'n=64,\ \bar x=410.05:')+BR+m('[390.45,429.65]')+BR+m(r'\longrightarrow[390,430]'))
c+=cell('decision',3,r'Compatible alternative center: 410.05.'+BR+r'The exact mean is not uniquely recoverable either.')
for i in range(1,4): c+=edge('rounded','decision',i)
adv+=panel('Rounded courier report',2,'continues from candidate unrounded endpoints')+diagram('c4-rounded-end',c,3,height=30)
adv+=r'Three matches disprove unique recovery. $\lceil61.4656\rceil=62$ plans a minimum count for $E\leq20$; it does not recover history. Request finer limits or the original count. The rounded interval estimates $\mu$, not individual earnings.'+'\n'
summaries['sol:c4-advanced-2']=adv

for label,block in summaries.items():
    start=s.index(r'\label{'+label+'}')
    anchor=s.index(r'\secInicio',start)
    s=s[:anchor]+'\n% BEGIN procedure summary '+label+'\n'+block+'% END procedure summary '+label+'\n'+s[anchor:]

s=s.replace(chr(8)+'ar',r'\bar')
# Keep a linked panel's title and its unbreakable picture on the same page.
# This is task authoring, not a change to the deployed neutral API.
panel_pattern=r'\\Needspace\{28mm\}(\n\\par\\noindent\\textbf\{[^\n]+\}\n)(\\begin\{PracticeProcedure\}\[mode=(?:compact|detailed),lane height=(\d+)mm,heading height=18mm\]\{[^}]+\}\{(\d+)\})'
def reserve_panel(match):
    mm=int(match[3])*int(match[4])+38
    return '\\Needspace{'+str(mm)+'mm}'+match[1]+match[2]
s=re.sub(panel_pattern,reserve_panel,s)
# Keep each solution-summary heading and units with its first complete panel.
for label in summaries:
    start=s.index('% BEGIN procedure summary '+label)
    stop=s.index('% END procedure summary '+label,start)
    block=s[start:stop]
    panel_reserves=re.findall(r'\\Needspace\{(\d+)mm\}',block)
    if len(panel_reserves)>1:
        block=block.replace('\\Needspace{'+panel_reserves[0]+'mm}',
                            '\\Needspace{'+str(int(panel_reserves[1])+18)+'mm}',1)
        s=s[:start]+block+s[stop:]
s=s.replace(r'\phantomsection\label{diag:intro-sd}',r'\Needspace{75mm}'+'\n'+r'\phantomsection\label{diag:intro-sd}')
# Highlight selected candidate inputs and endpoints with the existing roles.
for plain,marked in [
    (r'$[L_r,U_r]=[48,52]$',m('['+h('b','L_r')+','+h('b','U_r')+']=['+h('b','48')+','+h('b','52')+']')),
    (r'$[L_r,U_r]=[390,430]$',m('['+h('b','L_r')+','+h('b','U_r')+']=['+h('b','390')+','+h('b','430')+']')),
    (r'$\bar x=50,\ n=100$',m(h('x',r'\bar x')+'='+h('x','50')+', '+h('n','n')+'='+h('n','100'))),
    (r'$\bar x=50,\ n=64$',m(h('x',r'\bar x')+'='+h('x','50')+', '+h('n','n')+'='+h('n','64'))),
    (r'$n=60,\ \bar x=410:$',m(h('n','n')+'='+h('n','60')+', '+h('x',r'\bar x')+'='+h('x','410')+':')),
    (r'$n=64,\ \bar x=410:$',m(h('n','n')+'='+h('n','64')+', '+h('x',r'\bar x')+'='+h('x','410')+':')),
    (r'$n=64,\ \bar x=410.05:$',m(h('n','n')+'='+h('n','64')+', '+h('x',r'\bar x')+'='+h('x','410.05')+':')),
]:
    s=s.replace(plain,marked)
# Keep each worked summary's last panel, closing explanation, and existing
# return navigation in one natural-size block. This prevents arrow-only pages.
for label in summaries:
    start=s.index('% BEGIN procedure summary '+label)
    stop=s.index('% END procedure summary '+label,start)
    reserves=list(re.finditer(r'\\Needspace\{\d+mm\}',s[start:stop]))
    panelstart=start+reserves[-1].start()
    nav=s.index('\\secInicio',stop)
    navend=s.index('\n',nav)
    s=s[:navend]+'\n\\end{minipage}\\par'+s[navend:]
    s=s[:nav]+'\\par\\addvspace{5mm}% Clearance above the upward-offset navigation.\n'+s[nav:]
    s=s[:panelstart]+'\\par\\noindent\\begin{minipage}{\\linewidth}\n'+s[panelstart:]
assert not any(ord(c)<32 and c not in '\n\r\t' for c in s)
DEST.write_text(s,encoding='utf-8',newline='\n')
print(f'Integrated {len(summaries)} solution summaries; {s.count(chr(92)+"begin{PracticeProcedure}")} linked panels.')
