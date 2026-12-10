from pathlib import Path
import re, json

root=Path(__file__).resolve().parents[2]
target=root/'book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex'
source=(Path(__file__).parent/'before.tex').read_text(encoding='utf-8')

def split_top(s, token):
    result=[]; start=0; depth=0; i=0; inmath=False
    while i<len(s):
        if s[i]=='$' and (i==0 or s[i-1]!='\\'): inmath=not inmath
        if depth==0 and not inmath and s.startswith(token,i):
            result.append(s[start:i]); i+=len(token); start=i; continue
        if s[i]=='{' and (i==0 or s[i-1]!='\\'): depth+=1
        if s[i]=='}' and (i==0 or s[i-1]!='\\'): depth-=1
        i+=1
    result.append(s[start:]); return result

def math(s):
    s=s.strip(); assert s.startswith('$') and s.endswith('$'),s
    return s[1:-1].strip()
def m(s,display=False): return '$'+('\\displaystyle ' if display else '')+s+'$' if s else ''
def head(s,n): return r'\multicolumn{'+str(n)+r'}{c}{'+s.strip()+'}'
def relation(s,op='=',display=False):
    parts=split_top(math(s),op)
    return ' & '.join(m(p,display) if i%2==0 else m('{}'+op+'{}') for i,p in enumerate(sum(([p,op] for p in parts[:-1]),[])+[parts[-1]]))
def chain(s,display=False):
    text=math(s); parts=re.split(r'(=|\\approx)',text)
    return ' & '.join(m(p,display) if i%2==0 else m('{}'+p+'{}') for i,p in enumerate(parts))
def product(s):
    parts=math(s).split(r'\cdot')
    return (' & '+m(r'{}\cdot{}')+' & ').join(m(p.strip()) for p in parts)
def interval(s):
    text=math(s); x=r'\GTenHLValue{x}'
    a,b=text.split(x); a=a.strip(); b=b.strip()
    if a:
        assert a.endswith(r'\leq'); lower=a[:-4].strip(); left=r'\leq'
    else: lower=left=''
    if b.startswith('<'): right='<'; upper=b[1:].strip()
    elif b.startswith(r'\geq'): right=r'\geq'; upper=b[4:].strip()
    else: assert not b; right=upper=''
    return ' & '.join([m(lower),m('{}'+left+'{}') if left else '',m(x),m('{}'+right+'{}') if right else '',m(upper)])

eq='r@{}c@{}l'; chaincols='r@{}c@{}l@{}c@{}l'; intcols='r@{}c@{}c@{}c@{}l'
changes=[]
def update(block):
    begin=block.index(r'\toprule')+len(r'\toprule'); mid=block.index(r'\midrule'); end=block.index(r'\bottomrule')
    header=block[begin:mid].strip(); assert header.endswith(r'\\'); header=header[:-2]
    hs=[x.strip() for x in split_top(header,'&')]
    rawrows=split_top(block[mid+len(r'\midrule'):end],r'\\')
    rows=[]
    for row in rawrows:
        row=re.sub(r'^\s*\[(?:2|4)pt\]','',row).strip()
        if row: rows.append([c.strip() for c in split_top(row,'&')])
    spec=None; new=[]; nh=None; gap='4pt'
    if hs==[r'$\GTenHLSecond{N}$','Calculation',r'$\GTenHLValue{X}$']:
        spec='c '+ 'r@{}c@{}l'+' r'; nh=[hs[0],head(hs[1],3),head(hs[2],1)]
        for a,b,c in rows:
            left,right=math(b).split('-'); new.append([a,m(left),m('{}-{}'),m(right),c])
    elif hs[0]=='Registration':
        spec='c r r@{}c@{}r@{}c@{}l'; nh=[hs[0],hs[1],head(hs[2],5)]
        for a,b,c in rows:
            lhs,rhs=math(c).split('='); first,second=lhs.split('-')
            new.append([a,b,m(first),m('{}-{}'),m(second),m('{}={}'),m(rhs)])
    elif hs[0]=='Ordered outcome':
        factors=math(rows[0][1]).count(r'\cdot')+1
        spec='c '+'@{}c@{}'.join(['r']*(factors-1)+['l'])+' '+chaincols+' r'
        nh=[hs[0],head(hs[1],2*factors-1),head(hs[2],5),head(hs[3],1)]
        new=[[a,product(b),chain(c),d] for a,b,c,d in rows]
    elif hs[0]==r'$\GTenHLSecond{U_1}\backslash\GTenHLSecond{U_2}$':
        spec='c|'+(' '+eq)*3; nh=[hs[0]]+[head(h,3) for h in hs[1:]]
        new=[[r[0]]+[chain(c) for c in r[1:]] for r in rows]
    elif hs[0]=='Complete outcomes':
        spec=r'>{\raggedright\arraybackslash}p{.25\linewidth}r r@{}c@{}'+chaincols
        nh=[hs[0],head(hs[1],1),head(hs[2],7)]
        for a,b,c in rows:
            calc=math(c); prefix=r'\begin{aligned}[t]'; suffix=r'\end{aligned}'
            assert calc.startswith(prefix) and calc.endswith(suffix)
            lines=calc[len(prefix):-len(suffix)].split(r'\\')
            for i,line in enumerate(lines):
                lhs,rhs=line.split('&=')
                start=[a if i==0 else '',b if i==0 else '',m(lhs,True),m('{}={}')]
                if len(re.split(r'(=|\\approx)',rhs))==1:
                    rhs=head(m(rhs,True),5).replace('{c}', '{@{}l@{}}',1)
                else: rhs=chain(m(rhs),True)
                new.append(start+[rhs])
                if i<len(lines)-1: new[-1].append('%CONTINUE%')
    elif hs[0]=='Category' or hs[0]=='Named outcome':
        spec='l '+('l@{}c@{}l' if hs[0]=='Category' else eq)+' r'; nh=[hs[0],head(hs[1],3),head(hs[2],1)]
        new=[[a,chain(b),c] for a,b,c in rows]
    elif hs[0]=='Cutoff interval (USD)':
        spec=intcols+' r r@{}c@{}l r'; nh=[head(hs[0],5),head(hs[1],1),head(hs[2],3),head(hs[3],1)]
        for a,b,c,d in rows:
            if not c.startswith('$'): add=head(c,3)
            elif '+' in c:
                left,right=math(c).split('+'); add=' & '.join([m(left),m('{}+{}'),m(right)])
            else: add=' & & '+c
            new.append([interval(a),b,add,d])
    elif hs[-1]=='Jump $=$ point mass':
        spec='r r r r@{}c@{}r@{}c@{}r'; nh=[head(h,1) for h in hs[:3]]+[head(hs[3],5)]
        for a,b,c,d in rows:
            lhs,rhs=math(d).split('='); left,right=lhs.split('-')
            new.append([a,b,c,m(left),m('{}-{}'),m(right),m('{}={}'),m(rhs)])
    elif hs[0]=='Outcome' and hs[1]=='Supplied relationship':
        spec='c '+eq+' '+eq; nh=[hs[0],head(hs[1],3),head(hs[2],3)]
        for a,b,c in rows:
            rel=chain(b) if b.startswith('$') else head(b,3)
            expr=chain(c) if '=' in c else ' & & '+c
            new.append([a,rel,expr])
    elif hs[0]=='Relationship':
        spec=eq+' '+eq; nh=[head(h,3) for h in hs]; new=[[chain(a),chain(b)] for a,b in rows]
    elif hs[1:3]==['Subset count','Probability']:
        spec='c '+eq+' r r r r r'; nh=[hs[0],head(hs[1],3)]+[head(h,1) for h in hs[2:]]
        new=[[r[0],chain(r[1])]+r[2:] for r in rows]
    elif hs[0]=='Outcomes':
        spec='l r '+eq; nh=[hs[0],head(hs[1],1),head(hs[2],3)]; new=[[a,b,chain(c)] for a,b,c in rows]; gap='2pt'
    elif hs[0]=='Cutoff interval':
        spec=intcols+' r'; nh=[head(hs[0],5),head(hs[1],1)]; new=[[interval(a),b] for a,b in rows]; gap='2pt'
    elif hs[0]=='Outcome' and hs[1]=='Probability product':
        spec='c r@{}c@{}l r r'; nh=[hs[0],head(hs[1],3),head(hs[2],1),head(hs[3],1)]
        new=[[a,product(b),c,d] for a,b,c,d in rows]; gap='2pt'
    if spec is None: return block
    changes.append(hs)
    out=r'\begin{tabular}{@{}'+spec+r'@{}}\toprule'+'\n'+' & '.join(nh)+r'\\\midrule'+'\n'
    for row in new:
        continuation=row[-1]=='%CONTINUE%'
        if continuation: row=row[:-1]
        out+=' & '.join(row)+(r'\\*' if continuation else r'\\['+gap+']')+'\n'
    return out+r'\bottomrule\end{tabular}'

# Work only on complete native tabular blocks; nested macro arguments are parsed
# by brace depth, never by a broad replacement across mathematical source.
result=[]; pos=0
for match in re.finditer(r'\\begin\{tabular\}',source):
    start=match.start(); stop=source.index(r'\end{tabular}',start)+len(r'\end{tabular}')
    block=source[start:stop]
    if r'\toprule' not in block: continue
    result.extend([source[pos:start],update(block)]); pos=stop
result.append(source[pos:]); output=''.join(result)
target.write_text(output,encoding='utf-8',newline='\n')
(Path(__file__).parent/'changed_tables.json').write_text(json.dumps(changes,indent=2))
print('Updated',len(changes),'tables')
