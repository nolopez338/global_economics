from pathlib import Path
import subprocess,json,re
from pypdf import PdfReader
repo=Path.cwd();run=repo/'tmp/exam-solution-skill-20261211'
for name in ['scaffold','scaffold_off','nonprobability','layout_stress']:
    folder=run/name
    p=subprocess.run([str(Path(__import__('sys').executable)),str(repo/'.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py'),str(folder/(name+'.pdf')),'--aux',str(folder/(name+'.aux')),'--report',str(folder/'links.json')],text=True,stdout=subprocess.PIPE)
    print(name,'navigation',p.returncode,p.stdout.strip())
    r=PdfReader(folder/(name+'.pdf'))
    print('bookmarks:',[x.title for x in r.outline if hasattr(x,'title')])
    texts=[p.extract_text() for p in r.pages]
    (folder/'extracted.txt').write_text('\n'.join(texts),encoding='utf-8')
    log=(folder/(name+'.log')).read_text(errors='replace')
    assert not re.search(r'Overfull|Underfull|LaTeX Warning|Package [^\n]*Warning',log)
    assert p.returncode==0
# Highlighted text is split into different PDF text objects, so compare glyphs
# ignoring whitespace; page numbers and line wrapping are checked separately.
a=PdfReader(run/'scaffold/scaffold.pdf');b=PdfReader(run/'scaffold_off/scaffold_off.pdf')
def canonical(doc):
    return re.sub(r'\s+','', ''.join(p.extract_text() for p in doc.pages))
ca,cb=canonical(a),canonical(b)
print('enabled/disabled extracted glyph sequence identical:',ca==cb,'page counts:',len(a.pages),len(b.pages))
(run/'toggle-text.json').write_text(json.dumps({'equal':ca==cb,'pages':[len(a.pages),len(b.pages)]}))
# Verify all five canonical payload macros are used in detail AND summary.
s=(repo/'.agents/skills/global-economics-exam-solution/assets/example_probability.tex').read_text()
for key in ['ExampleOutcomeMapping','ExamplePMFPair','ExampleCDFPair','ExampleCDFGraph','ExampleInterpretations']:
    assert '\\RequiredResultBox{\\'+key+'}' in s
    assert '\\'+key in s[s.index('\\newcommand{\\ProbabilitySummary}'):]
print('Canonical payload reuse and summary order: PASS')
