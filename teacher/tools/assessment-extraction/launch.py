"""Loopback-only UI for the unchanged assessment extraction engine (Python 3.10+)."""
import argparse
import base64
import contextlib
import hmac
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
from pathlib import Path
import re
import secrets
import tempfile
import threading
from urllib.parse import urlsplit
import webbrowser
import zipfile
import extract_results as engine

APP = Path(__file__).resolve().parent
MAX_FILE = 5 * 1024 * 1024
MAX_TOTAL = 25 * 1024 * 1024
STATIC = {'/favicon.svg': ('favicon.svg', 'image/svg+xml'), '/': ('index.html', 'text/html'), '/index.html': ('index.html', 'text/html'),
          '/app.js': ('app.js', 'text/javascript'), '/style.css': ('style.css', 'text/css')}


def extract(files):
    if not isinstance(files, list) or not 1 <= len(files) <= 20:
        raise ValueError('Choose between 1 and 20 Excel exports.')
    total = 0
    names = set()
    with tempfile.TemporaryDirectory(prefix='assessment-extraction-') as tmp:
        source = Path(tmp) / 'original'
        source.mkdir()
        for item in files:
            name = item.get('name', '')
            if (not isinstance(name, str) or len(name) > 180 or
                not re.fullmatch(r'[0-9]+[A-Za-z](?:[-_ ][^/\\:\x00-\x1f]*)?\.(?:xls|xlsx)', name, re.I) or
                name.casefold() in names):
                raise ValueError('Use unique .xls/.xlsx filenames beginning with a class such as 10A or 11B.')
            names.add(name.casefold())
            try:
                data = base64.b64decode(item['data'], validate=True)
            except (KeyError, TypeError, ValueError):
                raise ValueError('Invalid file encoding.')
            total += len(data)
            if not data or len(data) > MAX_FILE or total > MAX_TOTAL:
                raise ValueError('Limit: 5 MiB per file and 25 MiB per operation.')
            if data.startswith(b'PK'):
                with zipfile.ZipFile(io.BytesIO(data)) as archive:
                    if (len(archive.infolist()) > 2000 or
                        sum(x.file_size for x in archive.infolist()) > 40 * 1024 * 1024):
                        raise ValueError('Expanded workbook exceeds 40 MiB or 2,000 entries.')
            (source / name).write_bytes(data)
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try:
                code = engine.main([str(source)])
            except (StopIteration, KeyError, IndexError) as exc:
                raise ValueError("Malformed workbook structure. Export a fresh .xlsx copy.") from exc
        outputs = sorted((Path(tmp) / 'Extracted').glob('*'))
        csvs = [p for p in outputs if p.suffix == '.csv']
        if not csvs:
            # Replace temporary filesystem paths, retaining the engine's actual explanation.
            raise ValueError(stderr.getvalue().replace(str(source), 'uploaded files').strip() or 'No files could be extracted.')
        package = io.BytesIO()
        with zipfile.ZipFile(package, 'w', zipfile.ZIP_DEFLATED) as archive:
            for output in outputs:
                archive.writestr(output.name, output.read_bytes())
        return {'partial': bool(code), 'files': [p.name for p in outputs],
                'warning': stderr.getvalue().replace(str(source), 'uploaded files').strip(),
                'archive': base64.b64encode(package.getvalue()).decode('ascii')}


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port=8766):
        super().__init__(('127.0.0.1', port), Handler)
        self.origin = f'http://127.0.0.1:{self.server_port}'
        self.token = secrets.token_urlsafe(32)
        self.slot = threading.BoundedSemaphore(1)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, value, code=200, mime='application/json'):
        body = value if isinstance(value, bytes) else json.dumps(value).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(body)

    def check_origin(self):
        if self.headers.get('Host') != urlsplit(self.server.origin).netloc:
            raise PermissionError('Use the exact 127.0.0.1 helper address.')
        if self.headers.get('Origin', self.server.origin) != self.server.origin:
            raise PermissionError('Cross-origin requests are not allowed.')
        if self.headers.get('Sec-Fetch-Site') == 'cross-site':
            raise PermissionError('Cross-site requests are not allowed.')

    def do_GET(self):
        try:
            self.check_origin()
            route = urlsplit(self.path).path
            if route in STATIC:
                file, mime = STATIC[route]
                return self.reply((APP / file).read_bytes(), mime=mime)
            if self.path == '/api/status':
                return self.reply({'token': self.server.token})
            self.reply({'error': 'Not found'}, 404)
        except PermissionError as exc:
            self.reply({'error': str(exc)}, 403)

    def do_POST(self):
        acquired = False
        try:
            self.connection.settimeout(30)
            self.check_origin()
            if (self.path != '/api/extract' or self.headers.get('Origin') != self.server.origin or
                not hmac.compare_digest(self.headers.get('X-Extraction-Token', ''), self.server.token)):
                raise PermissionError('Reconnect using the local extraction page.')
            if self.headers.get('Content-Type') != 'application/json':
                raise ValueError('JSON request required.')
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 36 * 1024 * 1024:
                raise ValueError('Request exceeds the upload limit.')
            acquired = self.server.slot.acquire(blocking=False)
            if not acquired:
                return self.reply({'error': 'Another extraction is running. Try again when it finishes.'}, 409)
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict):
                raise ValueError('Expected an upload object.')
            self.reply(extract(payload.get('files')))
        except PermissionError as exc:
            self.reply({'error': str(exc)}, 403)
        except (ValueError, OSError, zipfile.BadZipFile, AttributeError, TypeError) as exc:
            self.reply({'error': str(exc)}, 400)
        finally:
            if acquired:
                self.server.slot.release()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8766)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    with Server(args.port) as server:
        print('Assessment extraction: ' + server.origin, flush=True)
        if not args.no_browser:
            webbrowser.open(server.origin)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
