from workflow import *
from fractions import Fraction as F
from author import TASK_MACROS, MARKS, check_math_and_compare
import pypdf, pdfplumber, subprocess
from PIL import Image, ImageOps, ImageDraw

def independent_math():
    result=[]
    for v in ('3','4'):
        for qi,d in enumerate(DATA[v],1):
            f={k:F(str(d[k])) for k in ('N','n','a','b','sa','sb','ka','kb','sigma','mu')}
            r=calc(d);root=math.isqrt(int(d['n']));assert root*root==d['n']
            se=f['sigma']/root
            assert F(str(r['se']))==se
            assert F(str(r['pa']))==f['ka']/f['n']
            assert F(str(r['pb']))==f['kb']/f['n']
            assert F(str(r['dm']))==f['b']-f['a']
            assert F(str(r['ds']))==f['sb']-f['sa']
            assert F(str(r['dp']))==100*(f['kb']/f['n']-f['ka']/f['n'])
            for x in r['levels']:
                m=F(str(Z[x['c']]))*se
                assert F(str(x['moe']))==m
                assert F(str(x['lo']))==f['a']-m
                assert F(str(x['hi']))==f['a']+m
                assert F(str(x['width']))==2*m
                if d['centers']:
                    count=sum(abs(F(str(center))-f['mu'])<m for center in d['centers'])
                    assert count==x['cover']
                else:
                    count=int(d['counts'][0] if x==r['levels'][0] else sum(d['counts'][:2]))
                assert F(str(x['cov']))==F(count,int(x['total']))*100
                assert F(str(x['error']))==abs(F(str(x['cov']))-F(str(x['c'])))
            # Witness: disjoint feasible samples plus a positive two-point remainder.
            n=f['n'];N=f['N'];M=N-2*n
            remainder_mean=(N*f['mu']-n*f['a']-n*f['b'])/M
            sample_ss=(n-1)*(f['sa']**2+f['sb']**2)+n*(f['a']**2+f['b']**2)
            remainder_variance=(N*(f['mu']**2+f['sigma']**2)-sample_ss)/M-remainder_mean**2
            assert remainder_variance>0 and remainder_mean**2>remainder_variance
            assert M.denominator==1 and M.numerator%2==0
            result.append(dict(version=v,question=qi,status='pass',remainder_mean=float(remainder_mean),remainder_SD=math.sqrt(float(remainder_variance))))
    return result

def tex_checks():
    checked=[]
    for v in ('3','4'):
        exam=(DEST/f'{STEM}_{v}.tex').read_text(encoding='utf-8')
        sol=(DEST/f'{STEM}_solution_{v}.tex').read_text(encoding='utf-8')
        for q in (1,2,3):
            shared=sol.split(f'% BEGIN ALTERNATE QUESTION {q}\n')[1].split(f'% END ALTERNATE QUESTION {q}')[0].strip()
            assert shared in exam,(v,q)
        for name in TASK_MACROS:
            pattern=r'\\newcommand\{\\'+name+r'\}\{[^\n]*\}'
            assert re.search(pattern,source_exam)[0]==re.search(pattern,exam)[0]==re.search(pattern,sol)[0]
        assert '\\input{highlights/' not in exam
        for s in (exam,sol):
            assert 'minimum of 4 points in each criterion' in s
            assert 'answers without supporting procedures receive no credit' in s
            assert '1-point penalty per criterion' in s
            for c in ('96\\%&2.054','97\\%&2.170'):assert c in s
            for old in ('Medellin','Cartagena','October electricity','mobile banking','delivery fee','meal price','reusable container','grocery spending','public-transport','basic-services'):
                assert old not in s,(v,old)
        assert sol.count('\\textbf{Proposed partial credit.}')==15
        assert sol.count('\\worked{')==15
        assert len(re.findall(r'\\SubsectionBox\{',exam))==3
        checked.append(dict(version=v,prompts='byte-identical TeX blocks',tasks='original macros identical',rubrics=15))
    return checked

def pdf_checks():
    info=[]
    for v in ('3','4'):
        for part in ('','_solution'):
            stem=f'{STEM}{part}_{v}';pdf=WORK/'build'/stem/(stem+'.pdf')
            reader=pypdf.PdfReader(pdf)
            text='\n'.join(p.extract_text() for p in reader.pages)
            (WORK/(stem+'-pdf-text.txt')).write_text(text,encoding='utf-8')
            assert '??' not in text and '<<' not in text
            links=0
            destinations=reader.named_destinations
            broken=[]
            for p in reader.pages:
                for ann in p.get('/Annots',[]):
                    ann=ann.get_object();act=ann.get('/A',{})
                    if act.get('/S')=='/GoTo':
                        links+=1;target=act.get('/D')
                        if isinstance(target,str) and target not in destinations:broken.append(target)
            assert not broken,broken
            assert len(reader.outline)>=3 if part else True
            with pdfplumber.open(pdf) as doc:
                outside=[]
                for i,page in enumerate(doc.pages,1):
                    for ch in page.chars:
                        if ch['x0']<0 or ch['x1']>page.width+.5 or ch['top']<0 or ch['bottom']>page.height+.5:
                            outside.append((i,ch['text'],ch['x0'],ch['top']))
                assert not outside,outside[:10]
            info.append(dict(stem=stem,pages=len(reader.pages),internal_links=links,named_destinations=len(destinations),broken_links=broken,outside_page_glyphs=outside))
    return info

def render():
    sheets=[]
    for v in ('3','4'):
        for part in ('','_solution'):
            stem=f'{STEM}{part}_{v}';pdf=WORK/'build'/stem/(stem+'.pdf')
            out=WORK/'renders-final'/stem;out.mkdir(parents=True,exist_ok=True)
            cp=subprocess.run(['pdftoppm','-r','105','-png',str(pdf),str(out/'page')],capture_output=True,text=True)
            assert cp.returncode==0,cp.stderr
            pages=sorted(out.glob('page-*.png'))
            for start in range(0,len(pages),4):
                canvas=Image.new('RGB',(1440,1950),'#ddd')
                draw=ImageDraw.Draw(canvas)
                for j,p in enumerate(pages[start:start+4]):
                    im=Image.open(p).convert('RGB');im.thumbnail((704,922))
                    x=8+(j%2)*720;y=36+(j//2)*975
                    canvas.paste(im,(x,y));draw.text((x,y-24),p.name,fill='black')
                sheet=out/f'contact-{start+1:02}.png';canvas.save(sheet);sheets.append(str(sheet))
    return sheets

if __name__=='__main__':
    results=dict(math=independent_math(),tex=tex_checks(),pdf=pdf_checks())
    (WORK/'validation-results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
    print(json.dumps(results,indent=2))
    sheets=render();(WORK/'contact-sheets.json').write_text(json.dumps(sheets,indent=2),encoding='utf-8')
    print('Rendered contact sheets:',len(sheets))
