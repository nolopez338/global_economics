from pathlib import Path
import re,json,sys
import verify_batch as v

def calls(s,name,n,optional=False):
    result=[]
    for m in re.finditer(r'\\'+name+r'(?![A-Za-z])',s):
        at=m.end();args=[];opts=[]
        while at<len(s) and s[at].isspace():at+=1
        if optional:
            while s[at]=='[':
                x,at=v.preserve.group(s,at,'[',']');opts.append(x)
                while at<len(s) and s[at].isspace():at+=1
        for _ in range(n):
            x,at=v.preserve.group(s,at);args.append(x)
            while at<len(s) and s[at].isspace():at+=1
        result.append((m.start(),at,args,opts))
    return result

results=[]
for path in sorted(v.SOURCE.glob('G10_T2_L*_C*_practice_activity.tex')):
    c=int(re.search(r'_C(\d)_',path.name)[1]);s=path.read_text();s=s[s.index(r'\begin{document}'):]
    if len(sys.argv)>1 and str(c) not in sys.argv[1:]:continue
    out=v.WORK/'build'/path.stem;labels=v.aux_labels(out/(path.stem+'.aux'))
    pairs=[]
    if c in (1,2):
        for pos,end,a,o in calls(s,'problemTasks',5 if c==1 else 2):
            for i in range(1,4 if c==1 else 3):
                label=f'{a[1]}-{i}' if c==1 else f'sol:{a[1]}-{i}'
                pattern=r'\\solutiontask\{'+re.escape(a[1])+r'\}\{'+str(i)+r'\}' if c==1 else r'\\stage\{'+re.escape(a[1])+r'\}\{'+str(i)+r'\}'
                stage=re.search(pattern,s);assert stage,label
                pairs.append({'criterion':f'{c}-{i}','solution':label,'group':a[0],'question_position':pos,'solution_position':stage.start()})
    else:
        for pos,end,a,o in calls(s,'QuestionsTasks',1,True):
            for entry in v.preserve.split_top(a[0],','):
                criterion,label,text=[x[1:-1] for x in v.preserve.split_top(entry,'/')]
                stage=s.index(r'\label{'+label+'}')
                pairs.append({'criterion':criterion,'solution':label,'group':o[0],'question_position':pos,'solution_position':stage})
    boundaries=sorted(p['solution_position'] for p in pairs)
    errors=[]
    for p in pairs:
        prefix=s[:p['question_position']]
        # Every worked problem has a retained numbered subsection and anchor.
        section=prefix.rfind(r'\subsection{')
        candidates=re.findall(r'\\label\{([^}]+)\}',prefix[section:])
        candidates=[x for x in candidates if x.startswith(('prob:','ex:','subsec:'))]
        assert candidates,(path.name,p)
        problem=candidates[-1];p['problem']=problem
        if c==2 and p['solution'].startswith('sol:payment-intro-'):
            # The retained demonstration explicitly expands Example 1 after
            # Example 2, so its original problem is the earlier payment anchor.
            problem='prob:payment-intro';p['problem']=problem
        stop=next((x for x in boundaries if x>p['solution_position']),len(s))
        returns=re.findall(r'\\secInicio\[([^]]*)\]\[([^]]*)\]',s[p['solution_position']:stop])
        if not returns:errors.append('Missing return for '+p['solution']);continue
        actual_problem,actual_group=returns[0]
        # An alias is valid only if it reaches the same exact named anchor.
        for expected,actual,kind in [(problem,actual_problem,'problem'),(p['group'],actual_group,'group')]:
            if expected not in labels or actual not in labels or labels[expected][3]!=labels[actual][3]:
                errors.append(f'{p["solution"]}: wrong {kind}: {actual}, expected {expected}')
        p['return_problem']=actual_problem;p['return_group']=actual_group
        del p['question_position'];del p['solution_position']
    results.append({'source':path.name,'task_solution_returns':len(pairs),'errors':errors,'mapping':pairs})
    print(json.dumps({'source':path.name,'task_solution_returns':len(pairs),'errors':errors}))
(v.WORK/'return-audit.json').write_text(json.dumps(results,indent=2))
if any(x['errors'] for x in results):sys.exit(1)
