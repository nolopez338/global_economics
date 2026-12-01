"""Task-specific checks for the requested five exam response-sheet pairs.

Uses the existing skill renderer/comparator; document expectations are local.
Manual page inspection is still required.
"""
from collections import Counter
from pathlib import Path
import difflib
import json
import re
import subprocess
import sys
import pdfplumber

task = Path(__file__).resolve().parent
root = task.parents[1]
source_dir = root / 'book/grade10/term_2/4-learning_evidences'
skill = root / '.agents/skills/update-latex-complete/scripts'
results = []
baseline_log = (task / 'baseline-build/G10_T2_L1_C1C2_exam_1.log').read_text(errors='replace')
baseline_diagnostics = re.findall(r'(?:Overfull|Underfull) \\[hv]box[^\n]*', baseline_log)
assert len(baseline_diagnostics) == 16
assert all('0.79999pt too wide' in d for d in baseline_diagnostics)

for suffix in ['', '_1', '_2', '_3', '_4']:
    stem = 'G10_T2_L1_C1C2_exam_1' + suffix
    old_source = (task / 'baseline' / (stem + '.tex')).read_text(encoding='utf-8')
    source = (source_dir / (stem + '.tex')).read_text(encoding='utf-8')
    marker = r'\begingroup % Response styling'
    assert old_source.split(marker)[0] == source.split(marker)[0]
    # Exact source-change whitelist; reversing these changes restores the snapshot.
    restored = source.replace(r'\NewDocumentCommand{\MappingTable}{O{\strut} m}{%', r'\newcommand{\MappingTable}[1]{%')
    restored = restored.replace(' #1Outcome & Probability / work & $X$\\\\', ' Outcome & Probability / work & $X$\\\\')
    a, b = restored.index(r'\newcommand{\MappingTable}'), restored.index(r'\newcommand{\PMFTable}')
    restored = restored[:a] + restored[a:b].replace(r'\RepeatBlankRows{#2}', r'\RepeatBlankRows{#1}') + restored[b:]
    restored = restored.replace(r'\ResponsePair{\COne{1}{9}{6}}{\COne{2}{9}{6}}', r'\ResponsePair{\COne{1}{8}{4}}{\COne{2}{9}{6}}')
    restored = restored.replace("% Match the payout table's two-line header and nine 5 mm writing rows.\n" + r' \MappingTable[\rule[-\dimexpr\dp\strutbox+\baselineskip\relax]{0pt}{2\baselineskip}]{9}', r' \MappingTable{7}')
    restored = restored.replace(r'\DistributionBlock{5}{7}{8}', r'\DistributionBlock{5}{3}{4}')
    assert restored == old_source, stem + ': unexpected source change'
    assert '% Ledger: C1 = 4+4 = 8; C2 = 3+3+5+7 = 18; overall = 26.' in source
    diff = ''.join(difflib.unified_diff(old_source.splitlines(True), source.splitlines(True), fromfile='starting/'+stem+'.tex', tofile='updated/'+stem+'.tex'))
    (task / 'source-diffs').mkdir(exist_ok=True)
    (task / 'source-diffs' / (stem + '.diff')).write_text(diff, encoding='utf-8')
    build = task / 'build' / ('exam-1' + suffix)
    candidate = build / (stem + '.pdf')
    log = (build / (stem + '.log')).read_text(errors='replace')
    diagnostics = re.findall(r'(?:Overfull|Underfull) \\[hv]box[^\n]*', log)
    assert [d.split(' in paragraph')[0] for d in diagnostics] == [d.split(' in paragraph')[0] for d in baseline_diagnostics], (stem, diagnostics)
    assert not re.search(r'LaTeX Warning|Package .* Warning|^!', log, re.M), stem
    with pdfplumber.open(task / 'baseline' / (stem + '.pdf')) as old, pdfplumber.open(candidate) as new:
        assert len(old.pages) == len(new.pages) == 4
        assert [p.extract_text() for p in old.pages[:2]] == [p.extract_text() for p in new.pages[:2]]
        geometry = []
        for page_index, ids, pairs in [(2, [1,2,3,4,5,6], [(1,2),(5,6)]), (3, [3,4,5,6], [(5,6)])]:
            page, previous = new.pages[page_index], old.pages[page_index]
            assert Counter(w['text'] for w in page.extract_words()) == Counter(w['text'] for w in previous.extract_words()), (stem, page_index, 'visible text')
            boxes = sorted([c for c in page.curves if c['fill'] and c['non_stroking_color'] == .98], key=lambda c:(round(c['top'],1),c['x0']))
            prior_boxes = sorted([c for c in previous.curves if c['fill'] and c['non_stroking_color'] == .98], key=lambda c:(round(c['top'],1),c['x0']))
            assert len(boxes) == len(ids)
            by_id = dict(zip(ids, boxes))
            prior_by_id = dict(zip(ids, prior_boxes))
            for q, box in by_id.items():
                assert box['stroking_color'] == .9
                assert box['width'] >= prior_by_id[q]['width'] - .02 and box['height'] >= prior_by_id[q]['height'] - .02
                contained_ids = [w['text'] for w in page.extract_words() if re.fullmatch(r'Q[1-6]',w['text']) and box['x0'] < w['x0'] < box['x1'] and box['top']-2 < w['top'] < box['bottom']]
                assert contained_ids == ['Q'+str(q)]
            for left, right in pairs:
                l, r = by_id[left], by_id[right]
                assert all(abs(l[k]-r[k]) < .02 for k in ['width','height','top','bottom']), (stem,page_index,left,right,'container')
                # Compare table geometry, writing boxes and headings in native PDF coordinates.
                for kind in ['rules','writing','tasks']:
                    signatures = []
                    for box in [l,r]:
                        objects = page.lines if kind == 'rules' else page.curves
                        chosen = [o for o in objects if box['x0']-.02 <= o['x0'] and o['x1'] <= box['x1']+.02 and box['top']-.02 <= o['top'] and o['bottom'] <= box['bottom']+.02 and ((kind=='rules' and o['stroking_color']==.75) or (kind=='writing' and o['non_stroking_color']==.99) or (kind=='tasks' and o['non_stroking_color']==.95))]
                        if page_index == 2 and left == 5 and kind == 'rules':
                            chosen = [o for o in chosen if o['height']==0] # Distinct columns are intentionally retained.
                        if page_index == 2 and left == 5 and kind == 'tasks':
                            signatures.append(sorted((o['top'],o['bottom']) for o in chosen))
                        else:
                            signatures.append(sorted((o['x0']-box['x0'], o['top'], o['width'], o['height']) for o in chosen))
                    assert len(signatures[0]) == len(signatures[1])
                    assert all(abs(a-b)<.025 for first,second in zip(*signatures) for a,b in zip(first,second)), (stem,page_index,left,right,kind)
                geometry.append({'page':page_index+1,'questions':[left,right], 'box_mm':[round(l['width']*25.4/72,3),round(l['height']*25.4/72,3)],'aligned':True})
            # Every table has exactly three complete horizontal rules (no writing-row separators).
            table_lines = [o for o in page.lines if o['stroking_color']==.75]
            table_groups = {}
            for line in table_lines:
                if line['height']==0:
                    table_groups.setdefault((round(line['x0'],2),round(line['width'],2)),[]).append(line)
            for (x,width), horizontals in table_groups.items():
                horizontals.sort(key=lambda o:o['top'])
                assert len(horizontals)%3 == 0
                for offset in range(0,len(horizontals),3):
                    top, header, bottom = horizontals[offset:offset+3]
                    assert top['top']<header['top']<bottom['top']
                    verticals = [o for o in table_lines if o['width']==0 and x-.02<=o['x0']<=x+width+.02 and top['top']-.02<=o['top'] and o['bottom']<=bottom['top']+.02]
                    columns = sorted(set(round(o['x0'],2) for o in verticals))
                    # Rule centerlines sit half a 0.4 pt stroke inside the ends.
                    assert abs(columns[0]-x)<.22 and abs(columns[-1]-(x+width))<.22
                    for col in columns:
                        segments = sorted([o for o in verticals if abs(o['x0']-col)<.02],key=lambda o:o['top'])
                        cursor=top['top']
                        for line in segments:
                            assert line['top']-cursor < .45, (stem,'incomplete vertical rule')
                            cursor=max(cursor,line['bottom'])
                        assert bottom['top']-cursor < .45
            # Native vector containment, including all writing areas/table rules/task highlights.
            for obj in table_lines + [o for o in page.curves if o['non_stroking_color'] in [.99,.95]]:
                assert any(b['x0']-.02<=obj['x0'] and obj['x1']<=b['x1']+.02 and b['top']-.02<=obj['top'] and obj['bottom']<=b['bottom']+.02 for b in boxes), (stem,'crosses container')
            # All labels and instructions stay within their complete page-local question box.
            for word in page.extract_words():
                if word['text'] in [str(page_index+1)] or word['top'] < boxes[0]['top']:
                    continue
                # Font ascent boxes extend ~1.1 pt above the visible Q glyph.
                assert any(b['x0']-.1<=word['x0'] and word['x1']<=b['x1']+.1 and b['top']-2<=word['top'] and word['bottom']<=b['bottom']+.1 for b in boxes), (stem,'text crosses container',word)
            # Q5/Q6 page 3 column widths stay exactly as supplied, independently.
            if page_index==2:
                for q in [5,6]:
                    columns=[]
                    for p,b in [(previous,prior_by_id[q]),(page,by_id[q])]:
                        columns.append(sorted(set(round(o['x0']-b['x0'],2) for o in p.lines if o['stroking_color']==.75 and o['width']==0 and b['x0']<=o['x0']<=b['x1'] and b['top']<=o['top']<=b['bottom'])))
                    assert columns[0]==columns[1],(stem,q,'column widths')
        comparison = task / 'comparison' / ('exam-1'+suffix)
        result = subprocess.run([sys.executable,str(skill/'compare_pdf_rendering.py'),str(task/'baseline'/(stem+'.pdf')),str(candidate),str(comparison),'--dpi','150','--pages','4','--size-mm','215.9','279.4'],capture_output=True,text=True)
        assert result.returncode==1,(stem,result.stderr)
        report=json.loads((comparison/'report.json').read_text())
        assert all(p['equal'] for p in report['pages'][:2]),stem+': question pages changed'
        assert all(not p['equal'] for p in report['pages'][2:])
        render=subprocess.run([sys.executable,str(skill/'render_pdf_review.py'),str(candidate),str(task/'review'/('exam-1'+suffix)),'--dpi','150','--columns','2','--rows','2'],capture_output=True,text=True)
        assert render.returncode==0,render.stderr
        results.append({'exam':stem,'pages':4,'question_pages_pixel_identical':True,'source_diff_whitelisted':True,'content_preserved':True,'geometry':geometry,'preexisting_0.8pt_table_warnings':16})
        print(stem+': source, content, geometry, borders, pagination and preservation checks passed',flush=True)
(task/'validation-results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
