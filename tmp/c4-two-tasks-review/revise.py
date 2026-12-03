from pathlib import Path
import re, math, json
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8')
Path('tmp/c4-two-tasks-review/original.tex').write_text(s,encoding='utf-8')
# Remove each screening block, including worked/guided responses and supplied report tables.
s=re.sub(r'\\textbf\{Published reports \(Task 2\)\.\}.*?(?=\\textbf\{Approximate studies \(Task 3\)\.\})','',s,flags=re.S)
s=s.replace('Task 3','Task 2').replace('Tasks 1 and 2 use known population SD $\\sigma$; Task 2','Task 1 uses known population SD $\\sigma$; Task 2')
s=s.replace('(Tasks 1 and 2).','(Task 1).')
s=s.replace('$\\bar x=(L+U)/2$; $n$ counts observations in one sample.','$n$ counts observations in one sample; $\\mu$ is fixed.')
s=re.sub(r'\$E,n\$ & Inverse known-SD report & .*?\\\\\n','',s)
s=s.replace('90\\%: 1.645; 95\\%: 1.96; 98\\%: 2.326; 99\\%: 2.576.','90\\%: 1.645; 95\\%: 1.96; 99\\%: 2.576.')
s=s.replace('$a,K$ & Collection rate and cost & $a>0$: currency per observation; $K=an$.', '$a$ & Collection rate & $a>0$: currency per observation; collection cost is $an$.')
s=s.replace('$P,T$ & Uncertainty penalty, total cost & $P=b(\\exp(E/E_0)-1)$; $T=K+P$.', '$T$ & Total study cost & $T=an+b(e^{E/E_0}-1)$, in currency.\\\\\n$b(e^{E/E_0}-1)$ & Uncertainty penalty & Penalty cost in currency.')
start=s.index('The ratio $E/E_0$')
end=s.index('\\clearpage\n\\stageheading{Worked example}',start)
s=s[:start]+r'''The ratio $E/E_0$ is dimensionless, and $e\approx2.71828$. The collection cost $an$, uncertainty penalty $b(e^{E/E_0}-1)$ and total cost $T$ use the stated currency, distinct from the measured response. The full cost model is
\[
T=an+b\left(e^{E/E_0}-1\right).
\]
Use unrounded values for comparisons; display costs to two decimals and calculated intervals to four decimals where needed. Use the supplied construction cutoffs. For Task 2, $E=(U-L)/2$ and $s\approx E\sqrt n/z^*$; endpoints are exact for the stated approximate normal construction.
\textbf{Basic procedure}
\begin{enumerate}[label=\arabic*.,itemsep=2pt]
\item Calculate each offered study's margin, interval and full model cost at its supplied confidence level.
\item Recover each approximate study's margin, sample SD and full interval width.
\item Select the minimum total cost, maximum sample SD and maximum width separately.
\end{enumerate}
\stageheading{General tasks}
\noindent\begin{minipage}[t]{.49\linewidth}\vspace{0pt}
\task{Task 1 --- Choose the cheapest offered study.}{}
\begin{enumerate}[label=\arabic*.,itemsep=1pt]
\item Tabulate $n,C,E,[L,U]$, $an$, $b(e^{E/E_0}-1)$ and $T=an+b(e^{E/E_0}-1)$ for all four offers, or all eight size--confidence combinations. Linked tables may use the same row IDs.
\item Give the cheapest offered $n$, confidence level and total cost.
\end{enumerate}
\end{minipage}\hfill
\begin{minipage}[t]{.49\linewidth}\vspace{0pt}
\task{Task 2 --- Compare estimated sample variability and interval width.}{}
\begin{enumerate}[label=\arabic*.,itemsep=1pt]
\item Tabulate $E,s,W$ for all four approximate studies.
\item Give the study ID and sample SD for the largest estimated variability; give separately the study ID and width for the widest interval.
\end{enumerate}
\end{minipage}\par
''' + s[end:]
s=s.replace('Every report and study is independent; no unknown is shared across them.','The four approximate studies are independent; none shares an unknown with the offered studies.')
# Keep four offered sizes and an interior cost minimum in each case.
for old,new in [('36,64,100,144,196','36,100,144,196'),('49,81,121,169,225','49,81,121,225'),('64,100,144,196,256','64,100,144,256'),('81,144,225,324,441','81,144,225,441')]:
    s=s.replace(old,new)
s=s.replace('Only these five combinations are offered.','Only these four combinations are offered.').replace('Only these ten combinations are offered.','All eight size--confidence combinations are offered.')
s=s.replace('\\task{Task 1 --- Choose the cheapest study.}', '\\task{Task 1 --- Choose the cheapest offered study.}')
s=s.replace('\\task{Task 2 --- Compare estimated variability and interval width.}', '\\task{Task 2 --- Compare estimated sample variability and interval width.}')
# Replace local context labels with concise task-specific descriptions.
contexts=[('monthly maintenance fees','household'),('weekly utility charges','stall'),('monthly membership spending','member'),('daily cold-room rental charges','crate'),('bicycle repair invoice amounts','invoice')]
parts=s.split('\\textbf{Study offers.}')
assert len(parts)==6
s=parts[0]
for part,(context,unit) in zip(parts[1:],contexts):
    s+=f'\\textbf{{Task 1:}} Choose the cheapest offered study of {context}.'+part.replace('\\textbf{Approximate studies (Task 2).}', f'\\textbf{{Task 2:}} Compare estimated sample variability and interval width for {context}.')
# Remove the dropped size from worked and guided tables (all other tables lack this row ID).
s=re.sub(r'^64 & .*?\\\\\\hline\n','',s,flags=re.M)
s=s.replace('K=3(36)=108,\\qquad P=400(e^{7.84/4}-1)\\approx2439.73,\\qquad T\\approx2547.73\\ \\text{USD}.',r'T=3(36)+400\left(e^{7.84/4}-1\right)=108+2439.73\approx2547.73\ \text{USD}.')
s=s.replace('\\DataTable{|X|X|X|X|}{\\textbf{$n$}', '\\DataTable{|p{.08\\linewidth}|p{.16\\linewidth}|p{.25\\linewidth}|X|}{\\textbf{$n$}')
s=s.replace('\\DataTable{|p{.08\\linewidth}|X|X|X|}{\\textbf{$n$}', '\\DataTable{|p{.08\\linewidth}|p{.16\\linewidth}|p{.25\\linewidth}|X|}{\\textbf{$n$}')
s=s.replace('\\textbf{$K$ (USD)} & \\textbf{$P$ (USD)} & \\textbf{$T$ (USD)}', '\\textbf{$an$ (USD)} & \\textbf{$b(e^{E/E_0}-1)$ (USD)} & \\textbf{$T=an+b(e^{E/E_0}-1)$ (USD)}')
s=s.replace('not known population SDs as in Tasks 1 and 2.','not known population SDs as in Task 1.')
s=s.replace('Complete the two linked tables at 95\\% confidence. Use $E=1.96(16)/\\sqrt n$, $K=2n$ and $P=300(e^{E/3}-1)$.','Give the margins, intervals and costs in the two linked tables at 95\\% confidence.')
s=s.replace('Complete $E=(U-L)/2$, $s\\approx E\\sqrt n/z^*$, and $W=U-L$. All three numerical columns use USD per stall.','Give $E$, $s$ and $W$ in USD per stall.')
# Retain meaningful task boundaries; worked Task 2 no longer needs a separate page.
s=s.replace('\\clearpage\n\\textbf{Task 2:} Compare estimated sample variability and interval width for monthly maintenance fees.', '\\Needspace{25\\baselineskip}\n\\textbf{Task 2:} Compare estimated sample variability and interval width for monthly maintenance fees.')
p.write_text(s,encoding='utf-8')
# Private numerical verification from local givens, including every offered combination.
results=[]
for block in s.split('\\problemtitle')[2:]:
    m=re.search(r'\\bar x=([\d.]+).*?\\sigma=([\d.]+).*?n\\in\\\{([^}]+)\\\}.*?Use (.*?)The cost parameters are \$a=([\d.]+).*?\$b=([\d.]+).*?E_0=([\d.]+)',block,re.S)
    assert m,block[:70]
    mean,sd=float(m[1]),float(m[2]); ns=[int(x) for x in m[3].split(',')]
    zs=[float(x) for x in re.findall(r'z\^\*=([\d.]+)',m[4])]
    a,b,e0=map(float,m.group(5,6,7)); rows=[]
    for z in zs:
        for n in ns:
            E=z*sd/math.sqrt(n); penalty=b*(math.e**(E/e0)-1); total=a*n+penalty
            rows.append(dict(n=n,z=z,E=E,L=mean-E,U=mean+E,collection=a*n,penalty=penalty,total=total))
    assert len(ns)==4 and len(rows) in (4,8)
    best=min(rows,key=lambda x:x['total'])
    assert best['n'] not in (min(ns),max(ns)), best
    studies=[]
    for id,L,U,n,z in re.findall(r'([ABCD]) & \$\[([\d.]+),([\d.]+)\]\$ & \$n=(\d+)\$; .*?z\^\*=([\d.]+)',block):
        L,U,n,z=float(L),float(U),int(n),float(z); E=(U-L)/2
        studies.append(dict(id=id,E=E,s=E*math.sqrt(n)/z,W=U-L))
    assert len(studies)==4
    assert max(studies,key=lambda x:x['s'])['id']=='C'
    assert max(studies,key=lambda x:x['W'])['id']=='B'
    results.append(dict(rows=rows,best=best,studies=studies))
assert len(results)==5
Path('tmp/c4-two-tasks-review/calculations.json').write_text(json.dumps(results,indent=2))
assert not re.search(r'\\exp|\bK\b|\bP\b|Task 3|Published reports|minimum.count|eligib',s,re.I)
assert re.findall(r'\\problemtitle\{(\d+)\}',s)==['1','2','3','4','5']
print(json.dumps([dict(problem=i+1,best=r['best'],sample_SDs=[round(x['s'],5) for x in r['studies']]) for i,r in enumerate(results)],indent=2))
