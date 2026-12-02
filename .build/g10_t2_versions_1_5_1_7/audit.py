from pathlib import Path
from fractions import Fraction as F
import sys, json, re, hashlib, importlib.util
ROOT=Path.cwd();DEST=ROOT/'book/grade10/term_2/4-learning_evidences';WORK=ROOT/'.build/g10_t2_versions_1_5_1_7'
spec=importlib.util.spec_from_file_location('generation',WORK/'generate.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)

def live_new(v):
    expected=g.load_data()[v]
    s=(DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex').read_text(encoding='utf-8');qs=g.questions(s)
    for q,d in expected.items():
        text=qs[q-1]
        if q==1:
            pp=g.nums(re.search(r'probabilities.*?are (.*?), respectively',text).group(1));unit=int(re.search(r'earns (\d+) USD',text).group(1));cost=int(re.search(r'cost of (\d+) USD',text).group(1))
            assert dict(p=pp,unit=unit,cost=cost)==d
        if q==2:
            pp=re.findall(r'(?:these probabilities|they) are (.*?), respectively',text)
            assert g.nums(pp[0])==d['p'] and g.nums(pp[1])==d['r']
            assert list(map(int,re.findall(r'(\d+) USD payment',text)))==d['values'][1:]
        if q in (3,4):
            assert g.nums(re.search(r'probabilities are (.*?), respectively',text).group(1))==d['p']
            assert list(map(int,g.nums(re.search(r'The corresponding (.*?) USD, respectively',text).group(1))))==[x for x in d['values'] for _ in (0,1)]
        if q==5:
            rr=[int(re.search(a+r' is (\d+) times as likely as '+b,text).group(1)) for a,b in [('B','A'),('C','A'),('D','B'),('F','E')]]
            assert rr==d['ratios'] and list(map(int,re.findall(r'(\d+) USD',text)))[:3]==d['values']
        if q==6:
            pairs=re.findall(r'(\d+) worth (\d+) USD',text)
            assert [int(a) for a,b in pairs]==d['counts'] and [int(b) for a,b in pairs]==d['values']
            assert int(re.search(r'(?:incentive|bonus) of (\d+) USD',text).group(1))==d['bonus']
            assert int(re.search(r'exceeds (\d+) USD',text).group(1))==d['cap']
    return expected

def trace(q,d):
    steps=g.trace(q,d)
    if q==2:
        t=next(t for t in steps if t['role']=='answer.0')
        t.update(operation='add',operand_count=2,operands=[str(d['ps'][i]) for i in d['groups'][4]],dependencies='outcome.5,outcome.7',reasoning='Add the two ordered outcomes giving the target sum')
    # Explicit input mappings make all monetary support values and supplied
    # category probabilities part of the comparison, including copied givens.
    if q in (3,4,5):
        initial=[]
        for i,x in enumerate(d['xs']):
            initial.append(dict(role=f'mapping.money.{i}',operation='copy',operand_count=1,operands=[str(x)],result=str(x),dependencies='given category monetary value',reasoning='Map one named outcome to its monetary value'))
            if q in (3,4):initial.append(dict(role=f'mapping.probability.{i}',operation='copy',operand_count=1,operands=[str(d['ps'][i])],result=str(d['ps'][i]),dependencies='given category probability',reasoning='Use supplied category probability'))
        steps=initial+steps
    return steps

def justification(q,t,field):
    if t['role'].startswith('mapping.money.'):
        if t['result']=='0':return 'The no-payment/no-charge monetary outcome is zero.'
    return g.fixed(q,t,field)

def main():
    inputs={'base':g.parse_live(g.EXAM)}
    for v in range(1,5):inputs[f'1.{v}']=g.parse_live((DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex').read_text(encoding='utf-8'))
    for v in (5,6,7):inputs[f'1.{v}']=live_new(v)
    models={v:{q:g.model(q,d) for q,d in ds.items()} for v,ds in inputs.items()}
    traces={v:{q:trace(q,d) for q,d in ms.items()} for v,ms in models.items()}
    repeats=[]
    for v in ('1.5','1.6','1.7'):
        for q in range(1,7):
            g.verify_math(q,models[v][q])
            assert models[v][q]['groups']==models['base'][q]['groups']
            for prev in list(models)[:list(models).index(v)]:
                for a,b in zip(traces[v][q],traces[prev][q]):
                    assert all(a[k]==b[k] for k in ('role','operation','operand_count','dependencies','reasoning'))
                    for field,x,y in [('result',a['result'],b['result'])]+[(f'operand.{i}',x,y) for i,(x,y) in enumerate(zip(a['operands'],b['operands']))]:
                        if x==y:
                            why=justification(q,a,field)
                            assert why,(v,prev,q,a['role'],field,x)
                            repeats.append(dict(version=v,comparison=prev,question=q,step=a['role'],field=field,value=x,justification=why))
            # Compare raw corresponding givens independently from the step trace.
            for prev in list(inputs)[:list(inputs).index(v)]:
                for key,value in inputs[v][q].items():
                    old=inputs[prev][q][key]
                    aa=value if isinstance(value,list) else [value];bb=old if isinstance(old,list) else [old]
                    for i,(a,b) in enumerate(zip(aa,bb)):
                        if a==b:assert (key=='values' and a==0) or (q==6 and key=='counts' and i==2 and a==2),(v,prev,q,key,i,a)
    original={1:dict(p=[F('.6')]*3,unit=5,cost=4),2:dict(values=[0,3,8],p=list(map(F,['.2','.5','.3'])),r=list(map(F,['.4','.4','.2']))),6:dict(counts=[4,3,2],values=[0,5,12],bonus=7,cap=25)}
    traces['original_comparable']={q:trace(q,g.model(q,d)) for q,d in original.items()}
    for v in ('1.5','1.6','1.7'):
        for q in original:
            for a,b in zip(traces[v][q],traces['original_comparable'][q]):
                for field,x,y in [('result',a['result'],b['result'])]+[(f'operand.{i}',x,y) for i,(x,y) in enumerate(zip(a['operands'],b['operands']))]:
                    if x==y:
                        why=justification(q,a,field);assert why,(v,'original',q,a['role'],field,x)
                        repeats.append(dict(version=v,comparison='original',question=q,step=a['role'],field=field,value=x,justification=why))
    # Verify each comparison solution's actual question paragraphs against its exam.
    comparison_pairs=[]
    for suffix in ('_1','_1_1','_1_2','_1_3','_1_4'):
        ex=(DEST/f'G10_T2_L1_C1C2_exam{suffix}.tex').read_text(encoding='utf-8')
        so=(DEST/f'G10_T2_L1_C1C2_exam_solution{suffix}.tex').read_text(encoding='utf-8')
        assert all(q in so for q in g.questions(ex))
        comparison_pairs.append(suffix)
    # Strip only highlight wrappers when inspecting the unnumbered key.
    ex=(DEST/'G10_T2_L1_C1C2_exam.tex').read_text(encoding='utf-8');so=(DEST/'G10_T2_L1_C1C2_exam_solution.tex').read_text(encoding='utf-8')
    plain=so
    for _ in range(3):plain=re.sub(r'\\(?:GTenHL\w+|HLCumulativeProbability)\{([^{}]*)\}',r'\1',plain)
    for phrase in ('first-supplier then second-supplier','0.10','0.20','four worth 0 USD','three worth 5 USD','two worth 12 USD','25 USD'):
        assert phrase in plain
    expected=[['1','1.5','1.5'],['1','1.5','1.5'],['0.5','1.5','1'],['0.5','1.5','1'],['2','2','1'],['2.5','3','1.5']]
    pair_checks=[]
    for v in (5,6,7):
        ex=(DEST/f'G10_T2_L1_C1C2_exam_1_{v}.tex').read_text(encoding='utf-8');so=(DEST/f'G10_T2_L1_C1C2_exam_solution_1_{v}.tex').read_text(encoding='utf-8')
        assert all(p in so for p in g.questions(ex))
        for q,section in enumerate(re.split(r'\\SubsectionBox\{',ex)[1:]):
            assert re.findall(r'\\sscore\{\\sml\{([\d.]+)\}\}',section)==expected[q]
            prompt=re.search(r'Calculate and interpret[^\n]+',section).group(0)
            assert prompt in so
        assert '1 points.' not in ex+so
        assert not re.search(r'\b(?:meal|reservation|distributor|produce crate|protection provider|travel platform|library|ticket)\b',ex+so,re.I)
        assert ex.count(r'\ResponseStage{Response sheet ')==2
        assert so.count(r'\textbf{Proposed partial credit.}')==18
        rubric_totals=[]
        for rubric in re.findall(r'\\textbf\{Proposed partial credit\.\}(.*?)\\end\{minipage\}',so,re.S):
            values=list(map(F,re.findall(r' & (?:\\textbf\{)?([\d.]+)\}?\\\\',rubric)));assert sum(values[:-1])==values[-1];rubric_totals.append(values[-1])
        assert rubric_totals==[F(x) for row in expected for x in row]
        assert sum(rubric_totals[:6])==8 and sum(rubric_totals[6:])==18
        pair_checks.append(dict(version=f'1.{v}',exact_statements=True,marks=[8,18,26],rubrics=18,response_sheets=2))
    # The existing exams must match the saved bytes after removing one header line.
    for v in range(1,5):
        name=f'G10_T2_L1_C1C2_exam_1_{v}.tex';now=(DEST/name).read_bytes();old=(WORK/name).read_bytes()
        added=('\\par\\textbf{VERSION 1.'+str(v)+'}').encode()
        assert now.count(added)==1 and now.replace(added,b'')==old
    hashes=json.loads((WORK/'baseline.json').read_text())
    allowed={str((DEST/f'G10_T2_L1_C1C2_exam_1_{v}.{ext}').relative_to(ROOT)) for v in range(1,5) for ext in ('tex','pdf')}
    changed=[];external_changes=[]
    for rel,digest in hashes.items():
        if hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()!=digest:
            if rel==str(Path('.agents/skills/global-economics-exam/assets/template_exam.tex')):
                external_changes.append(rel)
            else:
                assert rel in allowed,('Unauthorized pre-existing change',rel)
                changed.append(rel)
    result=dict(source_pair=['G10_T2_L1_C1C2_exam_1.tex','G10_T2_L1_C1C2_exam_solution_1.tex'],comparison_pairs=comparison_pairs+['unnumbered'],
        operation_steps_per_version=sum(len(ts) for ts in traces['base'].values()),traces=traces,structural_repetitions=repeats,pair_checks=pair_checks,
        baseline_artifacts=len(hashes),authorized_preexisting_changes=changed,external_concurrent_changes=external_changes,unauthorized_task_changes=[],
        limitations=['Unnumbered original Q3–5 have different grouping/likelihood structures; procedural equivalence is evaluated against the explicitly designated version-1 pair.'])
    (WORK/'verification.json').write_text(json.dumps(result,indent=2,default=str))
    print(json.dumps({k:value for k,value in result.items() if k not in ('traces','structural_repetitions')},indent=2))

if __name__=='__main__':main()
