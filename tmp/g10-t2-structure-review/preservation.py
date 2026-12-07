from pathlib import Path
from collections import Counter
import re,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
SOURCE=ROOT/'book/grade10/term_2/1-practice_activities'

def group(s,pos,op='{',cl='}'):
    assert s[pos]==op,(pos,s[pos:pos+40])
    depth=1; start=pos+1;pos+=1
    while depth:
        if s[pos]=='\\':
            # Only escaped delimiters, not arbitrary control sequences.
            if pos+1<len(s) and s[pos+1] in (op,cl):pos+=2;continue
        if s[pos]==op:depth+=1
        if s[pos]==cl:depth-=1
        pos+=1
    return s[start:pos-1],pos

def rewrite_command(s,name,n,fn,optional=False):
    pattern=re.compile(r'\\'+name+r'(?![A-Za-z])\*?')
    out=[];pos=0
    for m in pattern.finditer(s):
        if m.start()<pos:continue
        at=m.end();opts=[]
        while at<len(s) and s[at].isspace():at+=1
        if optional:
            while at<len(s) and s[at]=='[':
                opt,at=group(s,at,'[',']');opts.append(opt)
                while at<len(s) and s[at].isspace():at+=1
        args=[]
        try:
            for _ in range(n):
                arg,at=group(s,at);args.append(arg)
                while at<len(s) and s[at].isspace():at+=1
        except (AssertionError,IndexError):continue
        out.append(s[pos:m.start()]);out.append(fn(args,opts)+'\n');pos=at
    return ''.join(out)+s[pos:]

def split_top(s,delimiter):
    result=[];start=0;pos=0
    while pos<len(s):
        if s[pos]=='{':_,pos=group(s,pos);continue
        if s[pos]==delimiter:result.append(s[start:pos]);start=pos+1
        pos+=1
    result.append(s[start:]);return [x.strip() for x in result if x.strip()]

def question_entries(s):
    found=[]
    def capture(a,o):
        for entry in split_top(a[0],','):
            fields=split_top(entry,'/')
            if len(fields)==3:
                found.append(tuple(x[1:-1] if x.startswith('{') and x.endswith('}') else x for x in fields))
        return ''
    rewrite_command(s,'QuestionsTasks',1,capture,True)
    return found

def canonical(s):
    s=re.sub(r'(?<!\\)%[^\n]*','',s)
    s=rewrite_command(s,'shortstack',1,lambda a,o:a[0].replace('\\\\',' '),True)
    s=s.replace(r'\HighlightViewerLongtableFix','')
    # New linked task blocks expose exactly the pre-existing task text.
    def tasks(a,o):
        text=[]
        for entry in split_top(a[0],','):
            f=split_top(entry,'/');assert len(f)==3,f
            text.append(f[2])
        return '\n'.join(text)
    s=rewrite_command(s,'QuestionsTasks',1,tasks,True)
    s=rewrite_command(s,'SectionProblemsTableOfContents',1,lambda a,o:'')
    s=rewrite_command(s,'addcontentsline',3,lambda a,o:'')
    for name in ['section','subsection','subsubsection']:
        s=rewrite_command(s,name,1,lambda a,o:'',True)
    for name,n in [('label',1),('setcounter',2),('Needspace',1),('needspace',1),('vspace',1),('enlargethispage',1)]:
        s=rewrite_command(s,name,n,lambda a,o:'',True)
    s=re.sub(r'\\secInicio(?:\[[^\]]*\]){0,2}','',s)
    s=re.sub(r'\\nopagebreak(?:\[\d\])?', '',s)
    s=re.sub(r'\\(?:clearpage|phantomsection|par|noindent|smallskip|medskip|enspace)\b','',s)
    s=rewrite_command(s,'TaskHyperref',2,lambda a,o:a[1])
    s=re.sub(r'\\item(?:\[[^\n]*?\])?','',s)
    s=re.sub(r'\\(?:begin|end)\{(?:description|enumerate)\}','',s)
    s=re.sub(r'\\textbf\{(?:C\d(?:-(?:\d|#\d))?|Evaluated criteria --- C1):?\}','',s)
    s=s.replace(r'\textbf{Questions/Tasks}','')
    # Braces and whitespace are markup; retain all other TeX tokens/words.
    return Counter(re.findall(r'\\[A-Za-z@]+|\\.|[A-Za-z]+|\d+(?:\.\d+)?|[^\s{}]',s))

def math(s):
    s=re.sub(r'(?<!\\)%[^\n]*','',s)
    expressions=re.findall(r'(?<!\\)\$(?:[^$]|\\\$)*?(?<!\\)\$|(?<!\\)\\\[[\s\S]*?(?<!\\)\\\]|(?<!\\)\\\([\s\S]*?(?<!\\)\\\)',s)
    # Display equation environments have no dollar delimiters.
    expressions+=re.findall(r'\\begin\{(?:align\*?|equation\*?|gather\*?)\}[\s\S]*?\\end\{(?:align\*?|equation\*?|gather\*?)\}',s)
    return Counter(re.sub(r'\s+','',x) for x in expressions)

results=[]
for old in sorted((WORK/'baseline').glob('*.tex')):
    a=old.read_text(encoding='utf-8');b=(SOURCE/old.name).read_text(encoding='utf-8')
    ca,cb=canonical(a),canonical(b)
    ma,mb=math(a),math(b)
    labels_a=set(re.findall(r'\\label\{([^}]+)\}',a));labels_b=set(re.findall(r'\\label\{([^}]+)\}',b))
    structure=re.findall(r'\\section\{([^}]+)\}',b[b.index(r'\begin{document}'):])
    item={'source':old.name,'instructional_tokens_equal':ca==cb,'math_expressions_equal':ma==mb,'math_expressions':sum(ma.values()),'stable_labels_preserved':labels_a<=labels_b,'sections':structure,'removed_tokens':dict(ca-cb),'added_tokens':dict(cb-ca)}
    results.append(item);print(json.dumps(item))
(WORK/'preservation-results.json').write_text(json.dumps(results,indent=2))
if not all(x['instructional_tokens_equal'] and x['math_expressions_equal'] and x['stable_labels_preserved'] for x in results):sys.exit(1)
