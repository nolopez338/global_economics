from pathlib import Path
import re, json, hashlib, sys
ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT/'book/grade10/term_2/4-learning_evidences'
VERSIONS = ['1','1_3','1_4','1_5','1_6','1_7']
def plain(s):
    # Remove visual wrappers only; preserve every argument, equation and value.
    pat = r'\\(?:GTenHL\w+|HLCumulativeProbability|CreditDescription)\{'
    while re.search(pat,s):
        m=re.search(pat,s); start=m.end(); depth=1; i=start
        while depth:
            if s[i]=='{' and (i==0 or s[i-1]!='\\'): depth+=1
            if s[i]=='}' and (i==0 or s[i-1]!='\\'): depth-=1
            i+=1
        s=s[:m.start()]+s[start:i-1]+s[i:]
    return s
def compact(s):
    s=plain(s)
    s=s[s.index('\\title'):]
    # All source is read; repetitive graphics are represented by axes, actual
    # coordinates, masses/shadows and correspondence calls rather than styles.
    def graph(m):
        g=m.group()
        lines=[x.strip() for x in g.splitlines() if any(z in x for z in ['begin{axis}', 'coordinates', '\\keyMass{','\\keyPhantom{','\\keyCorrespondence{'])]
        return '\nGRAPH '+ ' '.join(lines)+' END GRAPH\n'
    s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',graph,s,flags=re.S)
    s=re.sub(r'(?m)^\s*%.*\n','',s)
    s=re.sub(r'\\(?:par|smallskip|medskip|noindent|nopagebreak)(?:\[\d\])?',' ',s)
    s=re.sub(r'\\(?:Needspace|vspace|setlength|renewcommand)\{[^\n]*','',s)
    s=re.sub(r'\\(?:toprule|midrule|bottomrule|hline|centering|raggedright|boldmath|displaystyle)','',s)
    s=re.sub(r'\\\\(?:\[[^\]]*\])?', '\n',s)
    s=re.sub(r'\n[ \t]*\n+', '\n',s)
    return s
if __name__=='__main__':
    for v in sys.argv[1:]:
        p=DIR/f'G10_T2_L1_C1C2_exam_solution_{v}.tex'
        raw=p.read_text(encoding='utf-8')
        (Path(__file__).parent/(p.name+'.original')).write_text(raw,encoding='utf-8')
        print('\n=== SOURCE VERSION '+v+' ===\n'+compact(raw))
