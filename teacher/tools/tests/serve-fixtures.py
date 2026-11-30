"""QA helper: isolated applications, no repository selection or student data."""
import importlib.util
import json
from pathlib import Path
import sys
import threading
from http.server import ThreadingHTTPServer

tools = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(tools / 'assessment-extraction'))
import launch
sys.path.insert(0, str(tools / 'storage_management'))
from backend.server import Server as StorageServer
spec = importlib.util.spec_from_file_location('pdf_server', tools / 'pdf_manipulation/server/server.py')
pdf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pdf)
servers = [launch.Server(0), StorageServer(0), ThreadingHTTPServer(('127.0.0.1', 0), pdf.Handler)]
for server in servers:
    threading.Thread(target=server.serve_forever, daemon=True).start()
print(json.dumps(dict(zip(['extraction', 'storage', 'pdf'], [f'http://127.0.0.1:{s.server_port}' for s in servers]))), flush=True)
try:
    sys.stdin.readline()
finally:
    for server in servers:
        server.shutdown(); server.server_close()
