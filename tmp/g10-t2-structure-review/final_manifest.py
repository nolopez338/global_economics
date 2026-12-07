from pathlib import Path
import json,re,hashlib

w=Path(__file__).resolve().parent;root=w.parents[1]
src=root/'book/grade10/term_2/1-practice_activities'
preservation={x['source']:x for x in json.loads((w/'preservation-results.json').read_text())}
visual={x['source']:x for x in json.loads((w/'visual-review.json').read_text())}
returns={x['source']:x for x in json.loads((w/'return-audit.json').read_text())}
exceptions={
 1:'Existing graphs retained; no separate procedure-summary diagrams supplied.',
 2:'Existing graphs retained; no separate procedure-summary diagrams supplied.',
 3:'Existing numerical procedure illustrations retained without regeneration.',
 4:'No component exception; existing structure retained.',
 5:'Existing running-example introduction and two-column notation reference retained; no procedure diagrams supplied.',
 6:'Existing running-example introduction and two-column notation reference retained; no procedure diagrams supplied.',
 7:'Existing running-example introduction and two-column notation reference retained; no procedure diagrams supplied.',
 8:'Two distinct motivating numerical examples are absent from the conceptual introduction; existing references still reach the full score/spread problems. No procedure diagrams supplied.',
 9:'Existing model-selection introduction and two-column notation reference retained; existing selection flowchart retained rather than new procedure diagrams.'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
result=[]
for p in sorted(src.glob('G10_T2_L*_C*_practice_activity.tex')):
 c=int(re.search(r'_C(\d)_',p.name)[1]);out=w/'build'/p.stem;pdf=p.with_suffix('.pdf')
 n=json.loads((out/'navigation.json').read_text());v=visual[p.name];a=preservation[p.name];r=returns[p.name]
 assert a['instructional_tokens_equal'] and a['math_expressions_equal'] and a['stable_labels_preserved']
 assert not n['errors'] and not n['semantic_errors'] and not r['errors']
 assert v['pages_visually_inspected']==list(range(1,n['pages']+1))
 assert sha(p)==v['source_sha256']
 assert sha(pdf)==sha(out/pdf.name)==v['pdf_sha256']
 log=(out/(p.stem+'.log')).read_text(errors='replace')
 warnings=[x.strip() for x in log.splitlines() if re.search(r'Warning|Overfull|Underfull',x)]
 assert not any(re.search(r'Warning|Overfull',x) for x in warnings),warnings
 assert not warnings or c==9,warnings
 result.append({'source':str(p),'pdf':str(pdf),'source_sha256':sha(p),'pdf_sha256':sha(pdf),
   'content_preservation':a,'pages':n['pages'],'all_pages_rendered_and_visually_inspected':True,
   'internal_links_validated':n['internal_links'],'task_solution_returns_validated':r['task_solution_returns'],
   'navigation_errors':n['errors']+n['semantic_errors']+r['errors'],
   'residual_log_messages':warnings,'component_exceptions':exceptions[c]})
report={'scope':'Nine Grade 10 Term 2 practice activities; structure, hierarchy and navigation only.',
 'totals':{'files':len(result),'pages':sum(x['pages'] for x in result),
 'internal_links':sum(x['internal_links_validated'] for x in result),
 'task_solution_returns':sum(x['task_solution_returns_validated'] for x in result),
 'preserved_math_expressions':sum(x['content_preservation']['math_expressions'] for x in result)},
 'verification_limits':['Mathematical content was compared exactly with starting sources; calculations were not independently reauthored.',
 'Default highlight appearance was visually inspected. Alternative disabled/grayscale builds were not run; original renderers, mappings, toggles and dependencies were preserved.'],
 'files':result}
(w/'final-verification.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report['totals']))
