"""Optional localhost static server + isolated LibreOffice jobs. Python 3.11+."""
import http.server, json, os, shutil, subprocess, tempfile, threading, uuid, zipfile, io
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parents[1]
IMAGE = 'teacher-pdf-libreoffice:1'
LIMIT = 50 * 1024 * 1024
SLOTS = threading.BoundedSemaphore(1)
TOOLS = {'word': ('docx', 'word/document.xml'), 'powerpoint': ('pptx', 'ppt/presentation.xml'), 'excel': ('xlsx', 'xl/workbook.xml'), 'html': ('html', None)}
def engine_ready():
    try:
        return shutil.which('docker') is not None and subprocess.run(['docker','image','inspect',IMAGE],capture_output=True,timeout=3).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False
def validate(data, kind):
    ext, member = TOOLS[kind]
    if member:
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                entries=z.infolist()
                if len(entries)>5000 or sum(x.file_size for x in entries)>100*1024*1024:
                    raise ValueError('Expanded Office document exceeds the 100 MB / 5000 entry limit.')
                if member not in z.namelist() or '[Content_Types].xml' not in z.namelist():
                    raise ValueError('The document does not match the selected Office format.')
                if any('vbaproject' in x.filename.lower() or x.flag_bits & 1 for x in entries):
                    raise ValueError('Encrypted or macro-enabled documents are not supported.')
                z.read(member)  # Check CRC and actual decompression before handing to the engine.
        except zipfile.BadZipFile:
            raise ValueError('Corrupt Office archive. Export a fresh DOCX, PPTX, or XLSX copy.')
    elif b'<html' not in data[:4096].lower() and b'<!doctype html' not in data[:4096].lower():
        raise ValueError('Provide a complete, self-contained HTML document.')
    return ext
class Handler(http.server.SimpleHTTPRequestHandler):
    # Windows may register .mjs as text/plain; modules and PDF workers require JS MIME.
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript", ".wasm": "application/wasm"}
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Cache-Control','no-store')
        super().end_headers()
    def reply(self,code,data):
        b=json.dumps(data).encode();self.send_response(code);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=='/api/capabilities': return self.reply(200,{'tools':list(TOOLS) if engine_ready() else [],'engine':'Isolated LibreOffice','profile':None})
        target=(ROOT / urlparse(self.path).path.lstrip('/')).resolve()
        if not target.is_relative_to(ROOT): return self.reply(403,{'error':'Forbidden path.'})
        return super().do_GET()
    def do_POST(self):
        self.connection.settimeout(20)
        origin=self.headers.get('Origin')
        expected=f'http://{self.headers.get("Host", "")}'
        if self.headers.get('Host') not in {f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'} or (origin and origin!=expected) or self.headers.get('X-Toolkit-Request')!='1':
            return self.reply(403,{'error':'Use this local server directly. Cross-origin uploads are disabled.'})
        kind=self.path.removeprefix('/api/convert/')
        if not self.path.startswith('/api/convert/') or kind not in TOOLS: return self.reply(404,{'error':'Unsupported conversion.'})
        try: length=int(self.headers.get('Content-Length','0'))
        except ValueError: length=0
        if not 0<length<=LIMIT: return self.reply(413,{'error':'Choose one file under 50 MB.'})
        if not engine_ready(): return self.reply(503,{'error':'Build and start the optional Docker engine; see README.'})
        if not SLOTS.acquire(blocking=False): return self.reply(429,{'error':'The local engine is busy. Try again after the current job.'})
        name='teacher-pdf-'+uuid.uuid4().hex
        try:
            data=self.rfile.read(length)
            if len(data)!=length: raise ValueError('Incomplete upload. Try again.')
            ext=validate(data,kind)
            # This temporary directory and every generated artifact stay inside the toolkit.
            jobs=ROOT/'server'/'jobs';jobs.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=jobs,prefix='job-') as tmp:
                job=Path(tmp);(job/'in').mkdir();(job/'out').mkdir();os.chmod(job/'out',0o777);(job/'in'/('input.'+ext)).write_bytes(data)
                cmd=['docker','run','--rm','--name',name,'--network','none','--read-only','--cap-drop','ALL','--security-opt','no-new-privileges','--memory','768m','--cpus','1','--pids-limit','96','--tmpfs','/tmp:rw,nosuid,size=256m','--mount',f'type=bind,source={job / "in"},target=/input,readonly','--mount',f'type=bind,source={job / "out"},target=/output',IMAGE,'libreoffice','-env:UserInstallation=file:///tmp/lo-profile','--headless','--convert-to','pdf','--outdir','/output','/input/input.'+ext]
                try:
                    proc=subprocess.run(cmd,capture_output=True,timeout=90)
                finally:
                    # Stop the container before TemporaryDirectory removes its mounted files.
                    subprocess.run(['docker','rm','-f',name],capture_output=True,timeout=15)
                output=job/'out'/'input.pdf'
                if proc.returncode or not output.exists(): raise ValueError('LibreOffice could not convert this file. Check the document and try a simpler copy.')
                if output.stat().st_size>100*1024*1024: raise ValueError('Output exceeds 100 MB. Use a smaller source document.')
                pdf=output.read_bytes()
                if not pdf.startswith(b'%PDF-'): raise ValueError('The engine returned an invalid output.')
                self.send_response(200);self.send_header('Content-Type','application/pdf');self.send_header('Content-Length',str(len(pdf)));self.end_headers();self.wfile.write(pdf)
        except subprocess.TimeoutExpired:
            subprocess.run(['docker','rm','-f',name],capture_output=True,timeout=15)
            self.reply(422,{'error':'Conversion timed out after 90 seconds. Use a smaller document.'})
        except (ValueError,OSError) as e: self.reply(422,{'error':str(e)})
        finally:
            try: subprocess.run(['docker','rm','-f',name],capture_output=True,timeout=15)
            except (OSError,subprocess.TimeoutExpired): pass
            SLOTS.release()
if __name__=='__main__':
    print('PDF Toolkit: http://127.0.0.1:8765 (localhost only)')
    http.server.ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
