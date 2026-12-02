"""Document-specific evidence for C4's 8 mass and 26 definition listings."""
from pathlib import Path
import sys, re, json
import pdfplumber

pdf = Path(sys.argv[1])
out = Path(sys.argv[2])
report = {'pdf':str(pdf),'mass_listings':[],'definition_listings':[],
          'expectation_sign_groups':[],'errors':[]}

with pdfplumber.open(pdf) as doc:
    # Locate the unchanged activity headings after any concurrent map insertions.
    raw_pages = [''.join(c['text'] for c in p.chars) for p in doc.pages]
    mass_numbers = [i+1 for i,s in enumerate(raw_pages) if
                    'Developthemassesbeforeconstructingthedistributions.' in s]
    assert len(mass_numbers)==8, mass_numbers
    mass_pages = dict(zip(mass_numbers,[5,4,5,5,5,4,6,5]))
    definition_starts = [i+1 for i,s in enumerate(raw_pages) if
                         'Generaldistributionsforvaryingthetrialprobability.' in s]
    assert len(definition_starts)==8,definition_starts
    definition_pages = [p+offset for p in definition_starts for offset in (0,1)]
    expectation_starts = [i+1 for i,s in enumerate(raw_pages) if
                         '2.Expectationformulasandsignintervals.' in s]
    assert len(expectation_starts)==8,expectation_starts
    report['pages']=len(doc.pages)
    for number, count in mass_pages.items():
        rows = []
        last = next(i+1 for i in range(number-1,len(doc.pages)) if
                    'Exactnormalization' in raw_pages[i])
        for current in range(number,last+1):
            page = doc.pages[current-1]
            raw = raw_pages[current-1]
            charmap = [c for c in page.chars for _ in c['text']]
            end = charmap[raw.index('Exactnormalization')]['top'] if current==last else page.height
            for i,c in enumerate(page.chars[:-1]):
                if c['text'] != 'q' or not page.chars[i+1]['text'].isdigit() or c['top'] >= end:
                    continue
                signs = sorted((a for a in page.chars if a['text']=='=' and
                                a['x0']>c['x1'] and abs(a['top']-c['top'])<.5),key=lambda a:a['x0'])
                rows.append([a['x0'] for a in signs])
        assert len(rows) == 2*count, (number,len(rows))
        assert all(len(r)==3 for r in rows), (number, rows)
        primary = max(r[0] for r in rows)-min(r[0] for r in rows)
        local = max(abs(a-b) for top,bottom in zip(rows[::2],rows[1::2]) for a,b in zip(top,bottom))
        report['mass_listings'].append(dict(page=number,end_page=last,rows=len(rows),
            first_equality_x_pt=rows[0][0],first_equality_spread_pt=primary,
            max_paired_stage_spread_pt=local))
        if max(primary,local)>.03:
            report['errors'].append(f'Mass listing on page {number}: structural {primary}, paired {local}')
    for number in definition_pages:
        page = doc.pages[number-1]
        raw = raw_pages[number-1]
        charmap = [c for c in page.chars for _ in c['text']]
        groups = {}
        for m in re.finditer(r'(?:S(?P<s>X|Y[123])|m(?P<m>X|Y[123])\([xy]\)|F(?P<f>X|Y[123])\(t\))=',raw):
            variable = next(v for v in m.groupdict().values() if v)
            if m.groupdict()['f'] == 'X': continue # the second, horizontal definition
            groups.setdefault(variable,[]).append((m.group(),charmap[m.end()-1]['x0']))
        for variable, entries in groups.items():
            assert len(entries)==(2 if variable=='X' else 3),(number, variable, entries)
            spread = max(x for _,x in entries)-min(x for _,x in entries)
            report['definition_listings'].append(dict(page=number,variable=variable,
                equality_x_pt=[x for _,x in entries],spread_pt=spread))
            if spread>.03: report['errors'].append(f'Definition {variable} page {number}: {spread}')
    for number in expectation_starts:
        last = next(i+1 for i in range(number-1,len(doc.pages)) if
                    '3.Individualgraphsandchecks.' in raw_pages[i])
        groups = {}
        for current in range(number,last+1):
            page = doc.pages[current-1]
            raw = raw_pages[current-1]
            charmap = [c for c in page.chars for _ in c['text']]
            if current==last: raw=raw[:raw.index('3.Individualgraphsandchecks.')]
            for m in re.finditer(r'E\[Y(?P<plan>[123])\][=<>]0(?P<relation>\u21d0\u21d2)',raw):
                groups.setdefault(m['plan'],[]).append((current,charmap[m.start('relation')]['x0']))
        for plan, entries in groups.items():
            positions=[x for _,x in entries]
            assert len(positions)==3,(number,plan,positions)
            spread = max(positions)-min(positions)
            report['expectation_sign_groups'].append(dict(page=entries[0][0],plan=plan,
                iff_x_pt=positions,spread_pt=spread))
            if spread>.03: report['errors'].append(f'Expectation plan {plan} page {number}: {spread}')
assert len(report['definition_listings'])==26
assert len(report['expectation_sign_groups'])==18
out.write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'mass_listings':len(report['mass_listings']),
                  'definition_listings':len(report['definition_listings']),
                  'expectation_sign_groups':len(report['expectation_sign_groups']),
                  'max_primary_spread_pt':max(r['first_equality_spread_pt'] for r in report['mass_listings']),
                  'errors':report['errors']},indent=2))
raise SystemExit(bool(report['errors']))
