"""Content-preservation assertions specific to the four notation posters."""
from pathlib import Path
import re,json,sys,difflib
import pdfplumber
from pypdf import PdfReader
root=Path(__file__).resolve().parent
before=(root/'baseline.tex').read_text(encoding='utf-8')
after=(root.parents[1]/'book/fundamentals/mathematics_notation_posters.tex').read_text(encoding='utf-8')
def content(s,ident):
    start=s.index('\\posterheader{'+ident)
    end=s.find('\\newpage',start)
    if end<0:end=s.index('\\end{document}',start)
    s=s[start:end]
    s=re.sub(r'^\s*%[^\n]*\n','',s,flags=re.M)
    s=re.sub(r'\\setlength\{\\parskip\}\{[^}]*\}\s*','',s)
    s=re.sub(r'(\\(?:vspace|calculusrowpadding)\*?\{)[^}]*(\})',r'\1DIM\2',s)
    s=re.sub(r'(\\setlength\{\\RowPadding\}\{)[^}]*(\})',r'\1DIM\2',s)
    s=re.sub(r'(?<=\\kern)\d+(?:\.\d+)?pt','DIM',s)
    s=re.sub(r'(\(\\ht\\CellContent\+\\dp\\CellContent\)/2\+)\d+(?:\.\d+)?mm',r'\1DIM',s)
    s=re.sub(r'(\\\\)\[\d+(?:\.\d+)?mm\]',r'\1[DIM]',s)
    return s
checks={}
for ident in ['A-1','A-2','B-1','B-2']:
    a,b=content(before,ident),content(after,ident)
    if a!=b:
        print(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True))))
        raise AssertionError(ident+' non-spacing source difference')
    checks[ident]='Body identical except explicitly allowed vertical dimensions and paragraph spacing; comments excluded, inline percent signs retained.'
assert re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',before,re.S)==re.findall(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',after,re.S)
for macro in ['TitleFont','KickerFont','HeadingFont','DefinitionFont','SymbolFont','ExampleFont','TableHeadFont','FooterFont']:
    pattern=r'\\(?:re)?newcommand\{\\'+macro+r'\}[^\n]*'
    assert re.findall(pattern,before)==re.findall(pattern,after),macro
assert before.count('\\PosterHighlightstrue')==after.count('\\PosterHighlightstrue')==1
assert re.findall(r'\\definecolor[^\n]*',before)==re.findall(r'\\definecolor[^\n]*',after)
report={'source':checks,'graphs':'All six TikZ environments byte-identical, including coordinates, proportions, labels, domains and values.',
        'style':'All font definitions, colors and highlight toggle unchanged.'}
if len(sys.argv)>1:
    new=Path(sys.argv[1]); old=root/'baseline.pdf'
    with pdfplumber.open(old) as a,pdfplumber.open(new) as b:
        assert len(a.pages)==len(b.pages)==4
        glyphs=[]
        for i,(ap,bp) in enumerate(zip(a.pages,b.pages)):
            assert len(ap.chars)==len(bp.chars),(i,len(ap.chars),len(bp.chars))
            largest=0
            for j,(ac,bc) in enumerate(zip(ap.chars,bp.chars)):
                for key in ['text','fontname','non_stroking_color']:
                    assert ac[key]==bc[key],(i,j,key,ac[key],bc[key])
                for key in ['x0','x1','size']:
                    d=abs(ac[key]-bc[key]);largest=max(largest,d)
                    assert d<0.003,(i,j,key,d)
            glyphs.append({'page':i+1,'glyphs':len(ap.chars),'max_horizontal_or_size_difference_pt':largest})
        report['PDF_glyphs']=glyphs
    r=PdfReader(new)
    report['PDF_boxes']=[{'MediaBox':list(p.mediabox),'CropBox':list(p.cropbox)} for p in r.pages]
    assert all(list(p.mediabox)==list(p.cropbox)==[0,0,612,936] for p in r.pages)
(root/'content-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
