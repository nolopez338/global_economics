from pathlib import Path
import re,json
root=Path.cwd(); work=root/'tmp/c4_substitution_alignment'
s=(work/'before.tex').read_text(encoding='utf-8')
pat=re.compile(r'\\\[\\begin\{aligned\}(\\HLProbability\{q_\{\d+\}.*?\\end\{aligned\}\\\])',re.S)
pairs=[]
def arr(rows, specs=None):
 n=len(rows[0]); assert all(len(r)==n for r in rows)
 cols=['r']+['c']*(n-1) if specs is None else specs
 pre='@{}'+r'@{\;}'.join(r'>{\displaystyle}'+c for c in cols)+'@{}'
 return r'\begin{array}{'+pre+'}\n'+('\\\\\n'.join(' & '.join(r) for r in rows))+'\n'+r'\end{array}'
for m in pat.finditer(s):
 block=m.group(0); body=block[len(r'\[\begin{aligned}'):-len(r'\end{aligned}\]')]
 sym,num=body.split('\\\\\n')
 slhs,srhs=sym.split('&='); nlhs,nrhs=num.split('&=')
 st=srhs.rstrip(',').split('='); nt=nrhs.split('='); assert len(st)==len(nt)==3
 a=re.fullmatch(r'(\\binom\{\d+\}\{\d+\})(\\SuccessProb\{p\}\^\{\d+\})(.*)',st[0].strip()).groups()
 b=re.fullmatch(r'(\d+)(\\SuccessProb\{p\}\^\{\d+\})(.*)',st[1].strip()).groups()
 c=re.fullmatch(r'(\d+)(\\left\(.*?\\right\)\^\{\d+\})(\\left\(.*?\\right\)\^\{\d+\})',nt[0].strip()).groups()
 d=nt[1].strip().split(r'\cdot '); assert len(d)==3
 final,approx=nt[2].split(r'\approx')
 rows=[[slhs,'=',*a,'=',b[0],'',b[1],'',b[2],'=',st[2]+',','',''],[nlhs,'=',*c,'=',d[0],r'\cdot',d[1],r'\cdot',d[2],'=',final,r'\approx',approx]]
 pairs.append({'start':m.start(),'end':m.end(),'old':block,'rows':rows})
assert len(pairs)==39,len(pairs)
(work/'pairs.json').write_text(json.dumps(pairs),encoding='utf-8')
preamble=s[:s.index(r'\begin{document}')]
measure=preamble+r'\newwrite\widths\immediate\openout\widths=widths.txt'+'\n'+r'\begin{document}'+'\n'
for i,p in enumerate(pairs):
 for mode,rows in [('full',p['rows']),('first',[r[:5] for r in p['rows']]),('rest',[['']+r[5:] for r in p['rows']])]:
  measure+=r'\setbox0=\hbox{$'+arr(rows)+r'$}\immediate\write\widths{'+str(i)+','+mode+r',\the\wd0,\the\linewidth}'+'\n'
measure+=r'\end{document}'
(work/'measure.tex').write_text(measure,encoding='utf-8')
print('Parsed 39 developments; generated width measurement.')
