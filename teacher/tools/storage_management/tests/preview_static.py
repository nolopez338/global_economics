"""Optional hosted-mode QA fixture: allowlisted static files, no helper APIs."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from backend.server import STATIC
from backend.filesystem import APP


class StaticOnly(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        self.send_error(404, 'Static host: no Python API')

    def do_GET(self):
        if self.path not in STATIC:
            return self.send_error(404)
        name, mime = STATIC[self.path]
        data = (APP/name).read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8766), StaticOnly) as server:
        print('Static-only QA: http://127.0.0.1:8766/', flush=True)
        server.serve_forever()
