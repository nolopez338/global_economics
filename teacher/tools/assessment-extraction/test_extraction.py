"""Synthetic fixtures only: python -B teacher/tools/assessment-extraction/test_extraction.py."""
import base64
import csv
import importlib.util
import io
import json
from pathlib import Path
import sys
import threading
import unittest
import urllib.error
import urllib.request
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import launch


def fixture(name='10A-results.xls', content=None):
    content = content or ('<html><table><tr><th>Student Name</th>' +
                          ''.join(f'<th>C{i}</th>' for i in range(1, 11)) +
                          '</tr><tr><td>Synthetic Learner</td>' +
                          '<td>Yes</td><td>No</td>' + '<td></td>' * 8 + '</tr></table></html>')
    return {'name': name, 'data': base64.b64encode(content.encode()).decode()}


class ExtractionTests(unittest.TestCase):
    def test_engine_outputs_and_compatibility(self):
        result = launch.extract([fixture()])
        self.assertFalse(result['partial'])
        with zipfile.ZipFile(io.BytesIO(base64.b64decode(result['archive']))) as archive:
            rows = list(csv.DictReader(io.StringIO(archive.read('Unified_Extracted.csv').decode('utf-8-sig'))))
            self.assertEqual(len(rows), 1)
            row = rows[0]
            self.assertEqual((row['Grade'], row['Group'], row['C1'], row['C2'], row['C3']), ('10', 'A', 'Yes', 'No', ''))
            self.assertEqual((row['Total Periodo'], row['% Periodo']), ('1', '50%'))
            self.assertEqual(json.loads(archive.read('csv-manifest.json'))['files'], ['10A-results.csv', 'Unified_Extracted.csv'])
        import runpy
        old = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'extract_results.py'))
        self.assertEqual(old['OUTPUT_COLUMNS'], launch.engine.OUTPUT_COLUMNS)
        self.assertEqual(old['_attainment']('sí'), 'Yes')

    def test_partial_failures_are_reported(self):
        result = launch.extract([fixture(), fixture('11B.xls', '<html>invalid</html>')])
        self.assertTrue(result['partial'])
        self.assertIn('11B.xls', result['warning'])

    def test_repeated_criteria_keep_attained_observation(self):
        rows = [[launch.engine.Cell(v) for v in row] for row in [
            ['Student Name', 'C1', 'C2'], ['Synthetic Learner', 'No', 'No'], ['', 'Yes', '']]]
        result = launch.engine.extract_students(rows)
        self.assertEqual((result[0]['C1'], result[0]['C2']), ('Yes', 'No'))

    def test_bounded_inputs(self):
        for files in [[], [fixture()] * 21, [fixture('../10A.xls')], [fixture('unclassified.xls')],
                      [fixture(), fixture()], [{'name':'10A.xls', 'data':'!'}]]:
            with self.subTest(files=len(files)):
                with self.assertRaises(ValueError):
                    launch.extract(files)

    def test_xlsx_engine(self):
        package = io.BytesIO()
        with zipfile.ZipFile(package, 'w') as archive:
            archive.writestr('xl/workbook.xml', '<workbook xmlns="urn:workbook" xmlns:r="urn:r"><sheets><sheet name="Results" r:id="r1"/></sheets></workbook>')
            archive.writestr('xl/_rels/workbook.xml.rels', '<Relationships><Relationship Id="r1" Target="worksheets/sheet1.xml"/></Relationships>')
            archive.writestr('xl/worksheets/sheet1.xml', '<worksheet xmlns="urn:sheet"><sheetData>' +
                '<row><c r="A1" t="inlineStr"><is><t>Student Name</t></is></c><c r="B1" t="inlineStr"><is><t>C1</t></is></c><c r="C1" t="inlineStr"><is><t>C2</t></is></c></row>' +
                '<row><c r="A2" t="inlineStr"><is><t>Synthetic Learner</t></is></c><c r="B2" t="inlineStr"><is><t>Yes</t></is></c></row></sheetData></worksheet>')
        result = launch.extract([{'name':'11B.xlsx', 'data':base64.b64encode(package.getvalue()).decode()}])
        self.assertFalse(result['partial'])
        self.assertIn('11B.csv', result['files'])

    def test_http_security_and_navigation(self):
        server = launch.Server(0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(server.origin + '/?return=http%3A%2F%2F127.0.0.1%3A8000%2Fteacher%2Ftools%2Findex.html') as r:
                self.assertIn(b'data-tools-link', r.read())
            for route in ['/../extract_results.py', '/api/status?token=bad']:
                with self.assertRaises(urllib.error.HTTPError): urllib.request.urlopen(server.origin + route)
            for origin, token in [('https://untrusted.example', server.token), (server.origin, 'bad')]:
                request = urllib.request.Request(server.origin + '/api/extract', b'{}',
                    headers={'Origin':origin, 'X-Extraction-Token':token, 'Content-Type':'application/json'})
                with self.assertRaises(urllib.error.HTTPError) as error: urllib.request.urlopen(request)
                self.assertEqual(error.exception.code, 403)
            request = urllib.request.Request(server.origin + '/api/extract', json.dumps({'files':[fixture()]}).encode(),
                headers={'Origin':server.origin, 'X-Extraction-Token':server.token, 'Content-Type':'application/json'})
            with urllib.request.urlopen(request) as r: self.assertFalse(json.load(r)['partial'])
        finally:
            server.shutdown(); server.server_close(); thread.join()


if __name__ == '__main__':
    unittest.main()
