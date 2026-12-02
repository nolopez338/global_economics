exec(Path('tmp/c4_substitution_alignment/align.py').read_text().split('for m in pat.finditer(s):')[0])
pairs=json.loads((work/'pairs.json').read_text())
new=s
for p in reversed(pairs): new=new[:p['start']]+r'\['+arr(p['rows'])+r'\]'+new[p['end']:]
normal=[]
def norm(m):
 body=m[1]; first,second=body.split('\\\\\n')
 rows=[]
 for line in [first,second]:
  lhs,rhs=line.split('='); parts=lhs.split('+'); cells=[]
  for i,p in enumerate(parts):
   if i: cells.append('+')
   cells.append(p)
  cells+=['=',rhs]; rows.append(cells)
 normal.append(rows)
 return r'\['+arr(rows,['c']*len(rows[0]))+r'\]'
new,n=re.subn(r'\\\[\\begin\{gathered\}(\\HLProbability\{q_\{\d+\}.*?=1\.\\\\\n.*?=\\HLProbability\{1\}\.)\\end\{gathered\}\\\]',norm,new,flags=re.S)
assert n==4,n
(work/'normals.json').write_text(json.dumps(normal))
(root/'book/grade10/term_2/1-practice_activities/G10_T2_L1_C4_practice_activity.tex').write_text(new,encoding='utf-8',newline='\r\n')
measure=preamble if False else s[:s.index(r'\begin{document}')]
measure+=r'\newwrite\widths\immediate\openout\widths=normal-widths.txt'+'\n'+r'\begin{document}'+'\n'
for i,rows in enumerate(normal):
 measure+=r'\setbox0=\hbox{$'+arr(rows,['c']*len(rows[0]))+r'$}\immediate\write\widths{'+str(i)+r',\the\wd0,\the\linewidth}'+'\n'
measure+=r'\end{document}'
(work/'normal-measure.tex').write_text(measure,encoding='utf-8')
print('Aligned 39 binomial and 4 normalization pairs.')
