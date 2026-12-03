from pathlib import Path
p=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex')
s=p.read_text(encoding='utf-8')
s=s.replace('study costs and report comparisons','study costs and variability comparisons')
s=s.replace('=108+2439.73\\approx2547.73', '\\approx108+2439.73=2547.73')
s=s.replace('All samples are random, observations are independent, and the normal model for the sample mean applies. The four approximate studies are independent; none shares an unknown with the offered studies.', 'Samples are random with independent observations, and the normal model for the sample mean applies. The four approximate studies are independent of one another and of the offered studies.')
s=s.replace('Four separate studies used sample SD $s$ in place of $\\sigma$ in the normal formula. Their intervals are statistically approximate; the endpoints are exact for their stated construction cutoffs and sample SDs.', 'Four independent studies use sample SD $s$ in place of $\\sigma$ in the approximate normal construction. Endpoints are exact for the supplied cutoffs and sample SDs.')
s=s.replace('\\textbf{Task 1:}', '\\par\\textbf{Task 1:}').replace('\\textbf{Task 2:}', '\\par\\textbf{Task 2:}')
s=s.replace('\\textbf{Basic procedure}', '\\par\\textbf{Basic procedure}')
p.write_text(s,encoding='utf-8')
script=Path('tmp/c4-two-tasks-review/revise.py').read_text()
validation=script[script.index('# Private numerical verification'):].replace(',s,re.I)',',s)')
validation=validation.replace('print(json.dumps([dict(problem=i+1,best=r[\'best\'],sample_SDs=[round(x[\'s\'],5) for x in r[\'studies\']]) for i,r in enumerate(results)],indent=2))', "print('Verified all 28 cost combinations and all 20 approximate studies.')")
validation+='''
assert re.findall(r'\\\\stageheading\\{([^}]+)\\}',s)==['Equations and basic procedure','General tasks','Worked example','Guided Example','Independent Practice']
assert s.count(r'\\textbf{Task 1:}')==s.count(r'\\textbf{Task 2:}')==5
assert s.count(r'\\task{Task 1')==s.count(r'\\task{Task 2')==3
worked=s.split(r'\\stageheading{Worked example}')[1].split(r'\\stageheading{Guided Example}')[0]
for row in results[0]['rows']:
    assert f"{row['collection']:.2f} & {row['penalty']:.2f} & {row['total']:.2f}" in worked
    assert f"{row['E']:.4f} & $[{row['L']:.4f},{row['U']:.4f}]$" in worked
for row in results[0]['studies']:
    expected=f"{row['id']} & {row['E']:.6f}" # independent floating-point results checked below
    match=re.search(rf"{row['id']} & ([\\d.]+) & ([\\d.]+) & ([\\d.]+)",worked)
    assert match and all(math.isclose(float(match[j]),row[k],abs_tol=1e-9) for j,k in enumerate(['E','s','W'],1))
original=Path('tmp/c4-two-tasks-review/original.tex').read_text()
assert re.search(r'\\\\criterionbox\\{C4\\}\\{([^}]+)\\}',original)[1]==re.search(r'\\\\criterionbox\\{C4\\}\\{([^}]+)\\}',s)[1]
print('Verified worked tables, five sections, two tasks per problem, numbering 1–5 and unchanged criterion.')
'''
Path('tmp/c4-two-tasks-review/verify.py').write_text("from pathlib import Path\nimport re,math,json\ns=Path('book/grade11/term_2/2-class_activities/G11_T2_L1_C4_classroom_activity.tex').read_text(encoding='utf-8')\n"+validation,encoding='utf-8')
