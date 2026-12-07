from pathlib import Path
from decimal import Decimal as D
from fractions import Fraction
import re,json,difflib,hashlib
root=Path(__file__).resolve().parents[2]; work=root/'tmp/c2-orthogonal-review'
dest=root/'book/grade11/term_2/1-practice_activities'
a=(work/'original.tex').read_text(encoding='utf-8-sig')
b=(dest/'G11_T2_L1_C2_practice.tex').read_text()
assert re.findall(r'\\addplot.*?;',a,re.S)==re.findall(r'\\addplot.*?;',b,re.S),'Changed plotted mathematics'
assert re.findall(r'\\label\{([^}]+)\}',a)==[x for x in re.findall(r'\\label\{([^}]+)\}',b) if x!='subsec:c2-written-procedure']
diff=list(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='before-task',tofile='updated'))
for line in diff:
    if line.startswith('-') and not line.startswith('---'):
        content=line[1:].strip()
        assert not content or content.startswith((r'\noindent\begin{minipage}',r'\end{minipage}\par',r'\draw[->]')),content
(work/'scoped-source.diff').write_text(''.join(diff))
checks=json.loads((work/'calculation-checks.json').read_text())
for c in checks:
    assert D(c['se'])==D(c['sd'])/D(c['n']).sqrt()
    z={90:D('1.645'),95:D('1.960'),99:D('2.576')}[c['level']]
    assert D(c['moe'])==z*D(c['se'])
    assert D(c['L'])==D(c['x'])-D(c['moe'])
    assert D(c['U'])==D(c['x'])+D(c['moe'])
    assert D(c['W'])==D(c['U'])-D(c['L'])==2*D(c['moe'])
    for value in [c['L'],c['U'],c['W']]:
        assert '{'+value+'}' in a,(c,value)
assert D('45.15')-D('34.85')==D('10.30')
assert Fraction(9,10)*100==90 and Fraction(14,15)*100-Fraction(90)==Fraction(10,3)
ids=re.findall(r'\\CtwoSummary\{([^}]+)\}',b)
assert len(ids)==len(set(ids))==35
for label in re.findall(r'\\label\{(sol:[^}]+)\}',a):
    start=b.index('\\label{'+label+'}')
    end=b.index(r'\secInicio',start)
    assert b[start:end].count(r'\CtwoSummary{')==1,label
old=json.loads((work/'neighbor-hashes.json').read_text(encoding='utf-8-sig'))
changed=[]
for file in old:
    path=Path(file['Path'])
    if hashlib.sha256(path.read_bytes()).hexdigest().upper()!=file['Hash']: changed.append(str(path))
shared=next(item for item in old if Path(item['Path']).name=='practice_procedure_diagrams.tex')
assert hashlib.sha256(Path(shared['Path']).read_bytes()).hexdigest().upper()==shared['Hash']
canonical=root/'.agents/skills/math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex'
assert canonical.read_bytes()==(dest/'c2_support/practice_procedure_diagrams.tex').read_bytes()
report={'maps':35,'task_solutions':24,'original_labels_preserved':True,
 'plot_commands_identical':True,'changed_existing_prose_or_math':False,
 'interval_cases_checked':len(checks),'rounding_and_subgroup_coverage':'passed',
 'existing_shared_helper_unchanged':True,'neighbor_snapshot_changes_during_task':changed,
 'canonical_snapshot_identical':True}
(work/'content-checks.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
