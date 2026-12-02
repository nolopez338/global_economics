"""Task-specific layout candidates for the C4 activity; preserves its math tokens."""
from pathlib import Path
import re, json, itertools, subprocess

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
TARGET=ROOT/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex'
SOURCE=(WORK/'original.tex').read_text(encoding='utf-8')
PRE=SOURCE.split(r'\begin{document}')[0]
expressions=[]
def register(expr):
    if expr not in lookup:
        lookup[expr]=len(expressions); expressions.append(expr)
    return lookup[expr]
lookup={}

def argument_end(s,start):
    depth=0
    for i in range(start,len(s)):
        if s[i]=='{' and (i==0 or s[i-1]!='\\'): depth+=1
        elif s[i]=='}' and (i==0 or s[i-1]!='\\'):
            depth-=1
            if depth==0:return i+1
    raise ValueError(start)

half=[]
for m in re.finditer(r'\\PracticeColumnPair\{',SOURCE):
    first=m.end()-1; end=argument_end(SOURCE,first)
    second=SOURCE.index('{',end); last=argument_end(SOURCE,second)
    half.append((first,last))
for m in re.finditer(r'\\begin\{minipage\}\[t\]\{\.48\\linewidth\}',SOURCE):
    half.append((m.start(),SOURCE.index(r'\end{minipage}',m.end())))

blocks=[]
for m in re.finditer(r'\\begin\{aligned\}(.*?)\\end\{aligned\}',SOURCE,re.S):
    body=m[1].strip(); rows=[x.strip() for x in re.split(r'\\\\(?:\[[^]]*\])?',body)]
    chains=[]
    for row in rows:
        if row.startswith('&') and chains: chains[-1].append(row)
        else: chains.append([row])
    options=[]
    choices=[]
    for chain in chains:
        variants=[]
        for cuts in itertools.product((False,True),repeat=len(chain)-1):
            result=[chain[0]]
            for cut,row in zip(cuts,chain[1:]):
                if cut:result.append(row)
                else:result[-1]+=' '+row.lstrip('&')
            variants.append(result)
        choices.append(variants)
    for parts in itertools.product(*choices):
        rows2=[r for part in parts for r in part]
        # Independent symbolic/numerical chains retain separate rendered rows.
        expr=r'\begin{aligned}'+'\\\\\n'.join(rows2)+r'\end{aligned}'
        options.append((len(rows2),register(expr),expr))
    blocks.append(dict(start=m.start(),end=m.end(),half=any(a<m.start()<b for a,b in half),options=options))

cases=[]
for m in re.finditer(r'\\HLCumulativeProbability\{F_[^\n]*?=\\begin\{cases\}(.*?)\\end\{cases\}',SOURCE,re.S):
    if r'\begin{gathered}' not in m[1]:continue
    prefix=m[0].split(r'\begin{cases}')[0]
    branches=[]
    # Every gathered CDF branch occupies one source line in this activity.
    for line in m[1].strip().splitlines():
        if r'\begin{gathered}' not in line:
            branches.append(dict(fixed=line));continue
        g=re.search(r'\\begin\{gathered\}(.*?)\\end\{gathered\}',line)
        flat=re.sub(r'\\\\\s*',' ',g[1]).strip()
        # Split only top-level addition/equality, retaining all terms and punctuation.
        atoms=[]; depth=0; last=0
        for i,c in enumerate(flat):
            if c=='{' and (i==0 or flat[i-1]!='\\'):depth+=1
            elif c=='}' and (i==0 or flat[i-1]!='\\'):depth-=1
            elif c in '+=' and depth==0 and i>last:
                atoms.append(flat[last:i].strip());last=i
        atoms.append(flat[last:].strip())
        variants=[]
        for cuts in itertools.product((False,True),repeat=len(atoms)-1):
            rows=[atoms[0]]
            for cut,atom in zip(cuts,atoms[1:]):
                if cut:rows.append(atom)
                else:rows[-1]+=' '+atom
            expr=rows[0] if len(rows)==1 else r'\begin{gathered}'+'\\\\\n'.join(rows)+r'\end{gathered}'
            variants.append((len(rows),register(expr),expr))
        condition=line[g.end():].split('&',1)[1]
        condition=re.sub(r'\\\\\[4pt\]$','',condition).strip()
        branches.append(dict(before=line[:g.start()],after=line[g.end():],options=variants,condition=register(condition)))
    cases.append(dict(start=m.start(),end=m.end(),prefix=prefix,branches=branches,prefixid=register(prefix+r'\left\{\vphantom{\frac11}\right.')))

def make_measure():
    selected=set(o[1] for b in blocks for o in b['options'])
    selected.update(o[1] for c in cases for b in c['branches'] if 'options' in b for o in b['options'] if o[0]<=2)
    selected.update(b['condition'] for c in cases for b in c['branches'] if 'options' in b)
    selected.update(c['prefixid'] for c in cases)
    saved={}
    for path in (WORK/'widths-saved.txt',WORK/'widths.txt'):
        if path.exists():
            for line in path.read_text().splitlines():
                p=line.split(',')
                if len(p)==4 and p[-1].endswith('pt'):saved[int(p[0])]=line
    (WORK/'widths-saved.txt').write_text('\n'.join(saved.values())+'\n')
    lines=[PRE,r'\begin{document}',r'\typeout{LOCALWIDTH:\the\linewidth}',r'\newwrite\measureout',r'\immediate\openout\measureout=widths.txt']
    for i,expr in enumerate(expressions):
        if i not in selected or i in saved:continue
        lines += [r'\setbox0=\hbox{$\displaystyle '+expr+r'$}',r'\immediate\write\measureout{'+str(i)+r',\the\wd0,\the\ht0,\the\dp0}']
    lines += [r'\immediate\closeout\measureout',r'\end{document}']
    (WORK/'measure.tex').write_text('\n'.join(lines),encoding='utf-8')
    print('Measuring',len(selected-set(saved)),'remaining expressions;',len(blocks),'aligned blocks;',len(cases),'initial CDFs')

def apply():
    widths={int(p[0]):float(p[1][:-2]) for name in ('widths-saved.txt','widths.txt') for line in (WORK/name).read_text().splitlines() if len(p:=line.split(','))==4 and p[-1].endswith('pt')}
    log=(WORK/'measure.log').read_text(errors='replace')
    full=float(re.search(r'LOCALWIDTH:([\d.]+)pt',log)[1]); print('Full width',full,'half',full*.48)
    changes=[]; stats={}
    for b in blocks:
        limit=full*(.48 if b['half'] else 1)-6
        opts=[o for o in b['options'] if widths[o[1]]<=limit]
        if not opts:
            print('No aligned fit at',SOURCE[:b['start']].count('\n')+1);continue
        best=min(opts,key=lambda o:(o[0],widths[o[1]]))
        changes.append((b['start'],b['end'],best[2])); stats['aligned rows removed']=stats.get('aligned rows removed',0)+max(o[0] for o in b['options'])-best[0]
    for c in cases:
        variable=[b for b in c['branches'] if 'options' in b]
        # Cases use textstyle; displaystyle measurements conservatively retain fraction height/width.
        cond=max(widths[b['condition']] for b in variable)
        budget=full-widths[c['prefixid']]-cond-24
        lines=[]
        for b in c['branches']:
            if 'fixed' in b:lines.append(b['fixed']);continue
            opts=[o for o in b['options'] if o[1] in widths and widths[o[1]]<=budget]
            if not opts: raise ValueError(('CDF cannot fit',c['start'],budget))
            best=min(opts,key=lambda o:(o[0],widths[o[1]]))
            lines.append(b['before']+best[2]+b['after'])
        new=c['prefix']+r'\begin{cases}'+'\n'+'\n'.join(lines)+'\n'+r'\end{cases}'
        changes.append((c['start'],c['end'],new))
    result=SOURCE
    for start,end,new in sorted(changes,reverse=True):result=result[:start]+new+result[end:]
    # The mass blocks now contain two to three rows instead of four.
    result=result.replace(r'\Needspace{9\baselineskip}',r'\Needspace{6\baselineskip}')
    # Combine the two requested-event displays only when the complete chain fits.
    TARGET.write_text(result,encoding='utf-8')
    print(stats)
    (WORK/'edit_stats.json').write_text(json.dumps(stats,indent=2))

if __name__=='__main__':
    import sys
    if sys.argv[-1]=='apply':apply()
    else:make_measure()
