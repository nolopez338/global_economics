import importlib.util, unittest, io, zipfile, sys, threading, urllib.request, urllib.error, json
from unittest.mock import patch
from pathlib import Path
spec=importlib.util.spec_from_file_location('toolkit_server',Path(__file__).resolve().parents[1]/'server/server.py')
server=importlib.util.module_from_spec(spec);spec.loader.exec_module(server)
class Validation(unittest.TestCase):
    def archive(self,files):
        b=io.BytesIO()
        with zipfile.ZipFile(b,'w') as z:
            for n,data in files.items():z.writestr(n,data)
        return b.getvalue()
    def test_office_formats(self):
        for kind,(ext,member) in server.TOOLS.items():
            if not member:continue
            b=self.archive({'[Content_Types].xml':'<Types/>',member:'<document/>'})
            self.assertEqual(server.validate(b,kind),ext)
            with self.assertRaises(ValueError):server.validate(b,'excel' if kind!='excel' else 'word')
    def test_corrupt(self):
        with self.assertRaises(ValueError):server.validate(b'PKinvalid','word')
    def test_macros(self):
        with self.assertRaises(ValueError):server.validate(self.archive({'[Content_Types].xml':'x','word/document.xml':'x','word/vbaProject.bin':'x'}),'word')
    def test_html(self):
        self.assertEqual(server.validate(b'<!doctype html><html><body>Lesson</body></html>','html'),'html')
        with self.assertRaises(ValueError):server.validate(b'just text','html')
    def test_no_shell(self):
        source=Path(server.__file__).read_text()
        self.assertNotIn('shell=True',source)
        for flag in ['--network','--read-only','--cap-drop','--memory','--pids-limit','--security-opt']:
            self.assertIn(flag,source)
    def test_http_absence_and_cross_origin(self):
        http=server.http.server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
        thread=threading.Thread(target=http.serve_forever,daemon=True);thread.start()
        base=f'http://127.0.0.1:{http.server_port}'
        try:
            with patch.object(server,'engine_ready',return_value=False):
                with urllib.request.urlopen(base+'/api/capabilities') as r:
                    self.assertEqual(json.load(r)['tools'],[])
                with urllib.request.urlopen(base+'/index.html') as r:
                    self.assertIn(b'PDF Toolkit',r.read())
                for asset, mime in [('/vendor/pdfjs-dist/build/pdf.mjs', 'text/javascript'),
                                    ('/vendor/pdfjs-dist/wasm/qcms_bg.wasm', 'application/wasm')]:
                    with urllib.request.urlopen(base+asset) as r:
                        self.assertEqual(r.headers.get_content_type(), mime)
                request=urllib.request.Request(base+'/api/convert/word',data=b'PKbad',headers={'X-Toolkit-Request':'1','Origin':'https://untrusted.example'})
                with self.assertRaises(urllib.error.HTTPError) as err:urllib.request.urlopen(request)
                self.assertEqual(err.exception.code,403)
                request=urllib.request.Request(base+'/api/convert/word',data=b'PKbad',headers={'X-Toolkit-Request':'1','Origin':base})
                with self.assertRaises(urllib.error.HTTPError) as err:urllib.request.urlopen(request)
                self.assertEqual(err.exception.code,503)
        finally:http.shutdown();http.server_close();thread.join()
if __name__=='__main__':unittest.main()
