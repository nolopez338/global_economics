from pathlib import Path
from pypdf import PdfReader, PdfWriter
import json, re, hashlib, difflib

root = Path(__file__).resolve().parent
name = 'G10_T2_L1_C1C2_exam_solution_1_1'
source = root.parents[1] / 'book/grade10/term_2/4-learning_evidences' / (name + '.tex')
old = (root / 'before' / (name + '.tex')).read_bytes()
new = source.read_bytes()
marker = br'\section*{Summarized solutions}'
assert old.split(marker)[0] == new.split(marker)[0]
(root / 'source.diff').write_text(''.join(difflib.unified_diff(old.decode().splitlines(True), new.decode().splitlines(True), fromfile='preserved workspace', tofile='revised workspace')), encoding='utf-8')
report = {'source_prefix_unchanged': True, 'source_sha256':hashlib.sha256(new).hexdigest()}
for label, folder in [('before','before'),('after','final-build')]:
    pdf = PdfReader(root / folder / (name + '.pdf'))
    summary_pages = [i + 1 for i,p in enumerate(pdf.pages) if 'Summarized solutions' in p.extract_text() and i > 0]
    assert summary_pages == [30]
    report[label] = {'pdf_pages':len(pdf.pages), 'summary_start':30, 'summary_pages':len(pdf.pages)-29}
    writer = PdfWriter()
    for page in pdf.pages[:29]:
        writer.add_page(page)
    writer.write(root / (label + '-prefix.pdf'))
    outlines = []
    def visit(nodes):
        for node in nodes:
            if isinstance(node,list):
                visit(node)
            else:
                outlines.append((node.title,pdf.get_destination_page_number(node)+1))
    visit(pdf.outline)
    report[label]['bookmarks'] = outlines
    assert outlines[-1] == ('Summarized solutions',30)
    if label == 'after':
        destinations=[]
        for ref in pdf.pages[-1].get('/Annots',[]):
            annot = ref.get_object()
            action = annot.get('/A',{})
            dest = action.get('/D')
            if dest:
                destinations.append(pdf.get_destination_page_number(pdf.named_destinations[dest])+1)
        assert destinations == [1,30], destinations
        report['final_return_links'] = destinations
log = (root / 'final-build' / (name + '.log')).read_text(errors='replace')
diagnostics = [line for line in log.splitlines() if re.search(r'LaTeX Warning|Package \w+ Warning|Overfull|Underfull|Missing character|undefined|multiply defined',line)]
assert not diagnostics, diagnostics
report['final_log_diagnostics'] = diagnostics
(root / 'final-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
