"""Generate this activity's two local five-stage map families."""
from pathlib import Path
root=Path(__file__).resolve().parents[2]
folder=root/'book/grade11/term_2/1-practice_activities'
def h(role,value): return '\\'+role+'{'+str(value)+'}'
def n(v): return h('HLObservationCount',v)
def z(v): return h('HLCriticalValue',v)
def m(v): return h('HLMarginOfError',v)
def sd(v): return h('HLSampleSD',v)
def pop(v): return h('HLPopulationSD',v)
def k(v): return h('GTenHLSecond',v)
def p(v): return h('GTenHLThird',v)
def t(v): return h('GTenHLValue',v)
def b(v): return h('HLIntervalBounds',v)
def c(v): return h('HLConfidence',v)
M=m(r'\mathrm{MoE}'); M0=m(r'\mathrm{MoE}_0'); SE=h('HLStandardError',r'\mathrm{SE}')
K=k('K'); P=p('P'); T=t('T')
def math(v):return '$'+v+'$'
def items(values):return '\n'+r'{\raggedright\setlength{\topsep}{2pt}\begin{itemize}\setlength{\itemsep}{1pt}\setlength{\parsep}{0pt}'+'\n'+'\n'.join(r'\item '+v for v in values)+'\n'+r'\end{itemize}}'
parts=[r'''% Local C4 decision maps; shared libraries and highlight toggles are unchanged.
\PPDeclareFamily{c4cost}{
 \PPStage{inputs}{Extract information on study and cost inputs}
 \PPStage{collection}{Collection cost}
 \PPStage{uncertainty}{Standard error and margin}
 \PPStage{penalty}{Uncertainty penalty}
 \PPStage{total}{Combine costs and compare}}
\PPDeclareFamily{c4sample}{
 \PPStage{inputs}{Extract relevant information}
 \PPStage{margin}{Obtain the Margin of Error}
 \PPStage{sample}{Estimate the sample SD}
 \PPStage{smax}{Find largest SD}
 \PPStage{moemax}{Find largest Margin of Error}}
% Each argument supplies content; headings and dependency edges stay identical.
\newcommand{\CfourCostMap}[5]{%
\begin{PracticeMap}[mode=compact]{c4cost}
\PPRow{\PPStageCard{inputs}{inputs}{#1}}
\PPRow{\PPStageCard{collection}{collection}{#2}\PPStageCard{uncertainty}{uncertainty}{#3}}
\PPRow{\PPStageCard[width=fit]{penalty}{penalty}{#4}}
\PPRow{\PPStageCard{total}{total}{#5}}
\PPConnect{inputs}{collection}{}
\PPConnect{inputs}{uncertainty}{}
\PPConnect{uncertainty}{penalty}{}
\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{collection}{total}{-- (2mm,0 |- \PPNode{collection}.west) |-}{}
\PPConnect{penalty}{total}{}
\end{PracticeMap}}
\newcommand{\CfourSampleMap}[5]{%
\begin{PracticeMap}[mode=compact]{c4sample}
\PPRow{\PPStageCard{inputs}{inputs}{#1}}
\PPRow{\PPStageCard{margin}{margin}{#2}}
\PPRow{\PPStageCard{sample}{sample}{#3}}
\PPRow{\PPStageCard{smax}{smax}{#4}\PPStageCard{moemax}{moemax}{#5}}
\PPConnect{inputs}{margin}{}
\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{inputs}{sample}{-- (2mm,0 |- \PPNode{inputs}.west) |-}{}
\PPConnect{margin}{sample}{}
\PPConnect{sample}{smax}{}
\PPRoute[ppd/from anchor=east,ppd/to anchor=east]{margin}{moemax}{-- (\linewidth-2mm,0 |- \PPNode{margin}.east) |-}{}
\end{PracticeMap}}
''']
def wrapper(name,label,title,renderer,content,comment=''):
    parts.append('\\newcommand{\\'+name+'}{%\n'+r'\par\noindent\begin{minipage}{\linewidth}\phantomsection\label{'+label+'}\n'+r'\textbf{'+title+r'}\par'+'\n'+comment+'\n'+'\\'+renderer+'\n'+'\n'.join('{'+x+'}' for x in content)+'\n'+r'\end{minipage}\par\addvspace{3mm}}'+'\n')
costrule=math(K+'='+k('a')+n('n'))
serule=math(SE+'='+pop(r'\sigma')+r'/\sqrt{'+n('n')+'}')
moerule=math(M+'='+z('z^*')+SE)
penrule=math(P+'='+p('b')+r'(e^{'+M+'/'+M0+'}-1)')
totalrule=math(T+'='+K+'+'+P)
marginrule=math(M+'=('+b('U')+'-'+b('L')+')/2')
sdrule=math(sd('s')+r'\approx '+M+r'\sqrt{'+n('n')+'}/'+z('z^*'))
wrapper('CfourIntroCost','diag:intro-cost','Task 1: cost summary for introductory example 1','CfourCostMap',[
items([math(h('HLSampleMean',r'\bar x')+'='+h('HLSampleMean',420))+'; known '+math(pop(r'\sigma')+'='+pop(50))+' thousand COP per courier.',math(n('n')+'='+n(100))+' couriers; '+math(c('C')+'='+c(r'95\%'))+' gives '+math(z('z^*')+'='+z(1.96))+'.',math(k('a')+'='+k('4{,}000'))+' COP/observation; '+math(p('b')+'='+p('400{,}000'))+' COP; '+math(M0+'='+m(10))+' thousand COP per courier.']),
costrule+r'\\'+math(K+'='+k('4{,}000')+'('+n(100)+')')+r'\\'+math('='+k('400{,}000'))+' COP.',
serule+r'\\'+math(SE+'='+pop(50)+r'/\sqrt{'+n(100)+'}='+h('HLStandardError',5))+r'\\'+math(M+'='+z(1.96)+'('+h('HLStandardError',5)+')='+m(9.8))+r'\\Thousand COP per courier.',
penrule+r'\\'+math(P+'='+p('400{,}000')+r'(e^{'+m(9.8)+'/'+m(10)+r'}-1)\approx '+p('665{,}782.50'))+' COP.',
math(T+'='+K+'+'+P+r'\approx '+t('1{,}065{,}782.50'))+' COP.\\For offered alternatives, repeat the calculation and choose the lowest unrounded total.'],
'Arrows carry calculation inputs. The two monetary components join separately at total cost; this example evaluates one study.')
wrapper('CfourSymbolicCost','diag:symbolic-cost',r'Task 1: symbolic cost procedure (\hyperref[diag:intro-cost]{detailed example})','CfourCostMap',[
items(['For each offered study: supplied '+math(n('n'))+', '+math(h('HLSampleMean',r'\bar x'))+' and known '+math(pop(r'\sigma'))+'.',math(c('C')+'=1-'+h('HLTailArea',r'\alpha'))+' selects the supplied '+math(z('z^*'))+'.',math(k('a'))+': currency per observation; '+math(p('b'))+': currency; '+math(M0)+': response units, as for '+math(pop(r'\sigma'))+'.']),
costrule+' (currency).',serule+r'\\'+moerule+r'\\Both in response units.',penrule+r'\\'+math(M+'/'+M0)+' is unitless; '+math(P)+' is currency.',totalrule+' (currency).\\Compare unrounded totals across the offered studies; select the lowest total. All sample sizes are supplied.'])
costs=[
('Courier','Courier','80',[64,100,144,196,256],'95',1.96,'4000','400000','10','196','40/7','11.2','784{,}000.00','825{,}941.68','1{,}609{,}941.68','COP','thousand COP per courier','43{,}594.47'),
('Warehouse','Warehouse','12',[36,64,100,144,196],'95',1.96,'2','250','2','144','1','1.96','288.00','416.11','704.11','USD','USD per pallet','16.98'),
('Freight','Freight','27',[81,144,225,324,441],'90',1.645,'2','350','4','144','2.25','3.70125','288.00','532.93','820.93','USD','USD per shipment','12.83'),
('AdvancedOne','Advanced 1','12',[64,144,196,256],'95',1.96,'2','250','2','144','1','1.96','288.00','416.11','704.11','USD','USD per pallet',None),
('AdvancedTwo','Advanced 2','80',[60,64,100],'95',1.96,'4000','400000','10','64','10','19.6','256{,}000.00','2{,}439{,}730.83','2{,}695{,}730.83','COP','thousand COP per courier',None)]
for key,title,sigma,ns,conf,cutoff,a,scale,ref,win,se,moe,coll,pen,tot,currency,unit,gap in costs:
    offered=math(n('n')+r'\in\{'+','.join(n(v) for v in ns)+r'\}')+' observations.'
    levels=math(c('C')+'='+c(conf+r'\%'))+'; '+math(z('z^*')+'='+z(cutoff))+'.'
    extra=''
    if key=='Freight': levels='Each count is offered at '+math(c(r'90\%'))+' or '+math(c(r'95\%'))+'; '+math(z('z^*'))+' is '+math(z(1.645))+' or '+math(z(1.96))+', respectively.'
    if key=='AdvancedOne':
        offered='Offer groups A--D: '+math(n('n'))+' = '+', '.join(math(n(v)) for v in ns)+', respectively.'
        levels='Every group: '+math(c(r'95\%'))+' or '+math(c(r'99\%'))+'; '+math(z('z^*'))+' = '+math(z(1.96))+' or '+math(z(2.576))+', respectively.'
        extra='Choose offer group B (row 2): '
    if key=='AdvancedTwo':
        offered='A: '+math(n(60))+', '+math(c(r'95\%'))+'; B: '+math(n(64))+', '+math(c(r'95\%'))+'; C: '+math(n(100))+', '+math(c(r'99\%'))+'.'
        levels='Cutoffs: A and B '+math(z(1.96))+'; C '+math(z(2.576))+'.'
        extra='Choose study B (row 2): '
    if not extra: extra='Choose '
    content=[items([offered+' '+levels,'Known '+math(pop(r'\sigma')+'='+pop(sigma))+' '+unit+'.',math(k('a')+'='+k(a))+' '+currency+'/observation; '+math(p('b')+'='+p(scale))+' '+currency+'; '+math(M0+'='+m(ref))+' '+unit+'.']),
    costrule+r'\\'+math(K+'='+k(a)+'('+n(win)+')')+r'\\'+math('='+k(coll))+' '+currency+'.',
    math(SE+'='+pop(sigma)+r'/\sqrt{'+n(win)+'}='+h('HLStandardError',se))+r'\\'+math(M+'='+z(cutoff)+'('+h('HLStandardError',se)+')='+m(moe))+r'\\'+unit+'.',
    penrule+r'\\'+math(P+'='+p(scale)+r'(e^{'+m(moe)+'/'+m(ref)+r'}-1)\approx '+p(pen))+' '+currency+'.',
    math(T+'='+K+'+'+P+r'\approx '+t(tot))+' '+currency+'.\\Compare all '+str(len(ns)*(2 if key in ('Freight','AdvancedOne') else 1))+' unrounded totals. '+extra+math(n('n')+'='+n(win))+' at '+math(c(conf+r'\%'))+'.'+(' Next cheapest costs '+math(t(gap))+' '+currency+' more.' if gap else '')]
    wrapper('Cfour'+key+'Cost','map:Cfour'+key+'Cost',title+r': total-cost summary (\hyperref[diag:symbolic-cost]{method})','CfourCostMap',content)
# Task 2 maps use the same formula chain and two independent result cards.
wrapper('CfourSymbolicSample','diag:symbolic-sample',r'Task 2: symbolic comparison (\hyperref[diag:intro-sample]{detailed example})','CfourSampleMap',[
'Each independent report supplies '+math(b('L'))+', '+math(b('U'))+', '+math(n('n'))+' and '+math(z('z^*'))+'. The approximate normal construction used sample SD; population SD is unknown. Check whether endpoints are exact relative to the stated cutoff or rounded.',marginrule+' (response units). For rounded endpoints, use nominal values and assess rounding bounds.',sdrule+' (response units).\\Estimate sample variability used in the construction.', 'Compare '+math(sd('s'))+' across studies.\\Identify the study, estimated value and units.', 'Compare '+math(M)+' across studies.\\Identify the study, margin and units.'])
studies=[
('Intro','Introductory example 2',[100,400],[1.645,1.645],['48.355','48.76625'],['51.645','51.23375'],['1.645','1.23375'],['10','15'],'USD per pallet',1,0),
('Courier','Courier',[100,100,400,400],[1.645,1.96,1.645,1.96],['396.84','396.28','400.13','401.18'],['423.16','423.72','419.87','418.82'],['13.16','13.72','9.87','8.82'],['80','70','120','90'],'thousand COP per courier',2,1),
('Warehouse','Warehouse',[36,36,144,144],[1.645,1.96,1.645,1.96],['70.71','70.57','71.12125','71.55'],['77.29','77.43','76.87875','76.45'],['3.29','3.43','2.87875','2.45'],['12','10.5','21','15'],'USD per pallet',2,1),
('Freight','Freight',[81,81,324,324],[1.645,1.96,1.645,1.96],['115.065','114.61','115.8875','116.08'],['124.935','125.39','124.1125','123.92'],['4.935','5.39','4.1125','3.92'],['27','24.75','45','36'],'USD per shipment',2,1),
('AdvancedOne','Advanced 1',[64,144,196,256],[1.96,1.96,1.645,2.576],['69.06','72.04','73.32','71.53'],['74.94','75.96','76.68','74.47'],['2.94','1.96','1.68','1.47'],['12','12','14.2979','9.1304'],'USD per pallet',2,0),
('AdvancedTwo','Advanced 2',[60,64,400],[1.96,1.96,2.576],['390','392','397'],['430','428','423'],['20','18','13'],['79.0405','73.4694','100.9317'],'thousand COP per courier',2,0)]
for key,title,ns,zs,ls,us,ms,ss,unit,si,mi in studies:
    ids=['First study','Second study'] if key=='Intro' else list('ABCD')[:len(ns)]
    inputs='Independent approximate normal reports using sample SD; population SD unknown.'+r'\\'+'In '+('first--second' if key=='Intro' else 'A--'+ids[-1])+' order: '+math(n('n')+'=('+','.join(n(v) for v in ns)+')')+'; '+math(z('z^*')+'=('+','.join(z(v) for v in zs)+')')+'.'+r'\\'
    inputs+=('Endpoints rounded to the nearest whole thousand COP; nominal margins below have error at most '+math(m('0.5'))+'.' if key=='AdvancedTwo' else 'Endpoints are exact relative to the stated construction cutoffs.')+' Response quantities: '+unit+'.'
    margins=marginrule+r'\\' + r'\\'.join(id+': '+math('('+b(u)+'-'+b(l)+')/2='+m(e)) for id,l,u,e in zip(ids,ls,us,ms))
    estimates=sdrule+r'\\'+r'\\'.join(id+': '+math(m(e)+r'\sqrt{'+n(count)+'}/'+z(cut)+r'\approx '+sd(v)) for id,e,count,cut,v in zip(ids,ms,ns,zs,ss))
    sdresult=ids[si]+': '+math(sd(ss[si]))+' '+unit+'.'
    mresult=ids[mi]+': '+math(m(ms[mi]))+' '+unit+'.'
    if key=='AdvancedTwo':
        sdresult+=r'\\SD bounds: A '+math('['+sd('77.0645')+','+sd('81.0165')+']')+'; B '+math('['+sd('71.4286')+','+sd('75.5102')+']')+'; C '+math('['+sd('97.0497')+','+sd('104.8137')+']')+'. C stays largest.'
        mresult+=r'\\Margin bounds: A '+math('['+m('19.5')+','+m('20.5')+']')+'; B '+math('['+m('17.5')+','+m('18.5')+']')+'; C '+math('['+m('12.5')+','+m('13.5')+']')+'. A stays largest.'
    label='diag:intro-sample' if key=='Intro' else 'map:Cfour'+key+'Sample'
    wrapper('Cfour'+key+'Sample',label,title+r': sample SD and Margin of Error'+('' if key=='Intro' else r' (\hyperref[diag:symbolic-sample]{method})'),'CfourSampleMap',[inputs,margins,estimates,sdresult,mresult],'Arrows supply the quantities for each calculation and keep the two comparisons separate.')
output='\n'.join(parts)
for word in ('For','Compare','Estimate','Identify'):
    output=output.replace('\\'+word+' ',r'\\'+word+' ')
(folder/'G11_T2_L1_C4_decision_maps.tex').write_text(output,encoding='utf-8')
print('Wrote seven cost maps and seven sample-SD maps.')
