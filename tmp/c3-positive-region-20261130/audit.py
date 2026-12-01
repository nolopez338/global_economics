"""Task-specific audit for the C3 positive-region update; not a general validator."""
from pathlib import Path
import json
import re
from pypdf import PdfReader

task = Path(__file__).parent
baseline = PdfReader(task / 'baseline/G10_T2_L1_C3_practice_activity.pdf')
enabled = PdfReader(task / 'enabled/enabled.pdf')
disabled = PdfReader(task / 'disabled/disabled.pdf')
expected_pages = [7, 11, 20, 27, 34, 41, 48, 57, 67]
assert len(baseline.pages) == len(enabled.pages) == 68
assert [list(p.mediabox) for p in baseline.pages] == [list(p.mediabox) for p in enabled.pages]
assert [p.extract_text() for p in baseline.pages] == [p.extract_text() for p in enabled.pages]

results = []
for name, reader, log_path in [
    ('baseline', baseline, task / 'baseline/G10_T2_L1_C3_practice_activity.log'),
    ('enabled', enabled, task / 'enabled/enabled.log'),
    ('disabled', disabled, task / 'disabled/disabled.log'),
]:
    log = log_path.read_text(errors='replace')
    assert not re.search(r'Warning|Overfull|Underfull|Missing character|^!', log, re.M), name
    names = reader.named_destinations
    assert all(0 <= reader.get_destination_page_number(d) < len(reader.pages) for d in names.values())
    links = 0
    fills = []
    graph_counts = []
    for number, page in enumerate(reader.pages, 1):
        for ref in page.get('/Annots', []):
            ann = ref.get_object()
            dest = ann.get('/Dest')
            action = ann.get('/A')
            if action and action.get('/S') == '/GoTo':
                dest = action.get('/D')
            if dest is not None:
                links += 1
                if isinstance(dest, str):
                    assert dest in names, (name, number, dest)
                else:
                    assert dest[0].get_object().get('/Type') == '/Page'
        ext = page['/Resources'].get('/ExtGState', {})
        if hasattr(ext, 'get_object'):
            ext = ext.get_object()
        fill_keys = {key for key, ref in ext.items()
                     if abs(float(ref.get_object().get('/ca', 1)) - .08) < 1e-9}
        assert all(float(ref.get_object().get('/CA', 1)) == 1 for ref in ext.values())
        page_fills = 0
        for operands, operator in page.get_contents().operations:
            if operator == b'gs' and operands[0] in fill_keys:
                page_fills += 1
        if page_fills:
            fills.append({'page': number, 'fills': page_fills})
        if 'Task 2 summary: parallel expectation analyses.' in page.extract_text():
            graph_counts.append(number)
    if name == 'enabled':
        assert [record['page'] for record in fills] == expected_pages
        assert [record['fills'] for record in fills] == [2, 2, 2, 2, 2, 2, 2, 3, 3]
        assert graph_counts == expected_pages
    else:
        assert not fills
    results.append({'variant': name, 'pages': len(reader.pages), 'links': links,
                    'destinations': len(names), 'fills': fills, 'graph_pages': graph_counts})
assert set(baseline.named_destinations) == set(enabled.named_destinations)
for key in baseline.named_destinations:
    assert baseline.get_destination_page_number(baseline.named_destinations[key]) == enabled.get_destination_page_number(enabled.named_destinations[key])
(task / 'pdf-audit.json').write_text(json.dumps(results, indent=2))
print(json.dumps(results, indent=2))
print('PASS: preserved 68-page layout/text/navigation; 20 fills on nine graph pages; fill alpha 0.08, stroke alpha 1; highlights-off omits fills; clean logs.')
