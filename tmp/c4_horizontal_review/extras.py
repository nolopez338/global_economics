"""Task-specific second pass: adjacent checks and full-width monetary PMFs."""
from pathlib import Path
import re, subprocess, json
import consolidate as c

source=c.TARGET.read_text(encoding='utf-8')
items=[]
for m in re.finditer(r'\\\[((?:(?!\\\]).)*?)\\\]\s*\\\[((?:(?!\\\]).)*?)\\\]',source,re.S):
    if any(x in m[0] for x in (r'\begin{',r'\end{',r'\textbf',r'\paragraph')):continue
    a,b=m[1].strip(),m[2].strip()
    # Only the adjacent exact normalization and requested-event calculations.
    if not (a.startswith(r'\HLProbability{q_') or a.startswith(r'\HLProbability{P(')):continue
    flat=a+r'\qquad '+b
    # Keeping repeated left sides preserves the two independently stated checks.
    stacked=r'\begin{gathered}'+a+'\\\\\n'+b+r'\end{gathered}'
    items.append((m.start(),m.end(),flat,stacked))
for m in re.finditer(r'\\HLProbability\{m_\{Y_[123]\}.*?\\end\{cases\}',source,re.S):
    old=m[0]
    if '\n\\]' in old:continue
    new=old.replace(r',\\&k=',r',\quad k=')
    if new!=old:items.append((m.start(),m.end(),new,old))

if __name__=='__main__':
    import sys
    if sys.argv[-1]=='apply':
        widths={int(p[0]):float(p[1][:-2]) for line in (c.WORK/'extras-widths.txt').read_text().splitlines() if len(p:=line.split(','))==2}
        result=source
        for i,(a,b,flat,stacked) in sorted(enumerate(items),key=lambda item:item[1][0],reverse=True):
            best=flat if widths[i]<565 else stacked
            result=result[:a]+r'\['+best+r'\]'+result[b:] if source[a:a+2]==r'\[' else result[:a]+best+result[b:]
        c.TARGET.write_text(result,encoding='utf-8');print('Consolidated',len(items),'normalization/event/PMF structures')
    else:
        lines=[c.PRE,r'\begin{document}',r'\newwrite\measureout',r'\immediate\openout\measureout=extras-widths.txt']
        for i,(_,_,expr,_) in enumerate(items):
            lines += [r'\setbox0=\hbox{$\displaystyle '+expr+r'$}',r'\immediate\write\measureout{'+str(i)+r',\the\wd0}']
        lines += [r'\immediate\closeout\measureout',r'\end{document}']
        (c.WORK/'extras.tex').write_text('\n'.join(lines),encoding='utf-8');print('Extra candidates:',len(items))
