from pathlib import Path
from urllib.parse import urlsplit, unquote
from collections import Counter
import json
import re
import sys
from urllib.request import urlopen
from urllib.error import URLError, HTTPError
from concurrent.futures import ThreadPoolExecutor
from pypdf import PdfReader

root = Path(__file__).resolve().parents[2]
output = Path(__file__).resolve().parent
page = root / 'seminars/src/G10_T2.html'
source = page.read_text(encoding='utf-8')
ids = re.findall(r'\bid="([^"]+)"', source)
assert all(n == 1 for n in Counter(ids).values()), 'Duplicate IDs'
assert ids.count('actividad-c1-c2') == 1
local = []
external = []
for tag in re.findall(r'<[^>]+>', source):
    e = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
    for attr in ('aria-controls', 'aria-labelledby'):
        if e.get(attr):
            assert all(x in ids for x in e[attr].split()), (attr, e[attr])
    for attr in ('href', 'src'):
        if not e.get(attr):
            continue
        u = urlsplit(e[attr])
        if u.scheme or u.netloc:
            external.append(e[attr])
            continue
        target = (page.parent / unquote(u.path)).resolve() if u.path else page
        assert target.exists(), (e[attr], target)
        if u.fragment and target.suffix == '.html':
            assert unquote(u.fragment) in re.findall(r'\bid="([^"]+)"', target.read_text(encoding='utf-8')), e[attr]
        local.append({'url': e[attr], 'path': str(target)})

pdf = output / 'build/C1C2-Activity.pdf'
r = PdfReader(pdf)
uris = sorted(set(str(a.get_object()['/A']['/URI']) for p in r.pages for a in p.get('/Annots', []) if a.get_object().get('/A', {}).get('/URI')))
base = 'https://nolopez338.github.io/global_economics/'
for url in uris:
    assert url.startswith(base), url
    u = urlsplit(url)
    target = root / unquote(u.path.removeprefix('/global_economics/'))
    assert target.exists(), url
    if u.fragment:
        assert u.fragment in re.findall(r'\bid="([^"]+)"', target.read_text(encoding='utf-8')), url
    external.append(url)
# Check every page resource against the documented production origin, too.
external += [base + str(Path(x['path']).relative_to(root)).replace('\\', '/') for x in local if not x['url'].startswith('#')]
urls = [] if '--offline' in sys.argv else sorted(set(external))
public = json.loads((output / 'integration-report.json').read_text(encoding='utf-8'))['public_access'] if '--offline' in sys.argv else []
with ThreadPoolExecutor(max_workers=8) as pool:
    jobs = {u: pool.submit(urlopen, u, timeout=25) for u in urls}
    for u, job in jobs.items():
        try:
            with job.result() as response:
                public.append({'url': u, 'status': response.status, 'bytes': len(response.read()), 'content_type': response.headers.get('content-type')})
        except (URLError, OSError) as exc:
            public.append({'url': u, 'error': str(exc)})
report = {'local_targets': local, 'unique_ids': len(ids), 'pdf_pages': len(r.pages), 'pdf_urls': uris, 'public_access': public}
(output / 'integration-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'local_links': len(local), 'unique_ids': len(ids), 'pdf_pages': len(r.pages), 'pdf_urls': uris, 'public_access': public}, ensure_ascii=True, indent=2))
