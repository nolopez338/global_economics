"""Rebuild the static dashboard and archival SQLite database; never change the XLSX."""
from pathlib import Path
from datetime import datetime, date
from zoneinfo import ZoneInfo
import hashlib
import json
import re
import sqlite3
import zipfile
import openpyxl

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / 'assets/data/survey_clean_data_extended.xlsx'
PAGE = HERE.parent / 'students_survey1.html'
DB = HERE / 'students_survey1.sqlite'
EXPECTED = {'Clean answers': 'grade', 'Answer status': 'clean_sheet_row',
            'Data dictionary': 'Column', 'Derivation config': 'Setting',
            'Derived dictionary': 'Field', 'Derived issues': 'Record key'}

def encode(v):
    if isinstance(v, (datetime, date)):
        return {'$date': v.isoformat()[:10]}
    return v

def sqlvalue(v):
    return v.isoformat() if isinstance(v, (datetime, date)) else v

def quote(s):
    return '"' + s.replace('"', '""') + '"'

def main():
    wb = openpyxl.load_workbook(SOURCE, data_only=False)
    cached = openpyxl.load_workbook(SOURCE, data_only=True)
    extracted = datetime.now(ZoneInfo('America/Bogota')).isoformat()
    missing_caches, formulas = [], []
    sheets, mapping, originals = {}, {}, {}
    for ws in wb:
        if not any(c.value is not None for row in ws for c in row):
            continue
        if ws.title not in EXPECTED:
            raise ValueError('Define table header mapping for new populated sheet: ' + ws.title)
        raw = []
        for row in ws:
            values = []
            for cell in row:
                v = cell.value
                if cell.data_type == 'f':
                    v = cached[ws.title][cell.coordinate].value
                    formulas.append([ws.title, cell.coordinate, cell.value, encode(v)])
                    if v is None:
                        missing_caches.append([ws.title, cell.coordinate, cell.value])
                values.append(v)
            raw.append(values)
        hi = next(i for i, r in enumerate(raw) if EXPECTED[ws.title] in r)
        headers = raw[hi]
        assert all(isinstance(h, str) and h for h in headers), ws.title
        assert len(headers) == len(set(headers)), ws.title
        rows = [(i+1,r) for i,r in enumerate(raw) if i > hi and any(v is not None for v in r)]
        originals[ws.title] = (headers, rows)
        mapping[ws.title] = {'table': ws.title, 'header_row': hi+1, 'columns': headers,
                             'preamble': [[encode(v) for v in r] for r in raw[:hi]], 'rows': len(rows)}
        outheaders = list(headers)
        if ws.title in ('Clean answers','Answer status','Derived issues'):
            outheaders.append('Questionnaire ID' if ws.title == 'Derived issues' else 'questionnaire_id')
        outrows = []
        for excelrow,r in rows:
            r = [encode(v) for v in r]
            if ws.title == 'Clean answers':
                r.append(f'clean-row-{excelrow}')
            elif ws.title in ('Answer status','Derived issues'):
                sourcefield = 'clean_sheet_row' if ws.title == 'Answer status' else 'Source and clean row'
                rownum = r[headers.index(sourcefield)]
                assert isinstance(rownum,int) and rownum >= 2
                r.append(f'clean-row-{rownum}')
            outrows.append(r)
        sheets[ws.title] = [outheaders, *outrows]
    assert set(EXPECTED) <= sheets.keys()
    ids = {r[-1] for r in sheets['Clean answers'][1:]}
    assert len(ids) == len(sheets['Clean answers'])-1
    for name in ('Answer status','Derived issues'):
        assert all(r[-1] in ids for r in sheets[name][1:]), name
    for r in sheets['Derived issues'][1:]:
        assert r[0] == f'Clean row {r[1]}', 'Inconsistent issue row references'
    pairs = [(r[-1],r[1]) for r in sheets['Answer status'][1:]]
    assert len(pairs) == len(set(pairs)), 'Duplicate status keys'
    payload = {'source': SOURCE.name, 'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
               'extracted_at': extracted, 'sheets': sheets, 'sheet_mapping': mapping,
               'formulas': formulas, 'missing_formula_results': missing_caches,
               'identity_note': 'No original identifiers exist in this workbook. questionnaire_id is a synthetic clean worksheet row key, not a recovered source ID.'}
    # Build anew in a temporary sibling and replace only after all checks pass.
    temp = DB.with_suffix('.sqlite.tmp')
    if temp.exists():
        temp.unlink()
    con = sqlite3.connect(temp)
    con.execute('PRAGMA foreign_keys=ON')
    con.execute('CREATE TABLE _metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
    con.execute('CREATE TABLE _sheet_mapping (sheet TEXT PRIMARY KEY, mapping_json TEXT NOT NULL)')
    con.execute('CREATE TABLE _workbook_parts (path TEXT PRIMARY KEY, content BLOB NOT NULL)')
    # Original OOXML parts retain exact types, styles, comments, dimensions, properties,
    # preambles, formula text, cached values and any future workbook metadata losslessly.
    with zipfile.ZipFile(SOURCE) as z:
        con.executemany('INSERT INTO _workbook_parts VALUES (?,?)', [(n,z.read(n)) for n in z.namelist()])
    for name, (headers, rows) in originals.items():
        columns = [quote('_excel_row')+' INTEGER NOT NULL UNIQUE'] + [quote(h) for h in headers]
        if name == 'Clean answers':
            columns += ['questionnaire_id TEXT PRIMARY KEY']
        elif name in ('Answer status','Derived issues'):
            columns += ['questionnaire_id TEXT NOT NULL REFERENCES "Clean answers"(questionnaire_id)']
        if name == 'Answer status':
            columns += ['UNIQUE(questionnaire_id, answer_column)']
        con.execute(f'CREATE TABLE {quote(name)} ({",".join(columns)})')
        records = []
        for (excelrow, r), normalized in zip(rows, sheets[name][1:]):
            records.append([excelrow, *[sqlvalue(v) for v in r], *([normalized[-1]] if name in ('Clean answers','Answer status','Derived issues') else [])])
        if records:
            con.executemany(f'INSERT INTO {quote(name)} VALUES ({",".join("?" for _ in records[0])})', records)
        con.execute('INSERT INTO _sheet_mapping VALUES (?,?)', (name,json.dumps(mapping[name],ensure_ascii=False)))
        # Compare every original value and normalized join key with the embedded output.
        dbrows = con.execute(f'SELECT * FROM {quote(name)} ORDER BY _excel_row').fetchall()
        for actual, expected in zip(dbrows, sheets[name][1:]):
            converted = [({'$date':v[:10]} if isinstance(e,dict) and '$date' in e else v) for v,e in zip(actual[1:],expected)]
            assert converted == expected, (name,actual[0])
        assert len(dbrows) == len(rows)
    for k,v in payload.items():
        if k != 'sheets':
            con.execute('INSERT INTO _metadata VALUES (?,?)',(k,json.dumps(v,ensure_ascii=False)))
    assert con.execute('PRAGMA integrity_check').fetchone()[0] == 'ok'
    assert not con.execute('PRAGMA foreign_key_check').fetchall()
    con.commit()
    con.close()
    html = (ROOT/'teacher/tools/survey/index.html').read_text(encoding='utf-8')
    # Resolve each local resource/navigation URL relative to its original directory.
    import os
    def relocate(m):
        url=m[2]
        if re.match(r'\w+:|#|/',url):
            return m[0]
        target=(ROOT/'teacher/tools/survey'/url).resolve()
        return m[1] + Path(os.path.relpath(target,PAGE.parent)).as_posix() + m[3]
    html=re.sub(r'((?:href|src)=")([^"]+)(")',relocate,html)
    html=re.sub(r'\s*<script src="[^"]*xlsx.full.min.js" defer></script>','',html)
    html=html.replace('Survey Explorer · Teacher dashboard','Survey Explorer · Student survey 1')
    html=re.sub(r'<label for="workbook-file">.*?</label><input id="workbook-file"[^>]*>','<strong>Embedded workbook snapshot</strong>',html)
    html=html.replace('Source: survey_data_extended.xlsx','Source: '+SOURCE.name).replace('Loading workbook…','Loading embedded survey…')
    html=html.replace('All workbook processing happens locally.','The complete dataset is embedded in this page.')
    html=re.sub(r'<p>Height in this source.*?</p>','<p id="height-benchmark"></p>',html)
    html=html.replace('Related audit &amp; issue evidence','Related issue evidence')
    html=html.replace('Related audit & issue evidence','Related issue evidence')
    html=html.replace('Identity audit entries are excluded.','No Audit worksheet is present in this source.')
    html=html.replace('Workbook text is rendered as text, and uploaded files stay in this browser. No workbook contents are sent to external services.', 'Workbook text is rendered as text. This page loads its embedded dataset automatically, including on file://, without fetching a workbook or querying SQLite. This workbook contains no names or student IDs. The original identity control remains off by default; hiding fields in the interface does not remove them from the static page source.')
    html=re.sub(r'<p>Parser: locally bundled.*?</p>','<p>Source: six populated worksheets from '+SOURCE.name+'. Questionnaire keys are synthetic clean-row-N keys from the recorded clean worksheet row numbers; they do not recover original questionnaire IDs. Supplementary records never increase respondent counts. No Audit records are fabricated. The database archives all original workbook parts and worksheet/column mappings. The workbook’s stored derivations are snapshots; no ages are recalculated. Charts use the shared SurveyCore statistical logic and accessible inline SVG with equivalent tables.</p>',html)
    html=html.replace('including a completed age of 0 and inconsistent first-phone age','where recorded in the source')
    safe=json.dumps(payload,ensure_ascii=False,separators=(',',':'),allow_nan=False)
    for char,escape in [('&','\\u0026'),('<','\\u003c'),('>','\\u003e'),('\u2028','\\u2028'),('\u2029','\\u2029')]:
        safe=safe.replace(char,escape)
    html=html.replace('</body>','<script id="survey-dataset" type="application/json">'+safe+'</script>\n</body>')
    assert json.loads(re.search(r'<script id="survey-dataset" type="application/json">(.*?)</script>',html,re.S)[1]) == payload
    PAGE.write_text(html,encoding='utf-8')
    temp.replace(DB)
    report={'extracted_at':extracted,'respondents':len(ids),'sheet_rows':{k:v['rows'] for k,v in mapping.items()},
            'formula_cells':len(formulas),'missing_formula_results':missing_caches,'integrity':'ok',
            'foreign_keys':'ok','all_embedded_values_match_database':True,'source_sha256':payload['source_sha256']}
    cleanheaders, cleanrows = originals['Clean answers']
    report['unique_full_answer_rows'] = len({json.dumps([encode(v) for v in r],sort_keys=True) for _,r in cleanrows})
    report['original_field_count'] = len(cleanheaders)
    report['answer_status_join_coverage'] = len({r[-1] for r in sheets['Answer status'][1:]})
    report['source_missingness'] = {f:sum(r[cleanheaders.index(f)] is None for _,r in cleanrows)
                                    for f in ['q05_sleep_hours','q11_height_cm','q09_math_enjoyment']}
    report['reference_date'] = next(encode(r[1]) for _,r in originals['Derivation config'][1] if r[0]=='Survey reference date')
    (HERE/'students_survey1-validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))
    if missing_caches:
        print('WARNING: Missing cached formula results are preserved as null; see report.')

if __name__ == '__main__':
    main()
