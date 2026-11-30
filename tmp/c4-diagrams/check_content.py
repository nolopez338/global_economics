"""Task-specific preservation, coverage, and independent C4 arithmetic checks."""
from pathlib import Path
from decimal import Decimal as D, getcontext
import re, json, difflib
getcontext().prec=36
root=Path(__file__).resolve().parents[2]
source=root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex'
s=source.read_text(encoding='utf-8')
old=Path(__file__).with_name('original.tex').read_text(encoding='utf-8')
# Every original line must survive, in order. Only insertions are authorized.
ops=difflib.SequenceMatcher(None,old.splitlines(),s.splitlines(),autojunk=False).get_opcodes()
assert all(tag in ('equal','insert') for tag,*_ in ops), [(t,a,b,c,d) for t,a,b,c,d in ops if t not in ('equal','insert')]
assert re.findall(r'\\section\{([^}]+)\}',s)==re.findall(r'\\section\{([^}]+)\}',old)
assert re.findall(r'\\label\{(sol:[^}]+)\}',s)==re.findall(r'\\label\{(sol:[^}]+)\}',old)
labels=re.findall(r'\\label\{([^}]+)\}',s)
assert len(labels)==len(set(labels))
coverage={}
for label in re.findall(r'\\label\{(sol:[^}]+)\}',old):
    tail=s[s.index('\\label{'+label+'}'):]
    nav=tail.index('\\secInicio')
    block=tail[:nav]
    assert '% BEGIN procedure summary '+label in block
    assert '% END procedure summary '+label in block
    count=block.count('\\begin{PracticeProcedure}')
    assert count>=2
    coverage[label]=count
    if label.endswith('-a') and 'advanced' not in label:
        assert count==4
    if label.endswith(('-b','-c')):
        assert '\\textbf{Report ' in block

forward=[]
for x,sd,ns,zs,expected in [
('410','80',['64','256'],['1.96','2.576'],[['390.4','429.6','39.2'],['384.24','435.76','51.52'],['400.2','419.8','19.6'],['397.12','422.88','25.76']]),
('74','12',['36','144'],['1.96','2.576'],[['70.08','77.92','7.84'],['68.848','79.152','10.304'],['72.04','75.96','3.92'],['71.424','76.576','5.152']]),
('120','27',['81','324'],['1.645','1.96'],[['115.065','124.935','9.87'],['114.12','125.88','11.76'],['117.5325','122.4675','4.935'],['117.06','122.94','5.88']])]:
    for i,(n,z) in enumerate((n,z) for n in ns for z in zs):
        se=D(sd)/D(n).sqrt(); e=D(z)*se
        actual=[D(x)-e,D(x)+e,2*e]
        assert actual==list(map(D,expected[i]))
        forward.append(dict(x=x,sd=sd,n=n,z=z,se=str(se),margin=str(e),bounds_width=list(map(str,actual))))
inverse=[]
# Check each report independently, including both advanced audits.
records=[
('390.4','429.6','1.96','80','64','410'),('404.392','445.608','2.576','80','100','425'),
('416.84','443.16','1.645','80','100','430'),('405.2','424.8','1.96','60','144','415'),
('68.848','79.152','2.576','12','36','74'),('75.5325','80.4675','1.645','15','100','78'),
('69.06','74.94','1.96','12','64','72'),('76.136','83.864','2.576','18','144','80'),
('115.065','124.935','1.645','27','81','120'),('121.1','130.9','1.96','30','144','126'),
('117.065','126.935','1.645','24','64','122'),('124.848','135.152','2.576','32','256','130'),
('56.08','63.92','1.96','16','64','60'),('57.06','62.94','1.96','12','64','60'),
('48.355','51.645','1.645','10','100','50')]
for L,U,z,sd,n,x in records:
    L,U,z,sd,n,x=map(D,(L,U,z,sd,n,x)); e=(U-L)/2
    assert (L+U)/2==x
    assert (z*sd/e)**2==n
    assert e*n.sqrt()/z==sd
    assert [x-z*sd/n.sqrt(),x+z*sd/n.sqrt()]==[L,U]
    inverse.append(dict(L=str(L),U=str(U),x=str(x),n=str(n),sigma=str(sd),margin=str(e)))
assert D('2.576')*12/8==D('3.864')
assert [D(60)-D('3.864'),D(60)+D('3.864')]==[D('56.136'),D('63.864')]
assert D('5.88')<D('7.728')<D('7.84')
assert D('5.88')/D('7.84')==D('0.75')
rounded=[]
for x,sd,n,z,display in [('410','80','60','1.96',(390,430)),('410','80','64','1.96',(390,430)),('410.05','80','64','1.96',(390,430)),('50','10','100','1.645',(48,52)),('50','10','64','1.645',(48,52)),('50.05','10','100','1.645',(48,52))]:
    e=D(z)*D(sd)/D(n).sqrt(); bounds=[D(x)-e,D(x)+e]
    assert tuple(round(v) for v in bounds)==display
    rounded.append(dict(x=x,n=n,unrounded=list(map(str,bounds)),display=display))
assert (D('1.96')*80/20)**2==D('61.4656')
assert (D('1.645')*10/2)**2==D('67.650625')
report=dict(original_lines_preserved=True,four_sections_preserved=True,unique_labels=len(labels),solution_coverage=coverage,forward=forward,inverse=inverse,rounded_counterexamples=rounded,panel_count=s.count('\\begin{PracticeProcedure}'))
Path(__file__).with_name('content-checks.json').write_text(json.dumps(report,indent=2))
print('PASS: all original lines preserved; four sections; 11 placements; 12 forward cases; 15 independent inverse records; 6 rounding counterexamples; advanced comparisons.')
