# Teacher PDF Toolkit

Entry point: `index.html`. Standalone vanilla HTML/CSS/JavaScript, with all runtime libraries, workers, fonts, CMaps, and WebAssembly bundled in this directory. No repository build or backend is needed for the seven browser tools. All links and asset URLs are relative and support hosting at a nested repository path.

## Launch

From the repository root:

```sh
python -m http.server 8000
```

Open <http://localhost:8000/teacher/tools/pdf_manipulation/>. Alternatively, serve just this directory:

```sh
python -m http.server 8000 --directory teacher/tools/pdf_manipulation
```

Open <http://localhost:8000/>. Opening `index.html` with `file://` is **not supported**: modules and workers require HTTP. Use a current Chrome, Edge, Firefox, or Safari. Automated browser verification used Chrome; other browsers have not been tested here. The static host must serve `.mjs` as JavaScript and `.wasm` as `application/wasm`.

## Capabilities

| Tool | Processing | Output |
|---|---|---|
| Merge PDF | Browser worker | One PDF in displayed file order, retaining source page sizes and rotations |
| Split by ranges | Browser worker | One PDF per comma-separated range, or one combined PDF |
| Split every N pages | Browser worker | PDFs in groups of N, including the final partial group |
| Extract pages | Browser worker | One PDF with the exact entered page sequence |
| Export each page | Browser worker | One PDF per original page |
| JPG / PNG to PDF | Browser worker + browser image decoder | A4, Letter, or image-sized PDF pages |
| PDF to JPG / PNG | PDF.js worker + sequential canvas rendering | Full-page images, individual downloads and ZIP |
| Word / PowerPoint / Excel to PDF | Optional isolated LibreOffice server | DOCX / PPTX / XLSX to genuine PDF |
| HTML to PDF | Optional isolated LibreOffice server | Self-contained HTML to genuine PDF using Writer's HTML layout |
| PDF to Word / PowerPoint / Excel | Unavailable | No editable reconstruction engine is included |
| PDF to PDF/A | Unavailable | No conversion + validation pipeline is included |

Unavailable cards explain their requirements and cannot upload or process files. The backend capability probe is a same-origin GET to `api/capabilities`; static hosts returning 404 or HTML are handled gracefully. The browser accepts only the four implemented optional capabilities, regardless of the server response. There is no editable Office or PDF/A endpoint.

Ranges such as `5, 1-3` retain that order. Each comma-separated item defines a separate range when separate outputs are selected. Empty, malformed, reversed, repeated, overlapping, and out-of-bounds selections are rejected. Thumbnail clicks rewrite the selection in ascending page order; directly entered sequences preserve entered order. Check marks identify selected pages. Previews load at small resolution in batches of 80. All pages remain selectable through ranges.

## Optional local conversion engine

Requires Python 3.11+, Docker Desktop or Docker Engine, and internet access **during image installation only**. Build from the repository root:

```sh
docker build -t teacher-pdf-libreoffice:1 teacher/tools/pdf_manipulation/server
python teacher/tools/pdf_manipulation/server/server.py
```

Open <http://127.0.0.1:8765/>. The server serves **only this toolkit directory**, listens on loopback, and exposes the same UI and same-origin API. Static deployments do not automatically connect to localhost or any third-party service. To use this engine, open its local UI. Keep it local; this server is not a public multi-user service and has no authentication/TLS layer.

The image pins Debian `12.12-slim`; LibreOffice is pinned to Debian package `4:7.4.7-1+deb12u14`, Liberation to `1:1.07.4-11`, and DejaVu to `2.37-6`. Transitive OS packages install from Debian's maintained security repositories at build time; these are not a complete reproducible OS lock. If Debian supersedes a pinned version, explicitly review and update the Dockerfile rather than silently changing the engine. Record them with:

```sh
docker run --rm --network none teacher-pdf-libreoffice:1 libreoffice --version
docker image inspect teacher-pdf-libreoffice:1
```

Each explicit **Convert and upload** action sends one document to the local server shown in the workspace. No conversion starts on file selection. The server rejects cross-origin uploads, enforces 50 MB uploads and bounded Office ZIP expansion (100 MB / 5000 entries), validates Office container contents, rejects macro-enabled/encrypted archives, uses generated names, never interpolates filenames into a shell, and runs one job at a time. Each job gets a fresh non-root Docker container, a read-only root filesystem and input mount, writable output mount, disabled networking, dropped capabilities, no privilege escalation, memory/CPU/process limits, and a 90-second timeout. Temporary input/output folders live in `server/jobs/` and are removed after the request. Only input and output folders are mounted; host documents and repository files are inaccessible to the conversion process. The container has no configured secrets. On Linux, the output directory is writable by the container's UID 1000; the server sets its permissions inside the private job folder.

HTML is passed directly to isolated LibreOffice, never inserted into the application DOM or executed in the application's origin. It is not a Chromium webpage capture: JavaScript-driven layouts and complex CSS are unsupported. Networking is disabled at the container boundary, including HTML URLs, CSS imports, Office links, and redirects. Embedded data images are the practical option for self-contained HTML. Macros are disabled in the job profile. Remote-URL conversion is deliberately absent.

Cancellation terminates browser PDF workers and active page renders. ZIP packaging may finish in its worker after cancellation; stale results are discarded. Aborting a server request stops the client upload/wait; an already running isolated job ends normally or times out and cleans up. Closing/crashing the Python process may leave a container or job folder; after confirming no conversion is running, remove only containers prefixed `teacher-pdf-` and leftover `server/jobs/job-*` folders. Do not expose the Docker socket to untrusted remote clients.

## Limits and conversion behavior

- 50 MB per source, 150 MB per job, 100 files/images, and 500 combined PDF pages. Images and rendered pages are limited to 24 megapixels each; one PDF-to-image export is limited to 150 megapixels total. Image-to-PDF jobs also have a 150 megapixel aggregate limit. Server outputs are limited to 100 MB. Limits reduce memory risk; browsers can still run out of memory on demanding files. Choose fewer pages or lower resolution if needed.
- Browser inputs are inspected by magic bytes and then parsed/decoded. Server Office inputs additionally validate their actual ZIP contents. Corrupt and encrypted PDFs are rejected. Password entry and encryption removal are not supported.
- Merge/split copy pages with pdf-lib. Page dimensions, rotation, and vector page artwork are retained; forms, bookmarks, embedded files, document-level metadata, accessibility structure, and signatures are not guaranteed. Digital signatures lose validity. Use simple classroom copies and retain originals.
- Image orientation is normalized by the browser's EXIF-aware decoder. PNG alpha is preserved. Fit preserves the whole image and aspect ratio; fill preserves aspect ratio but clips to the printable rectangle. Image-sized pages map 96 pixels to one inch and ignore margins/orientation. JPG inputs are normalized to PNG before embedding, which can increase output size.
- PDF images are **renderings of entire pages**, not extraction of original embedded images. Canvas dimensions are `ceil(page points × DPI / 72)`, with rotated viewport dimensions. JPG uses a white background; PNG is lossless. A scan remains a scan; no OCR is included.
- Office and HTML fonts, equations, tables, animations, spreadsheet print areas, pagination, and layouts can differ from the originals. Inspect all optional conversions before use. Legacy binary DOC/PPT/XLS and macro-enabled formats are not accepted.
- PDF/A would require an explicit conformance profile (for example PDF/A-2b), an appropriate converter, and a validator such as veraPDF with a passing validation report. None is configured; no ordinary PDF is advertised as PDF/A.

## Privacy and resources

Browser tools never upload documents. There is no analytics, account, document storage, localStorage use, remote font, CDN, or paid API. A same-origin capability probe sends no document content. Filenames are rendered with `textContent`. The page CSP restricts scripts, assets, worker execution, and connections to bundled/local resources; data/blob URLs support local previews and downloads. Object URLs are released on reset/tool changes and replaced results. Canvas and image bitmap resources are released after use; PDF.js loading tasks are destroyed on removal/reset. Content stays in memory until released or the page closes, subject to normal browser memory management.

## Dependencies and engine research

Runtime dependencies are pinned and checked in; installation is not required to use the UI. `vendor/manifest.json` records source tarball URLs and SHA-256 checksums. See `THIRD_PARTY_NOTICES.md` and bundled license files.

- [PDF.js setup and worker guidance](https://github.com/mozilla/pdf.js/wiki/Setup-PDF.js-in-a-website): the API and worker are from the same `6.5.438` package, including its local font/CMap/WASM assets.
- [pdf-lib](https://pdf-lib.js.org/): page copying and image embedding; `1.17.1`, MIT.
- [fflate](https://github.com/101arrowz/fflate): genuine asynchronous ZIP packaging; `0.8.2`, MIT.
- [LibreOffice CLI conversion](https://help.libreoffice.org/latest/en-US/text/shared/guide/convertfilters.html): maintained open-source Office import/export. Isolated local use avoids external document services. Exact Office layout preservation is not promised.
- [Gotenberg conversion routes](https://gotenberg.dev/docs/8.x/getting-started/routes): investigated as an alternative Chromium/LibreOffice gateway. Not bundled; this implementation limits its engine surface to local Office/HTML imports and disallows network access per job.
- [veraPDF validation](https://docs.verapdf.org/cli/validation/): investigated for PDF/A. No validator/converter pair is installed, so PDF/A remains unavailable.

## Verification

From repository root, with Node 24+ and Python 3.11+:

```sh
node teacher/tools/pdf_manipulation/tests/core.test.mjs
python teacher/tools/pdf_manipulation/tests/server_test.py
```

Install browser test tooling **inside this directory** if Playwright is not already available:

```sh
npm --prefix teacher/tools/pdf_manipulation install
node teacher/tools/pdf_manipulation/tests/functional.cjs
```

The browser suite requires installed Google Chrome. It starts its own local static HTTP server and visits the nested repository URL; all document fixtures, screenshot outputs, report JSON, and exported files are written under `tests/artifacts/` (ignored by Git). For strict temporary-file containment, set `TEMP` and `TMP` to the absolute `tests/artifacts/` path before running Playwright. The optional encrypted fixture is produced by `tests/encrypted_fixture.py` with ReportLab installed; the suite explicitly reports a skipped encrypted check if it is absent. No runtime dependency on ReportLab exists.

`tests/VERIFICATION.md` records executed checks and gaps. Optional engine conversions have **not** been run in the implementation environment because Docker/LibreOffice are absent. Before relying on that engine, build it and convert one recognizable DOCX, PPTX, XLSX, and self-contained HTML sample; open each output and verify pages, text, equations, and tables. These are optional server capabilities, not verified browser capabilities. PDF to editable Office and PDF/A remain disabled even with this server.

To refresh bundled libraries, review and edit exact versions in `tests/vendor_fetch.py`, then run that script with network access and re-run every check. It never runs in the application.

## Tools hub navigation

The repository-hosted interface links to `../index.html` (Tools) and
`../../schedule-teacher.html`. An isolated server intentionally serves only this
application. In that mode, use the return-help panel or switch to the original
Tools tab. A local launch link from Tools integration carries an encoded
`?return=<full Tools hub URL>` so direct return links work across origins.
Manual launchers can add this parameter as well. No credentials belong in it.
Alternatively serve the repository root on port 8000 with
`python -m http.server 8000 --bind 127.0.0.1` and use the documented return links.
The PDF and storage helpers both default to port 8765; choose another storage
port with `launch.py --port 8767` if running both at once.
