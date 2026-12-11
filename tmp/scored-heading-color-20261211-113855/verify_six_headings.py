"""Assertions for this document's six scored headings and preserved baseline."""
from pathlib import Path
import ctypes
import json
import re
import pypdfium2 as pdfium
from pypdf import PdfReader

root = Path(__file__).parent
name = 'G10_T2_L1_C1C2_exam_solution_1_1'
target = root.parents[1] / 'book/grade10/term_2/4-learning_evidences' / (name + '.tex')
old_source = (root / 'before' / (name + '.tex')).read_text(encoding='utf-8')
new_source = target.read_text(encoding='utf-8')
invocations = re.findall(r'^\\sectionScored\{([^{}]+)\}(.*)$', old_source, re.M)
assert len(invocations) == 6
assert invocations == re.findall(r'^\\sectionScored\{([^{}]+)\}(.*)$', new_source, re.M)
insert = new_source[new_source.index('% Match scored headings'):new_source.index('% Neutral task titles')]
assert new_source.replace(insert, '', 1) == old_source
assert '% \\GTenHighlightsfalse % Uncomment to disable instructional highlights.' in new_source

def color(tp, i):
    rgba = [ctypes.c_uint() for _ in range(4)]
    ok = pdfium.raw.FPDFText_GetFillColor(tp.raw, i, *[ctypes.byref(c) for c in rgba])
    return tuple(c.value for c in rgba) if ok else None

def chars(page):
    tp = page.get_textpage()
    result = []
    for i in range(tp.count_chars()):
        ch = chr(pdfium.raw.FPDFText_GetUnicode(tp.raw, i))
        box = tuple(round(v, 4) for v in tp.get_charbox(i))
        result.append((ch, box, color(tp, i)))
    return tp, result

expected = (176, 0, 90, 255)  # Existing links3 = B0005A.
docs = {key: pdfium.PdfDocument(str(path)) for key, path in {
    'baseline': root/'baseline-build'/(name+'.pdf'),
    'final': root/'final-build'/(name+'.pdf'),
    'off': root/'off-build/highlights-off.pdf',
}.items()}
report = {'inventory': invocations, 'pages': {k: len(v) for k,v in docs.items()}}
heading_indices = {}
for key in ('final', 'off'):
    found = []
    heading_indices[key] = {}
    for p in range(len(docs[key])):
        page = docs[key][p]
        tp, glyphs = chars(page)
        for title, score in invocations:
            match = tp.search(title).get_next()
            if match is None:
                continue
            start, length = match
            # Contents entries contain the same wording but keep their original color.
            if glyphs[start][2] != expected:
                continue
            title_boxes = [v[1] for v in glyphs[start:start+length] if not v[0].isspace()]
            low = min(b[1] for b in title_boxes) - 3
            high = max(b[3] for b in title_boxes) + 3
            indices = {i for i,(ch,b,c) in enumerate(glyphs)
                       if not ch.isspace() and b[2]>b[0] and b[3]>b[1]
                       and low <= (b[1]+b[3])/2 <= high}
            assert all(glyphs[i][2] == expected for i in indices), (key,p+1,title)
            row = ''.join(glyphs[i][0] for i in sorted(indices))
            assert row.startswith(str(len(found)+1)), row
            assert '[' in row and 'C' in row and ']' in row, row
            heading_indices[key].setdefault(p, set()).update(range(min(indices), max(indices)+1))
            found.append({'title': title, 'page': p+1, 'printed_row': row,
                          'rgba': expected, 'glyphs_checked': len(indices)})
        tp.close()
        page.close()
    assert len(found) == 6, (key,found)
    report[key+'_headings'] = found

assert len(docs['baseline']) == len(docs['final'])
changed_glyphs = 0
for p in range(len(docs['final'])):
    bp, fp = docs['baseline'][p], docs['final'][p]
    bt, bg = chars(bp)
    ft, fg = chars(fp)
    assert bp.get_size() == fp.get_size()
    assert len(bg) == len(fg), p+1
    for i,(b,f) in enumerate(zip(bg,fg)):
        assert b[:2] == f[:2], (p+1,i,b,f)
        if b[2] != f[2]:
            assert i in heading_indices['final'].get(p,set()), (p+1,i,b,f)
            assert f[2] == expected
            changed_glyphs += 1
    bt.close(); ft.close(); bp.close(); fp.close()
report['changed_glyphs_only_in_six_headings'] = changed_glyphs

def navigation(path):
    reader = PdfReader(path)
    destinations = {k: (reader.get_destination_page_number(v),str(v.get('/Left')),str(v.get('/Top')))
                    for k,v in reader.named_destinations.items()}
    links = [[(str(a.get_object().get('/Rect')), str(a.get_object().get('/Dest')),
               str(a.get_object().get('/A'))) for a in p.get('/Annots',[])] for p in reader.pages]
    def outlines(items):
        return [outlines(x) if isinstance(x,list) else
                (x.title,reader.get_destination_page_number(x)) for x in items]
    return destinations,links,outlines(reader.outline)

assert navigation(root/'baseline-build'/(name+'.pdf')) == navigation(root/'final-build'/(name+'.pdf'))
report['navigation_identical_to_baseline'] = True
for suffix in ('aux','toc'):
    before = (root/'baseline-build'/(name+'.'+suffix)).read_text()
    after = (root/'final-build'/(name+'.'+suffix)).read_text()
    # Added preamble lines necessarily shift bookmark source-line metadata.
    assert re.sub(r'srcline=\{\d+\}', 'srcline={}', before) == re.sub(r'srcline=\{\d+\}', 'srcline={}', after), suffix
report['aux_and_contents_identical_except_source_line_metadata'] = True
(root/'verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
