"""Document-specific final PDF, diagnostics, and destination-placement checks."""
from pathlib import Path
import importlib.util
import hashlib
import json
import re
from pypdf import PdfReader
import pdfplumber

review = Path(__file__).resolve().parent
root = review.parents[1]
helper = root / '.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py'
spec = importlib.util.spec_from_file_location('existing_pdf_link_helper', helper)
link_helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(link_helper)
reports = {}
for variant in ['default', 'disabled']:
    folder = review / variant
    pdf = folder / 'binomial_combinations.pdf'
    aux = folder / 'binomial_combinations.aux'
    reader = PdfReader(pdf)
    diagnostics = (folder/'binomial_combinations.log').read_text(encoding='utf-8', errors='replace')
    assert not re.search(r'Overfull \\[hv]box|Underfull \\[hv]box|LaTeX Warning|Package \S+ Warning|^!|ignored error|Missing character:', diagnostics, re.M)
    assert len(reader.pages) == 11
    navigation = link_helper.inspect(pdf, aux)
    assert navigation['errors'] == []
    label_targets = {}
    auxiliary = aux.read_text(encoding='utf-8')
    for match in re.finditer(r'\\newlabel\{', auxiliary):
        label, pos = link_helper.tex_group(auxiliary, match.end()-1)
        raw_fields, pos = link_helper.tex_group(auxiliary, pos)
        fields = []
        offset = 0
        while offset < len(raw_fields) and raw_fields[offset] == '{':
            value, offset = link_helper.tex_group(raw_fields, offset)
            fields.append(value)
        if len(fields) >= 4:
            label_targets[label] = fields[3]
    placement = []
    with pdfplumber.open(pdf) as document:
        for number in range(1, 7):
            label = f'bc:a{number}'
            destination = reader.named_destinations[label_targets[label]]
            index = reader.get_destination_page_number(destination)
            page = document.pages[index]
            heading = page.search(f'Answer {number}:', regex=False)
            assert len(heading) == 1, (variant, label, heading)
            anchor_y = float(page.height) - float(destination['/Top'])
            heading_y = heading[0]['top']
            assert 0 <= heading_y-anchor_y < 20, (variant, label, anchor_y, heading_y)
            placement.append({'answer': number, 'page': index+1,
                              'anchor_above_heading_pt': round(heading_y-anchor_y, 2)})
    reports[variant] = {'pages': len(reader.pages), 'diagnostics': 'clean',
                        'internal_links': navigation['internal_links'],
                        'named_destinations': navigation['named_destinations'],
                        'answer_heading_destinations': placement,
                        'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest()}
(review/'pdf-checks.json').write_text(json.dumps(reports, indent=2), encoding='utf-8')
print(json.dumps(reports, indent=2))
