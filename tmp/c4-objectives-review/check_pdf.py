"""Check this activity's rendered headings, obsolete notation and variant content."""
from pathlib import Path
import re,json,collections
from pypdf import PdfReader
here=Path(__file__).resolve().parent
reports=[];texts=[]
headings=['Extract information on study and cost inputs','Collection cost','Standard error and margin','Uncertainty penalty','Combine costs and compare','Extract relevant information','Obtain the Margin of Error','Estimate the sample SD','Find largest SD','Find largest Margin of Error']
for path in (here/'build/G11_T2_L1_C4_practice.pdf',here/'disabled-build/disabled.pdf'):
    pdf=PdfReader(path)
    pages=[p.extract_text() for p in pdf.pages]
    text='\n'.join(pages);texts.append(text)
    lines=[re.sub(r'\s+',' ',line).strip() for line in text.splitlines()]
    counts={heading:lines.count(heading) for heading in headings}
    assert all(value==7 for value in counts.values()),counts
    assert not re.search(r'\bE(?:_0)?\b',text)
    assert not re.search(r'Interval and width|Read the full width|Width bounds|Compare like quantities',text)
    assert all(len(re.sub(r'\s','',page))>50 for page in pages),'Nearly empty page'
    reports.append({'pdf':str(path),'pages':len(pages),'diagram_heading_counts':counts,'nearly_empty_pages':[]})
# Remove whitespace to account for highlighted token boundaries and line wrapping.
canonical=lambda text:re.sub(r'\s+','',text)
equal=canonical(texts[0])==canonical(texts[1])
report={'variants':reports,'identical_content_ignoring_whitespace':equal}
(here/'rendered-content-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
