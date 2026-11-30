from pathlib import Path
import re,json,hashlib
from decimal import Decimal as D
p=Path(__file__).resolve().parent
root=p.parents[1]
dest=root/'book/grade11/term_2/4-learning_evidences'
f=dest/'G11_T2_L1_C1C2_exam_solution_2.tex'
s=f.read_text(encoding='utf8')
# Keep the source's per-question links together and reserve room for the second
# confidence interval with its task rubric instead of leaving the rubric alone.
start=s.index('\\clearpage\n\\section*{Instructional highlight guide}')
end=s.index('\\sectionScored',start)
s=s[:start]+'\\clearpage\n'+s[end:]
start=s.index('\\sectionScored')
pos=s.index('\\begin{enumerate}[label=(\\alph*)',start)
s=s[:pos]+'\\clearpage\n'+s[pos:]
s=s.replace('\\Needspace{20\\baselineskip}\n\\textbf{99\\% confidence}', '\\Needspace{34\\baselineskip}\n\\textbf{99\\% confidence}')
s=s.replace('\\secInicio[][sec:p3]\n\\clearpage\n\\textbf{Whole-exam scoring check.}', '\\par\\smallskip\n\\textbf{Whole-exam scoring check.}')
s=s.replace('Each interval has its own subsequent sample mean as center and the width dictated by the procedure. With two levels, nesting excludes coverage only by the narrower interval.\n\n\\textbf{Interpretation.}', 'Each interval has its own subsequent sample mean as center and the width dictated by the procedure.\n\n\\textbf{Interpretation.}',1 if False else 0) if False else s
# The one-level example does not need a two-level nesting comment.
last=s.index('\\worked{C2 Task 3 \\score{2}}')
s=s[:last]+s[last:].replace(' With two levels, nesting excludes coverage only by the narrower interval.','',1)
s=s.replace('with percentage points for proportions', 'with percentage points for proportions')
f.write_text(s,encoding='utf8',newline='\n')
audit=json.loads((p/'solution-step-comparison.json').read_text())
def row(step,op,old,new,oldresult,newresult,fixed=()):
    assert len(old)==len(new)
    assert all(a!=b or i in fixed for i,(a,b) in enumerate(zip(old,new)))
    audit.append(dict(question=3,step=step,operation=op,dependencies=['sample size','sample SD'],operand_count=len(old),source_operands=list(map(str,old)),alternate_operands=list(map(str,new)),source_result=str(oldresult),alternate_result=str(newresult),fixed_operand_positions=list(fixed)))
row('equal-group count','divide',[100,2],[144,2],50,72,[1])
row('sample variance degrees of freedom','subtract',[100,1],[144,1],99,143,[1])
row('feasibility ratio','divide',[99,100],[143,144],D(99)/100,D(143)/144)
row('feasibility square root','square root',[D(99)/100],[D(143)/144],(D(99)/100).sqrt(),(D(143)/144).sqrt())
for oldsd,newsd in [(12,17),(16,23)]:
    oldr=(D(99)/100).sqrt(); newr=(D(143)/144).sqrt()
    row('sample feasibility offset','multiply',[oldsd,oldr],[newsd,newr],D(oldsd)*oldr,D(newsd)*newr)
row('two group sizes','group into two equal frequency groups',[50,50],[72,72],100,144)
for i,(old,new) in enumerate(zip([1,7,11],[2,12,18]),1):
    audit.append(dict(question=2,step=f'category {i} feasibility distance',operation='compare to both margins',dependencies=['later mean','two margins'],operand_count=3,source_operands=[str(old),'5.128','9.304'],alternate_operands=[str(new),'9.87','15.456'],source_result=['both','wider only','neither'][i-1],alternate_result=['both','wider only','neither'][i-1],justification='Category labels and both comparisons are structural; each distance and margin differs.'))
(p/'solution-step-comparison.json').write_text(json.dumps(audit,indent=2),encoding='utf8')
# Check all 15 score-table totals independently from the TeX rubric rows.
tables=re.findall(r'\\begin\{tabular\}\{@\{\}l r@\{\}\}(.*?)\\end\{tabular\}',s,re.S)
assert len(tables)==15
expected=[2,2,1,2,1]*2+[3,3,2,2,2]
for table,allocation in zip(tables,expected):
    pts=re.findall(r'\\CreditDescription\{[^\n]*?\} & ([0-9.]+)\\\\',table)
    assert sum(map(D,pts))==allocation,(pts,allocation)
assert sum(expected)==28
prompts=json.loads((p/'questions.json').read_text())
student=(dest/'G11_T2_L1_C1C2_exam_2.tex').read_text(encoding='utf8')
for prompt in prompts: assert prompt in student and prompt.replace('\\examtable','\\keytable') in s
assert 'Summarized Solutions' not in s
baseline=json.loads((p/'preservation-before.json').read_text())
for rel,h in baseline.items(): assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==h,rel
report='''Version 2 verification

Source pair: G11_T2_L1_C1C2_exam_1.tex and G11_T2_L1_C1C2_exam_solution_1.tex.
Requested naming override honored. All four destinations were absent before writing.
The solution was fully authored and mathematically checked before deriving the exam.
Question statements are identical within the new pair, with only the table helper changing.
The source pair's shared descriptions, data and marks agree. Existing PDFs carry the source datasets.
The original student layout, header, grading policies, three questions and five tasks per question remain.
All 15 rubrics reconcile: Q1/Q2 C1 2+2, C2 1+2+1; Q3 C1 3+3, C2 2+2+2.
Totals: C1 14, C2 14, overall 28. Passing threshold remains 4 per criterion.

The adjacent solution-step-comparison.json records the operations, dependencies, arity,
source/alternate operands and results. All replaceable corresponding givens and operands differ.
All monetary quantities use thousand COP. Signs, feasible domains, integer sample/count data,
equal sample sizes, nested two-level intervals, no endpoint ties and finite-population assumptions remain.
Intervals are computed from the supplied rounded critical values without intermediate rounding.
The Q3 worked example remains illustrative; students may construct any valid scenario.
Its population date is retained as scope metadata; all of its numerical problem data vary.
No option-selection questions exist, so a winner-diversity plan does not apply.

Unavoidable repetitions and reasons:
- Question/task/checklist/study identifiers, marks, pass/penalty policies, grade, term,
  school year and institutional dates are structural or metadata, not replaceable data.
- 0/1 bounds and normalization, 2 for two tails/symmetric width/equal halves,
  100 for percent/percentage-point conversion, and 1 in sample-SD degrees of freedom
  are mathematical constants. Unary absolute-value and square-root operations are unchanged.
- The standard normal lookup table is fixed reference material. The critical values
  USED at corresponding levels change: Q1/Q2 80/98 to 90/99; Q3 90 to 98.
- Q1 retains ten subsequent rows and Q3 retains five: altering them adds/removes
  endpoint tests and operands in the coverage tally. Their total denominators and
  category sums necessarily repeat. Q2's grouped total changes from 250 to 200.
- Repeated Yes/No or both/wider-only/neither outcomes are logical categories rather
  than numerical data; some must repeat with unchanged row count and nondegenerate
  coverage. All tested means/endpoints/margins change, and aggregate counts change.
- Fixed population parameters within each scenario, equal sample sizes within the
  same scenario, and the shared initial estimate across confidence levels repeat
  WITHIN each version by design; all change across the source and alternate.
- Unknown population proportion/initial mean remain unknown; numerical values cannot
  be assigned without changing the assessment. Q3's construction prompt has no supplied dataset.

Results (coverage; absolute difference in percentage points):
Q1 source 80%: 5/10=50%, 30 pp; 98%: 8/10=80%, 18 pp.
Q1 alternate 90%: 4/10=40%, 50 pp; 99%: 9/10=90%, 9 pp.
Q2 source 80%: 185/250=74%, 6 pp; 98%: 240/250=96%, 2 pp.
Q2 alternate 90%: 152/200=76%, 14 pp; 99%: 196/200=98%, 1 pp.
Q3 source example 90%: 3/5=60%, 30 pp; alternate example 98%: 4/5=80%, 18 pp.

The 100 pre-existing source/dependency/alternate/output artifacts are hashed in
preservation-before.json and have been rechecked unchanged. Builds use isolated directories.
'''
(p/'verification.txt').write_text(report,encoding='utf8')
print('Checked',len(audit),'mapped steps, 15 rubric totals, all question matches and 100 preserved artifacts.')
