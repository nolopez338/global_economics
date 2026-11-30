"""Loopback-only static allowlist and authenticated JSON API."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hmac
import json
from pathlib import Path
import secrets
from urllib.parse import urlsplit, parse_qs
from .filesystem import APP
from .service import Service
from . import reports

STATIC = {'/assets/navigation.js': ('assets/navigation.js', 'text/javascript; charset=utf-8'), '/': ('index.html', 'text/html; charset=utf-8'), '/index.html': ('index.html', 'text/html; charset=utf-8'),
          '/assets/app.js': ('assets/app.js', 'text/javascript; charset=utf-8'),
          '/assets/style.css': ('assets/style.css', 'text/css; charset=utf-8')}


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port=0, allowed_origins=()):
        super().__init__(('127.0.0.1', port), Handler)
        self.token = secrets.token_urlsafe(32)
        self.local_origin = f'http://127.0.0.1:{self.server_port}'
        self.allowed_origins = {self.local_origin}
        for origin in allowed_origins:
            u = urlsplit(origin)
            if u.scheme != 'https' or not u.netloc or u.path or u.query or u.fragment or u.username:
                raise ValueError('Allowed hosted origins must be exact HTTPS origins, without path or credentials')
            self.allowed_origins.add(origin)
        self.service = Service()


class Handler(BaseHTTPRequestHandler):
    server_version = 'RepositoryStorage/1'

    def log_message(self, *args):
        pass  # No repository names, paths, tokens, or query strings in access logs.

    def _host(self):
        if self.headers.get('Host') != urlsplit(self.server.local_origin).netloc:
            raise PermissionError('Invalid Host; use the exact 127.0.0.1 helper address')

    def _origin(self):
        origin = self.headers.get('Origin')
        if origin and origin not in self.server.allowed_origins:
            raise PermissionError('Origin not explicitly allowed')
        if self.headers.get('Sec-Fetch-Site') == 'cross-site' and not origin:
            raise PermissionError('Cross-site request needs an allowed Origin')
        return origin

    def _auth(self):
        self._host()
        self._origin()
        if not hmac.compare_digest(self.headers.get('X-Storage-Token', ''), self.server.token):
            raise PermissionError('Authentication failed; reconnect to the helper')

    def send(self, value, code=200, mime='application/json; charset=utf-8'):
        data = value if isinstance(value, bytes) else reports.encoded(value)
        self.send_response(code)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self' http://127.0.0.1:*; img-src 'self' data:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        origin = self.headers.get('Origin')
        if origin in self.server.allowed_origins:
            self.send_header('Access-Control-Allow-Origin', origin)
            self.send_header('Vary', 'Origin')
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_OPTIONS(self):
        try:
            self._host()
            origin = self._origin()
            if not origin:
                raise PermissionError('Origin required')
            self.send_response(204)
            self.send_header('Access-Control-Allow-Origin', origin)
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-Storage-Token, X-Storage-Session')
            # Browser support varies; the local-app fallback is always available.
            self.send_header('Access-Control-Allow-Private-Network', 'true')
            self.send_header('Vary', 'Origin')
            self.end_headers()
        except PermissionError as exc:
            self.send(dict(error=str(exc)), 403)

    def do_GET(self):
        self.dispatch('GET')

    def do_POST(self):
        self.dispatch('POST')

    def dispatch(self, method):
        try:
            self._host()
            self._origin()
            url = urlsplit(self.path)
            if url.query and any(k.lower() in ('token', 'auth', 'key') for k in parse_qs(url.query)):
                raise PermissionError('Authentication secrets must never be placed in URLs')
            if method == 'GET' and url.path in STATIC and (not url.query or (url.path in ('/', '/index.html') and set(parse_qs(url.query)) <= {'return'})):
                name, mime = STATIC[url.path]
                return self.send((APP/name).read_bytes(), mime=mime)
            if url.path == '/api/bootstrap' and method == 'POST':
                if self.headers.get('Origin') != self.server.local_origin or self.headers.get('Sec-Fetch-Site') != 'same-origin':
                    raise PermissionError('Bootstrap is available only to this helper’s own local page')
                return self.send(dict(token=self.server.token, origin=self.server.local_origin))
            if not url.path.startswith('/api/'):
                return self.send(dict(error='Static file not exposed'), 404)
            self._auth()
            payload = {}
            if method == 'POST':
                if self.headers.get('Content-Type', '').split(';')[0] != 'application/json':
                    raise ValueError('JSON Content-Type required')
                size = int(self.headers.get('Content-Length', '0'))
                limit = 256*1024*1024 if url.path == '/api/import' else 8*1024*1024
                if size < 0 or size > limit:
                    raise ValueError(f'Request exceeds {limit//(1024*1024)} MiB limit')
                payload = json.loads(self.rfile.read(size) or b'{}')
                if not isinstance(payload, dict):
                    raise ValueError('JSON object required')
            service = self.server.service
            route = url.path[5:]
            query = {k: v[0] for k, v in parse_qs(url.query).items()}
            with service.lock:
                if route == 'info' and method == 'GET':
                    return self.send(dict(version=1, connected=True, session=service.session_info() if service.session else None))
                if route == 'select' and method == 'POST':
                    return self.send(service.select(payload.get('path')))
                if route == 'pick' and method == 'POST':
                    # Picking is a separate explicit action; no browser-handle path is inferred.
                    try:
                        import tkinter
                        from tkinter import filedialog
                        tk = tkinter.Tk()
                        tk.withdraw()
                        tk.attributes('-topmost', True)
                        try:
                            selected = filedialog.askdirectory(title='Select the repository this local helper will operate on', parent=tk)
                        finally:
                            tk.destroy()
                    except Exception as exc:
                        raise ValueError('Native picker unavailable; enter an absolute path instead: '+str(exc))
                    if not selected:
                        return self.send(dict(cancelled=True))
                    return self.send(service.select(selected))
                session = service.require(self.headers.get('X-Storage-Session'))
                if route == 'disconnect' and method == 'POST':
                    service.disconnect()
                    return self.send(dict(disconnected=True))
                if route == 'write' and method == 'POST':
                    if payload.get('repository') != str(session['root']):
                        raise ValueError('Explicit selected repository confirmation required')
                    session['write'] = payload.get('authorize') is True
                    service.plans.clear()
                    return self.send(service.session_info())
                if route in ('scan', 'history', 'duplicates', 'plan', 'delete') and method == 'POST':
                    return self.send(service.start(route, session['id'], payload), 202)
                if route == 'job' and method == 'GET':
                    return self.send(service.job_info(query['id']))
                if route == 'cancel' and method == 'POST':
                    service.jobs[payload['id']]['cancel'].set()
                    return self.send(dict(cancelling=True))
                if route == 'summary' and method == 'GET':
                    return self.send(service.summary())
                if route == 'files' and method == 'GET':
                    return self.send(self.file_page(service, query))
                if route == 'detail' and method == 'GET':
                    return self.send(service.details(session, query['path']))
                if route == 'override' and method == 'POST':
                    return self.send(service.override(payload['path'], payload['classification'], payload['reason']))
                if route == 'rankings' and method == 'GET':
                    service.summary()
                    return self.send(dict(directories=service.report['directories'][:100], extensions=service.report['extensions'],
                                          largest=sorted(service.report['files'], key=lambda f: f['size'], reverse=True)[:50]))
                if route == 'export' and method == 'GET':
                    service.summary()
                    data, mime = reports.export(service.report, query.get('format', 'json'))
                    return self.send(data, mime=mime)
                if route == 'import' and method == 'POST':
                    snapshot = reports.import_snapshot(payload.get('snapshot'))
                    service.prior = snapshot
                    return self.send(dict(imported=True, timestamp=snapshot.get('timestamp'), stale=True,
                                          comparison=reports.compare(snapshot, service.report) if service.report else None))
                if route == 'compare' and method == 'GET':
                    if not service.prior or not service.report:
                        raise ValueError('Import a snapshot or run a second scan first')
                    return self.send(reports.compare(service.prior, service.report))
            return self.send(dict(error='Unknown API endpoint or method'), 404)
        except PermissionError as exc:
            self.send(dict(error=str(exc)), 403)
        except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
            self.send(dict(error=str(exc)), 400)
        except Exception as exc:
            self.send(dict(error=f'{type(exc).__name__}: {exc}'), 500)

    @staticmethod
    def file_page(service, query):
        service.summary()
        files = service.report['files']
        search = query.get('search', '').casefold()
        directory = query.get('directory', '').strip('/')
        prefix = directory+'/' if directory else ''
        filtered = []
        for f in files:
            code = f['git_status']
            status = ('ignored' if code == '!!' else 'untracked' if code == '??' else 'tracked' if f['tracked'] else 'unknown')
            if search not in f['path'].casefold() or not f['path'].startswith(prefix):
                continue
            if query.get('classification') and f['classification'] != query['classification']:
                continue
            if query.get('category') and f['category'] != query['category']:
                continue
            if query.get('status') and query['status'] not in (status, 'hidden' if f['hidden'] else '', 'staged' if f['staged'] else '', 'unstaged' if f['unstaged'] else ''):
                continue
            if f['size'] < int(query.get('min', 0) or 0) or f['size'] > int(query.get('max', 2**63) or 2**63):
                continue
            filtered.append(f)
        key = query.get('sort', 'size')
        if key not in ('size', 'path', 'classification', 'git_status'):
            raise ValueError('Unsupported sort column')
        filtered.sort(key=lambda f: f[key], reverse=query.get('descending', 'true') == 'true')
        offset, limit = max(0, int(query.get('offset', 0))), min(250, max(1, int(query.get('limit', 100))))
        children = {}
        for f in filtered:
            tail = f['path'][len(prefix):]
            head, sep, _ = tail.partition('/')
            name = prefix+head
            node = children.setdefault(name, dict(path=name, directory=bool(sep), size=0, files=0))
            node['size'] += f['size']
            node['files'] += 1
        # Only a bounded page of records and immediate tree nodes reaches the UI.
        lean = [{k: f.get(k) for k in ('path', 'size', 'allocated', 'classification', 'category', 'git_status', 'protected', 'placeholder', 'tracked')} for f in filtered[offset:offset+limit]]
        nodes = sorted(children.values(), key=lambda n: n['size'], reverse=True)
        return dict(files=lean, total=len(filtered), bytes=sum(f['size'] for f in filtered), offset=offset,
                    nodes=nodes[:100], node_count=len(nodes), omitted_node_bytes=sum(n['size'] for n in nodes[100:]),
                    categories=sorted({f['category'] for f in files}), scan=service.report['id'])
