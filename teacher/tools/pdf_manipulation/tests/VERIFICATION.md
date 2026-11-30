# Verification record

Executed 2026-11-29 on Windows, Node 24.22.3, Python 3.11.4, installed Google Chrome, and Playwright 1.62.1. All generated fixtures and evidence are under `tests/artifacts/`, not repository-wide test folders. Existing unrelated working-tree deletions were left untouched.

## Passed

- Core unit assertions: strict range parsing, entered ordering, duplicate rejection, split grouping with partial final group, image-size geometry, fit/fill aspect ratio and clipping geometry, and input magic detection.
- Six Python optional-server checks: genuine Office container structure, mismatched formats, corrupt archive, macro archive rejection, HTML input recognition, shell-free invocation/isolation flags, real HTTP static serving and absent-engine capabilities, cross-origin request rejection, and unavailable-engine response. (Several assertions share one test method.)
- Real browser workflow on a nested path: `/teacher/tools/pdf_manipulation/`.
- Mixed-size PDF merge: keyboard Move up, drag ordering, displayed order, all six resulting page dimensions, recognizable extracted page labels, and reopening with both pdf-lib and PDF.js.
- Custom ranges as separate PDFs and one combined PDF, matching entered order. ZIP archives unpack successfully and contain genuine PDFs.
- Exact `5, 2-3` extraction, preview selection agreement, and invalid empty/malformed/reversed/repeated/overlapping/out-of-bounds ranges.
- Every two pages from a five-page PDF yields groups of 2, 2, and 1; each-page mode yields five individual one-page PDFs.
- Distinct PNG images reordered before export; image-sized page dimensions and Letter landscape dimensions checked by reopening generated PDFs. Fit/fill aspect ratio verified in core geometry assertions.
- Genuine JPEG input with EXIF orientation 6 normalized from 400 × 200 to 200 × 400 pixels, yielding the expected 150 × 300 point image-sized PDF page.
- Selected PDF pages rendered at 150 DPI with exact PNG dimensions, zero-padded source-page names, individual files, and valid ZIP contents; all five pages also rendered to genuine JPEGs at 96 DPI.
- Corrupt and password-encrypted input rejection with actionable messages and disabled processing.
- Cancellation discards stale results. Tool changes restore focus to the originating card; keyboard Enter activates file reordering.
- Desktop, 390px mobile, 320px narrow mobile, and 768px tablet layout checks; no horizontal overflow. Desktop/mobile catalog and workspace screenshots inspected for spacing, labels, and overlapping controls.
- External browser requests blocked during the suite: zero external requests and zero uncaught page errors. The PDF.js and PDF-copy workers loaded locally. Backend absence left all core tools functional and optional tools unable to upload.
- Generated mixed-size merged PDF and image-conversion PDFs independently rendered with Poppler. Representative outputs visually inspected: recognizable source label/color, correct portrait source aspect ratio, centered Letter placement with margins, and image-sized edge-to-edge output. Poppler emitted local display-font lookup warnings for Symbol/ArialUnicode, but the inspected output rendered correctly; this is not a claim of universal font fidelity.

Run `tests/functional.cjs` for the current exact list of browser assertions; its output is recorded as `tests/artifacts/report.json`. Screenshots include `desktop.png`, `workspace.png`, `mobile.png`, and `mobile-workspace.png`.

## Not verified / deliberately unavailable

- Docker and LibreOffice are not installed in the implementation environment. The optional Docker image could not be built or launched, so DOCX/PPTX/XLSX/HTML server conversions and their rendered output have **not** been tested end to end. Installation and review steps are in the README. Capability detection checks for the local image; actual input conversion errors remain actionable.
- PDF to editable Word/PowerPoint/Excel is disabled: no reliable reconstruction engine is included. No image-only Office files are generated.
- PDF/A is disabled: no converter, stated output profile, or passing veraPDF validation pipeline is configured. No output is labeled archival-conformant.
- Browser tests used Chrome. Firefox, Safari, screen-reader interoperability, very large/complex production documents, unusual font packages, and all historical camera orientation metadata variants have not received comprehensive testing.
- Cryptographic signatures, advanced interactive forms, bookmarks, and accessibility structure are not preservation guarantees; the workspace and README disclose those limitations.
