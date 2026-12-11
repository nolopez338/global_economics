"""Audit only this task's document and its fixed baseline/candidate pairs."""
from pathlib import Path
from collections import Counter
import re
import json
from pypdf import PdfReader
from pypdf.generic import IndirectObject, NullObject

root = Path(__file__).parent
name = 'G10_T2_L1_C1C2_exam_solution_1_1'
target = root.parents[1] / f'book/grade10/term_2/4-learning_evidences/{name}.tex'
source = target.read_text(encoding='utf-8')
live = re.sub(r'(?<!\\)%[^\n]*', '', source)
headers = re.compile(r'\\(?:newcommand|renewcommand)\s*\{?\\([A-Za-z@]+)\}?')
defined = headers.findall(live)
invocations = Counter(re.findall(r'\\([A-Za-z@]+)', headers.sub('', live)))
helpers = {n: invocations[n] for n in defined if n not in ('score', 'arraystretch', '@maketitle', 'subsection')}
helpers['ProposedPartialCredit (environment)'] = live.count(r'\begin{ProposedPartialCredit}')
assert all(n >= 3 for n in helpers.values()), helpers
assert not re.search(r'\\Q(?:One|Two|Three|Four|Five|Six)|\\CreditDescription', live)
assert not re.search(r'\\(?:let|NewDocumentCommand|newenvironment)\b', live)
assert source.count(r'% \GTenHighlightsfalse % Uncomment to disable instructional highlights.') == 1

# Each retained native plot style also meets the written-use threshold.
styles = {}
for style in ('keyaxis', 'keyCombined', 'keyMass', 'keyPhantom', 'keyStep', 'keyIncluded', 'keyExcluded', 'keyCorrespondence'):
    # Bare key names inside [] or {} are native style invocations; exclude
    # command names, calculated-coordinate names and definition headers.
    styles[style] = len(re.findall(r'(?<![A-Za-z\\])' + style + r'(?=[,}\]])', live))
assert all(n >= 3 for n in styles.values()), styles

report = {'helpers': helpers, 'native_plot_styles': styles, 'comparisons': {}}
for variant, old, new in (
    ('enabled', root / 'baseline', root / 'final-3'),
    ('disabled', root / 'baseline-off', root / 'final-off-3'),
):
    readers = [PdfReader(folder / f'{name}.pdf') for folder in (old, new)]
    snapshots = []
    for reader in readers:
        page_ids = {p.indirect_reference.idnum: i + 1 for i, p in enumerate(reader.pages)}
        def canonical(value):
            if isinstance(value, IndirectObject):
                if value.idnum in page_ids:
                    return {'physical_page': page_ids[value.idnum]}
                return canonical(value.get_object())
            if isinstance(value, dict):
                return {str(k): canonical(v) for k, v in value.items()}
            if isinstance(value, (list, tuple)):
                return [canonical(v) for v in value]
            if isinstance(value, NullObject):
                return None
            if value is None or isinstance(value, (str, int, float, bool)):
                return value
            return str(value)
        # Destinations include exact target coordinates; link annotations
        # include rectangles, appearance settings and action destinations.
        snapshots.append({
            'destinations': canonical(reader.named_destinations),
            'outlines': canonical(reader.outline),
            'links': [[canonical({k: v for k, v in a.get_object().items() if k != '/P'})
                       for a in p.get('/Annots', [])] for p in reader.pages],
            'page_labels': reader.page_labels,
        })
    for field in snapshots[0]:
        assert snapshots[0][field] == snapshots[1][field], (variant, field)
    text_equal = [a.extract_text() == b.extract_text() for a, b in zip(*[r.pages for r in readers])]
    assert all(text_equal), (variant, 'text', text_equal)
    # Aux comparison includes labels, numbering, reference strings and PGF
    # positions. Bookmark debugging source-line numbers naturally change.
    aux = [re.sub(r'srcline=\{\d+\}', 'srcline={source line}',
                  (folder / f'{name}.aux').read_text(encoding='utf-8'))
           for folder in (old, new)]
    assert aux[0] == aux[1], (variant, 'aux')
    assert (old / f'{name}.toc').read_bytes() == (new / f'{name}.toc').read_bytes(), (variant, 'toc')
    report['comparisons'][variant] = {
        'page_text_equal': text_equal,
        'navigation_equal': True,
        'aux_equal_except_bookmark_source_line_metadata': True,
        'toc_equal': True,
        'destinations': len(readers[1].named_destinations),
        'link_annotations': sum(len(p.get('/Annots', [])) for p in readers[1].pages),
    }
(root / 'source-navigation-audit.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
