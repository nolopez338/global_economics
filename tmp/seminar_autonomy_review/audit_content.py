"""Task-specific preservation and visible-language checks for five activities."""
from pathlib import Path
import json
import re
import subprocess
from pypdf import PdfReader

root = Path(__file__).resolve().parents[2]
folder = root / 'book/seminars/term_2'
build = root / 'tmp/seminar_autonomy_review'
names = ['C1C2', 'C3C4', 'C5C6', 'C7C8', 'C9C10']
forbidden = re.compile(r'\b(?:C\d+|P\d+|D\d+|H\d*|R\d+|V\d+|PL\d+|PR\d+|IA)\b')
report = {}
for name in names:
    filename = name + '-Activity.tex'
    rel = 'book/seminars/term_2/' + filename
    before = subprocess.check_output(['git', 'show', 'HEAD:' + rel], cwd=root).decode('utf-8')
    after = (folder / filename).read_text(encoding='utf-8')
    objectives = re.findall(r'\\concept\{C\d+\.\} ([^\n]+)', before)
    objectives = [o.removesuffix('\\\\') for o in objectives]
    assert len(objectives) == 2 and all(o in after for o in objectives), name
    for pattern in [r'\\newcommand[^\n]+', r'\\definecolor[^\n]+', r'\\label\{[^}]+\}', r'\[series=[^]]+\]', r'\[resume=[^]]+\]']:
        assert re.findall(pattern, before) == re.findall(pattern, after), (name, pattern)
    body = after.split(r'\begin{document}', 1)[1]
    assert not forbidden.search(body), name
    assert not re.search(r'file:|checklist|trabajo anterior|actividad anterior|códigos|Guía \d', body), name
    pdf = build / (name + '-Activity') / (name + '-Activity.pdf')
    reader = PdfReader(pdf)
    text = '\n'.join(p.extract_text() or '' for p in reader.pages)
    assert not forbidden.search(text), (name, 'PDF')
    assert not forbidden.search(str(reader.metadata.title)), (name, 'metadata')
    links = []
    for page in reader.pages:
        for ref in page.get('/Annots', []):
            annot = ref.get_object()
            action = annot.get('/A', {})
            if hasattr(action, 'get_object'):
                action = action.get_object()
            if action:
                assert action.get('/S') == '/URI', (name, action)
                links.append(str(action.get('/URI')))
    assert links == ['https://www.overleaf.com/'], (name, links)
    log = pdf.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
    assert not re.search(r'Warning:|Overfull|Underfull|undefined|Missing character|^!', log, re.M), name
    report[name] = {'pages': len(reader.pages), 'objectives_preserved': 2,
                    'visible_internal_codes': 0, 'log_diagnostics': 0,
                    'links': links}

# Exact preservation of all supplied assessment aspects and questions.
target = (folder / 'C1C2-Activity.tex').read_text(encoding='utf-8')
normalize = lambda s: re.sub(r'\s+', ' ', s).strip()
target = normalize(target)
mixed = (folder / 'checklist_evaluativo_feria.tex').read_text(encoding='utf-8')
aspects = re.findall(r'\\criterion\{([^}]+)\}', mixed, re.S)
assert len(aspects) == 21 and all(normalize(a) in target for a in aspects)
own = (folder / 'checklist_evaluativo_feria2.tex').read_text(encoding='utf-8')
questions = re.findall(r'\\assessmentquestion\{\d+\}\{([^}]+)\}', own)
assert len(questions) == 4 and all(normalize(q) in target for q in questions)
report['assessment'] = {'mixed_aspects_preserved': 21, 'own_group_questions_preserved': 4}
(build / 'content-audit.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
