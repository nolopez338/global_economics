"""Build-time only. Download exact npm artifacts; no runtime network dependency."""
import io, json, hashlib, tarfile, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {'pdf-lib': '1.17.1', 'pdfjs-dist': '6.5.438', 'fflate': '0.8.2'}
manifest = {}
for name, version in PACKAGES.items():
    url = f'https://registry.npmjs.org/{name}/-/{name}-{version}.tgz'
    blob = urllib.request.urlopen(url).read()
    manifest[name] = {'version': version, 'url': url, 'sha256': hashlib.sha256(blob).hexdigest()}
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz') as archive:
        for member in archive.getmembers():
            rel = member.name.removeprefix('package/')
            keep = rel in ['LICENSE', 'LICENSE.md', 'NOTICE', 'dist/pdf-lib.min.js', 'umd/index.js', 'build/pdf.mjs', 'build/pdf.worker.mjs']
            keep |= name == 'pdfjs-dist' and rel.startswith(('cmaps/', 'standard_fonts/', 'wasm/', 'iccs/')) and not rel.endswith('.map')
            if member.isfile() and keep:
                dest = ROOT / 'vendor' / name / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(archive.extractfile(member).read())
(ROOT / 'vendor/manifest.json').write_text(json.dumps(manifest, indent=2))
# Licenses of dependencies compiled into the pdf-lib UMD distribution.
for name, version in {'@pdf-lib/standard-fonts':'1.0.0','@pdf-lib/upng':'1.0.1','pako':'1.0.11','tslib':'1.11.1'}.items():
    short=name.split('/')[-1]
    url=f'https://registry.npmjs.org/{name}/-/{short}-{version}.tgz'
    blob=urllib.request.urlopen(url).read()
    with tarfile.open(fileobj=io.BytesIO(blob),mode='r:gz') as archive:
        for member in archive.getmembers():
            rel=member.name.removeprefix('package/')
            if member.isfile() and rel.lower().startswith(('license','copyright','notice')) and '/' not in rel:
                dest=ROOT/'vendor'/'pdf-lib'/'notices'/f'{short}-{version}-{rel}'
                dest.parent.mkdir(exist_ok=True)
                dest.write_bytes(archive.extractfile(member).read())
print(json.dumps(manifest, indent=2))
