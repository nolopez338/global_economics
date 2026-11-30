from pathlib import Path
from decimal import Decimal as D
from statistics import NormalDist
import re, json, hashlib, csv, math, sys

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
DEST = ROOT / 'book/grade11/term_2/4-learning_evidences'
STEM = 'G11_T2_L1_C1C2_exam'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write_new(p, s):
    with p.open('x', encoding='utf-8', newline='\n') as f: f.write(s)
def fmt(x):
    x = D(str(x))
    return format(x, 'f').rstrip('0').rstrip('.') if '.' in format(x,'f') else str(x)
def signed(x): return ('+' if x > 0 else '') + fmt(x)
def unwrap(s):
    pattern = r'\\(?:Ctwo\w+|Pop|Sam|SSD|PP|SP)\{([^{}]*)\}'
    while re.search(pattern,s): s=re.sub(pattern,lambda m:m[1],s)
    return s

if not (WORK/'preserved-sha256.json').exists():
    paths = set(DEST.rglob('*')) | set((ROOT/'book/preamble').rglob('*'))
    paths |= {p for p in ROOT.rglob(STEM+'*') if WORK not in p.parents}
    manifest = {str(p.relative_to(ROOT)):sha(p) for p in sorted(paths) if p.is_file()}
    write_new(WORK/'preserved-sha256.json', json.dumps(manifest,indent=2))

source_exam=(DEST/(STEM+'.tex')).read_text(encoding='utf-8')
source_sol=(DEST/(STEM+'_solution.tex')).read_text(encoding='utf-8')
for v in ('', '_1','_2'):
    for suffix in (v, '_solution'+v):
        p=DEST/(STEM+suffix+'.tex')
        # Complete read-only inspection artifacts, normalized for review.
        q=WORK/(p.stem+'-normalized.txt')
        if not q.exists(): write_new(q,unwrap(p.read_text(encoding='utf-8')))

Z={D('80'):D('1.282'),D('90'):D('1.645'),D('95'):D('1.960'),D('96'):D('2.054'),D('97'):D('2.170'),D('98'):D('2.326'),D('99'):D('2.576'),D('99.9'):D('3.291')}
for c,z in Z.items():
    assert round(NormalDist().inv_cdf((1+float(c)/100)/2),3)==float(z)

def dataset(N,n,a,b,sa,sb,ka,kb,sigma,mu,levels,centers=None,counts=None):
    dec=lambda x:D(str(x))
    return dict(N=dec(N),n=dec(n),a=dec(a),b=dec(b),sa=dec(sa),sb=dec(sb),ka=dec(ka),kb=dec(kb),sigma=dec(sigma),mu=dec(mu),levels=list(map(dec,levels)),centers=list(map(dec,centers)) if centers else None,counts=list(map(dec,counts)) if counts else None)

DATA={
 'original':[
  dataset(200000,100,240,252,58,66,40,55,60,245,[95],[236,244,250,258,230,247,242,254,233,246]),
  dataset(500000,144,82,79,33,39,54,72,36,84,[90,99],counts=[176,20,4]),
  dataset(100000,64,32,34,7,9,24,32,8,33,[95],[32,33,34,35,32.5])],
 '1':[
  dataset(280000,196,310,326,92,103,49,98,98,315,[80,98],[300,312,320,334,302,318,308,330,298,316]),
  dataset(800000,400,110,105,74,83,120,260,80,113,[80,98],counts=[185,55,10]),
  dataset(250000,100,46,51,12,16,20,45,15,48,[90],[46,48,49,51,45])],
 '2':[
  dataset(640000,256,374,395,121,136,96,176,144,382,[90,99],[361,378,389,407,365,385,371,402,360,399]),
  dataset(540000,324,138,130,96,109,81,243,108,141,[90,99],counts=[152,44,4]),
  dataset(240000,144,64,72,17,23,36,90,27,67,[98],[65,68,70,74,63])],
 '3':[
  dataset(500000,400,680,709,147,170,120,240,160,690,[99.9],[674,695,705,720,660,686,676,723,661,702]),
  dataset(640000,256,196,185,103,117,112,208,112,201,[95,99.9],counts=[264,48,8]),
  dataset(320000,400,74,85,29,38,140,260,35,77,[99],[75,79,83,70,84])],
 '4':[
  dataset(960000,576,940,975,245,272,252,468,264,952,[96],[926,943,962,981,919,947,929,989,922,980]),
  dataset(720000,576,278,261,178,197,180,504,192,286,[96,97],counts=[324,52,24]),
  dataset(256000,256,92,106,36,47,104,232,40,97,[99.9],[82,108,96,111,87])]
}

# Contexts are established before data are rendered or solutions are written.
CONTEXT={
 '3':[
  dict(title='Freelance translation contracts', unit='contracts', singular='contract', scope='completed freelance translation contracts in an international marketplace\'s Latin American register during January 2027', measure='translation fee', condition='payment of an advance before work began', yes='an advance was paid before work began', place='Latin America',period='January 2027', intro='A labor-market review examines freelance translation work sold through an international marketplace.'),
  dict(title='Agricultural seed purchases',unit='invoices',singular='invoice',scope='completed seed-purchase invoices issued by participating agricultural cooperatives in central Colombia during February 2027',measure='seed-purchase expenditure',condition='use of a soil-test recommendation for the purchase',yes='a soil-test recommendation was used for the purchase',place='central Colombia',period='February 2027',intro='An agricultural procurement review examines farmers\' purchases of seed from cooperatives.'),
  dict(title='Bicycle rental deposits',unit='rentals',singular='rental',scope='completed bicycle rentals in a European bicycle-sharing network during March 2027',measure='refundable rental deposit',condition='selection of a child seat',yes='a child seat was selected',place='Europe',period='March 2027',intro='A bicycle-sharing network studies the refundable deposits collected for its rentals.')],
 '4':[
  dict(title='Fishing-auction revenues',unit='lots',singular='lot',scope='completed fish-lot sales in a Pacific-coast auction network in Colombia during April 2027',measure='auction revenue per lot',condition='presence of a verified cold-chain certificate',yes='a verified cold-chain certificate was present',place='Colombia\'s Pacific coast',period='April 2027',intro='A fisheries marketing review examines the proceeds from auctioned fish lots.'),
  dict(title='Equipment lease payments',unit='leases',singular='lease',scope='active equipment leases in a national leasing network in Colombia throughout May 2027',measure='monthly lease payment',condition='inclusion of a preventive-maintenance package',yes='a preventive-maintenance package was included',place='Colombia',period='May 2027',intro='An equipment-leasing review examines payments for machinery used by firms.'),
  dict(title='Craft workshop enrollment fees',unit='enrollments',singular='enrollment',scope='completed enrollments in a Latin American craft-training network during June 2027',measure='workshop enrollment fee',condition='inclusion of a materials kit',yes='a materials kit was included',place='Latin America',period='June 2027',intro='A craft-training network studies the fees charged for enrollment in its workshops.')]
}

def calc(d):
    r=dict(pa=d['ka']/d['n'],pb=d['kb']/d['n'],dm=d['b']-d['a'],ds=d['sb']-d['sa'],se=d['sigma']/d['n'].sqrt(),frac=d['n']/d['N']*100)
    r['dp']=(r['pb']-r['pa'])*100
    r['levels']=[]
    for i,c in enumerate(d['levels']):
        alpha=1-c/100;tail=alpha/2;z=Z[c];moe=z*r['se'];lo=d['a']-moe;hi=d['a']+moe
        if d['centers']:
            intervals=[(m-moe,m+moe) for m in d['centers']]
            cover=sum(l<=d['mu']<=u for l,u in intervals);total=len(intervals)
            assert all(l!=d['mu'] and u!=d['mu'] for l,u in intervals)
        else:
            cover=d['counts'][0] if i==0 else d['counts'][0]+d['counts'][1]
            total=sum(d['counts']);intervals=None
        cov=D(cover)/D(total)*100
        r['levels'].append(dict(c=c,alpha=alpha,tail=tail,z=z,quantile=1-tail,moe=moe,lo=lo,hi=hi,width=hi-lo,cover=D(cover),total=D(total),miss=D(total)-D(cover),cov=cov,error=abs(cov-c),intervals=intervals))
    return r

def steps(d):
    r=calc(d);s={}
    def add(k,op,deps,operands,result): s[k]=dict(operation=op,dependencies=deps,operand_count=len(operands),operands=list(map(str,operands)),result=str(result))
    for k in ('N','n','a','b','sa','sb','ka','kb','sigma','mu'): add('given.'+k,'given',[],[],d[k])
    add('proportion.A','divide',['ka','n'],[d['ka'],d['n']],r['pa'])
    add('proportion.B','divide',['kb','n'],[d['kb'],d['n']],r['pb'])
    add('proportion.A.percent','multiply',['proportion.A'],[r['pa'],100],r['pa']*100)
    add('proportion.B.percent','multiply',['proportion.B'],[r['pb'],100],r['pb']*100)
    add('change.mean','subtract',['b','a'],[d['b'],d['a']],r['dm'])
    add('change.SD','subtract',['sb','sa'],[d['sb'],d['sa']],r['ds'])
    add('change.proportion.subtract','subtract',['proportion.B','proportion.A'],[r['pb'],r['pa']],r['pb']-r['pa'])
    add('change.proportion.scale','multiply',['change.proportion.subtract'],[r['pb']-r['pa'],100],r['dp'])
    add('sampling.fraction.divide','divide',['n','N'],[d['n'],d['N']],d['n']/d['N'])
    add('sampling.fraction.scale','multiply',['sampling.fraction.divide'],[d['n']/d['N'],100],r['frac'])
    add('SE.root','sqrt',['n'],[d['n']],d['n'].sqrt())
    add('SE.divide','divide',['sigma','SE.root'],[d['sigma'],d['n'].sqrt()],r['se'])
    if d['counts']:
        for i,v in enumerate(d['counts']): add('category.'+str(i),'given',[],[],v)
        add('category.total','add',['category.0','category.1','category.2'],d['counts'],sum(d['counts']))
        add('category.wide.cover','add',['category.0','category.1'],d['counts'][:2],sum(d['counts'][:2]))
        add('category.narrow.miss','add',['category.1','category.2'],d['counts'][1:],sum(d['counts'][1:]))
    for i,a in enumerate(r['levels']):
        p=f'level.{i}.'
        add(p+'confidence','given',[],[],a['c'])
        add(p+'alpha','subtract',[p+'confidence'],[1,a['c']/100],a['alpha'])
        add(p+'tail','divide',[p+'alpha'],[a['alpha'],2],a['tail'])
        add(p+'critical','reference_lookup',[p+'confidence'],[a['c']],a['z'])
        add(p+'margin','multiply',[p+'critical','SE.divide'],[a['z'],r['se']],a['moe'])
        add(p+'lower','subtract',['a',p+'margin'],[d['a'],a['moe']],a['lo'])
        add(p+'upper','add',['a',p+'margin'],[d['a'],a['moe']],a['hi'])
        add(p+'interval','pair',[p+'lower',p+'upper'],[a['lo'],a['hi']],f"[{a['lo']},{a['hi']}]")
        add(p+'width.subtract','subtract',[p+'upper',p+'lower'],[a['hi'],a['lo']],a['width'])
        add(p+'width.double','multiply',[p+'margin'],[2,a['moe']],a['width'])
        if a['intervals']:
            flags=[]
            for j,((l,u),m) in enumerate(zip(a['intervals'],d['centers'])):
                add(p+f'subsequent.{j}.lower','subtract',[f'mean.{j}',p+'margin'],[m,a['moe']],l)
                add(p+f'subsequent.{j}.upper','add',[f'mean.{j}',p+'margin'],[m,a['moe']],u)
                flag=l<=d['mu']<=u;flags.append(int(flag))
                add(p+f'subsequent.{j}.check','inclusive_between',[f'interval.{j}','mu'],[l,d['mu'],u],flag)
                add(p+f'subsequent.{j}.width','subtract',[f'interval.{j}'],[u,l],u-l)
                add(p+f'subsequent.{j}.center.sum','add',[f'interval.{j}'],[l,u],l+u)
                add(p+f'subsequent.{j}.center.half','divide',[f'center.sum.{j}'],[l+u,2],(l+u)/2)
            add(p+'cover.count','count_true',[f'check.{j}' for j in range(len(flags))],flags,a['cover'])
        else: add(p+'cover.count','copy_category' if i==0 else 'add_categories',['category.0'] if i==0 else ['category.0','category.1'],[d['counts'][0]] if i==0 else d['counts'][:2],a['cover'])
        add(p+'coverage.divide','divide',[p+'cover.count','subsequent.total'],[a['cover'],a['total']],a['cov']/100)
        add(p+'coverage.percent','multiply',[p+'coverage.divide'],[a['cov']/100,100],a['cov'])
        add(p+'error.subtract','subtract',[p+'coverage.percent',p+'confidence'],[a['cov'],a['c']],a['cov']-a['c'])
        add(p+'error.absolute','abs',[p+'error.subtract'],[a['cov']-a['c']],a['error'])
    return s

if __name__=='__main__':
    print('Snapshot:',len(json.loads((WORK/'preserved-sha256.json').read_text())),'files')
    for v in DATA:
        print(v,[(fmt(calc(d)['se']),[(fmt(a['c']),fmt(a['cover']),fmt(a['cov']),fmt(a['error'])) for a in calc(d)['levels']]) for d in DATA[v]])
