from pathlib import Path
import re,json,sys,hashlib
from pypdf import PdfReader
base=Path(__file__).resolve().parent
source=base.parents[1]/'book/grade10/term_2/3-slides/G10_T2_L1_C4_slides_basic_example.tex'
tex=source.read_text(encoding='utf-8')
assert len(re.findall(r'\\begin\{frame\}',tex))==53
assert r'\input{' not in tex and r'\includegraphics' not in tex
assert tex.count(r'\newif\ifGTenHighlights')==1
assert tex.count(r'\newlength{\GEHighlightVerticalPadding}')==1
assert r'inner ysep=\GEHighlightVerticalPadding' in tex
assert '\\only<' not in tex and '\\shrink' not in tex
for letter in 'ABCDEF':
 assert tex.count('label=overview-'+letter+']')==1
 assert tex.count('label=summary-'+letter+']')==1
assert tex.count('label=ge-opening-legend-recap]')==1
assert 'fill opacity=0.20,draw opacity=1,text opacity=1' in tex
a=tex.index(r'\expandafter\newcommand\csname BodyA4')
b=tex.index(r'\expandafter\newcommand\csname BodyB1')
seqs=re.findall(r'\\Seq\{([SF]{4})\}',tex[a:b])
assert len(set(seqs))==16 and len(seqs)==17 and seqs.count('SFSF')==2
reports={}
for version in sys.argv[1:]:
 folder=base/version
 pdf=PdfReader(folder/'lesson.pdf')
 nav=(folder/'lesson.nav').read_text()
 ranges=[tuple(map(int,r)) for r in re.findall(r'\\beamer@framepages\s*\{(\d+)\}\{(\d+)\}',nav)]
 assert len(pdf.pages)==102 and len(ranges)==53
 assert ranges[0]==(1,1) and ranges[-1]==(102,102)
 assert r'\inserttotalframenumber {53}' in nav
 log=(folder/'lesson.log').read_text(errors='replace')
 assert not re.search(r'Overfull|undefined references|Missing character|LaTeX Warning|Package .*Warning',log)
 first=pdf.pages[0].extract_text()
 assert 'four potential sticker customers' in first
 assert all(s in first for s in ['Find the probability','Construct the cumulative','at most two'])
 assert not any(s in first for s in ['0.8208','binomial','513'])
 recap=pdf.pages[4].extract_text()
 for name in ['Trial events','Indicator; count','Fixed trial count','Success; failure','Money; rule','Probability mass','Cumulative probability','Expectation','Break-even probability']:
  assert name in recap, (version,name)
 assert 'Brief meaning' not in recap
 assert all(f'{i}/53' in pdf.pages[end-1].extract_text() for i,(start,end) in enumerate(ranges,1))
 same= (folder/'lesson.tex').read_text(encoding='utf-8')
 if version in ['release','approved']:assert same==tex
 if version.startswith('disabled'):assert '\n\\GTenHighlightsfalse % Uncomment' in same
 if version.startswith('grayscale'):assert same.startswith(r'\PassOptionsToPackage{gray}{xcolor}')
 reports[version]={'pages':102,'logical_frames':53,'clean_final_log':True,
  'source_hash':hashlib.sha256(same.encode()).hexdigest(),'logical_page_ranges':ranges}
(base/'release_audit.json').write_text(json.dumps(reports,indent=2))
print(json.dumps({k:{a:b for a,b in v.items() if a!='logical_page_ranges'} for k,v in reports.items()},indent=2))
