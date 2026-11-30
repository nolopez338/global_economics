# Teacher Tools

Open **Tools** at the bottom of `teacher/schedule-teacher.html`, or open
[`index.html`](index.html). This is the canonical hub; cards remain ordinary
links when JavaScript is unavailable. Search filters names, descriptions, and
requirement labels. The hub shares the schedule's `scheduleTeacherTheme` key.

## Structure and entry points

```text
teacher/tools/
  index.html                       Tools hub
  assets/                          Hub styles/search and shared return-bar styles
  student-portraits/                Portrait gallery and name practice; owns Manager
    index.html, README.md, student-name-matcher.js
    css/, js/, shared/              Gallery assets and shared filename/group parsing
    manager/                        Unified picture management and group assignment
      index.html, css/manager.css, js/{app,filesystem,group-assignment}.js
    developer/                      Historical list and zero-byte fixture utility
    tests/                          Matcher, filesystem, synthetic browser checks
  student-picture-manager/          Compatibility redirect and developer launcher only
  student-group-assignment/         Compatibility redirect only
  criterion-attainment/            Single extracted CSV analysis
    index.html
  level-up-comparison/              Before/after criterion transitions
    index.html, uploads.css
  assessment-extraction/            Original Python extraction engine + local UI
    index.html, app.js, style.css, extract_results.py, launch.py, test_extraction.py
  survey/                          Survey Explorer
    index.html, js/, css/, tests/, developer/, README.md
  pdf_manipulation/                 Existing self-contained PDF application
  storage_management/              Existing storage application and protected helper
  tests/                           Cross-tool synthetic integration QA only
  2026-*/                          Historical folders, unchanged
  REORGANIZATION.md                 Source-based inventory and old → new mapping
```

| Interface | Purpose | Runtime |
|---|---|---|
| [Student portraits and name](student-portraits/index.html) | View local PNGs, filter groups, practice recalling names; open Manager for edits | Browser; read-only folder selection |
| ↳ [Manager](student-portraits/manager/index.html) | One project for picture management, A–E assignment, list comparison/save/download | Native `FileSystemFileHandle.move()` on each PNG for renames; list writes separately permissioned |
| [Criterion attainment](criterion-attainment/index.html) | Analyze one exported CSV by criterion, class, and student | Browser |
| [Level-up comparison](level-up-comparison/index.html) | Match before/after snapshots and inspect transitions, exclusions, and changes | Browser; included historical comparison or two CSV uploads |
| [Assessment extraction](assessment-extraction/index.html) | Extract school Excel exports into individual/unified CSVs and a manifest | Python 3.10+ loopback helper; optional `xlrd` for binary XLS |
| [Survey Explorer](survey/index.html) | Survey distributions, rankings, filtering, quality evidence, CSV/SVG downloads | Browser; bundled SheetJS |
| [PDF Toolkit](pdf_manipulation/index.html) | Seven browser PDF/image workflows; optional Office/HTML conversion | HTTP browser page; optional Python 3.11+ and Docker/LibreOffice helper |
| [Repository storage management](storage_management/index.html) | Local size inventory; helper adds Git audits and approved cleanup | Browser for read-only inventory; Python 3.10+ and Git for helper |

The seven hub cards include one student entry. The student workflow has two
pages: the read-only gallery/name practice and its **Manager** link. Manager
selects one project containing `grade10Pictures/` and `file_names.txt`; the same
state and handles support filename edits and A–E assignment. PNG renames require
native `move()` on the relevant file handle, with no copy/write/delete fallback.
Missing rename capability disables affected image controls while preserving
previews, search, filters, sorting, text-list saving, and download. List saving
requires its own write permission and verifies the saved contents. Ordinary
filename edits and intentional list replacement require confirmation. Successful
renames rescan the actual directory and synchronize the list. If the image rename
succeeds but the list update fails, Manager reports that partial outcome and offers
**Retry list synchronization**. Neither page requests write permission on opening;
Manager's folder selection initially requests read access. See the
[feature workflow and tests](student-portraits/README.md).
The attainment pages continue to serve single-snapshot and matched-comparison workflows.

## Launch

From the repository root:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Visit <http://127.0.0.1:8000/teacher/tools/index.html>. Relative asset paths also
work under a deployment subpath. Folder editing requires a secure browser context
(HTTPS or localhost), permission to the selected folder, and the relevant browser
API. PDF modules/workers require HTTP; use the server rather than `file://`.

Assessment extraction:

```powershell
python teacher/tools/assessment-extraction/launch.py
# Optional: --port 8766 --no-browser
```

The local UI accepts explicit uploads to loopback, uses the unchanged Python
criterion interpretation/output engine, creates temporary copies, returns a ZIP,
and removes its temporary directory. It never overwrites historical results.
The CLI remains available for the original on-disk output workflow:

```powershell
python teacher/tools/assessment-extraction/extract_results.py "path/to/original"
# Compatibility command:
python teacher/tools/extract_results.py "path/to/original"
```

The CLI writes the sibling `Extracted` folder (or `<input>-Extracted`), including
individual CSVs, `Unified_Extracted.csv`, and `csv-manifest.json`. Existing outputs
can be overwritten by an explicit CLI rerun. The UI instead returns a download.
Its limits are 20 files, 5 MiB each, 25 MiB total, and bounded XLSX expansion.
Partial extraction is explicitly labeled with per-file errors.

Storage helper:

```powershell
python teacher/tools/storage_management/launch.py
```

See [storage setup and safeguards](storage_management/README.md) and
[PDF setup and bundled dependency notices](pdf_manipulation/README.md).
Storage and optional PDF helpers both default to port 8765; use storage
`--port 8767` when running both. Extraction defaults to port 8766.

## Return navigation and saved state

Every canonical interface links to Tools and the teacher schedule. Isolated
helpers deliberately do not expose the rest of the repository. Hosted launch
links carry `?return=<encoded full Tools hub URL>` to restore direct return
navigation. Directly launched isolated apps show return-help instructions:
switch back to the original Tools tab, or start the root server on port 8000
and follow its Tools/schedule links. Keep that server running. A manual helper
URL may use the same `return` parameter; only an HTTP(S) Tools hub URL is accepted.
PDF/storage navigation scripts and styles are local to those applications so
their static allowlists and isolation remain intact.

No persisted key was renamed. HTTP page moves preserve origin-level browser
storage. New ports/hosts have separate storage and permissions. Browser folder
permissions may require reselection; no permission is silently transferred.
Extraction holds its result download only in memory.

## Historical results and developer utilities

These folders remain in their original locations and have not been regenerated:

- [`2026-02-19-results/`](2026-02-19-results/): original workbooks, earlier pandas
  extractor `results.py`, and its original README.
- [`2026-09-29_Results/`](2026-09-29_Results/): originals, extracted CSVs/manifest,
  and the dated snapshot viewer (kept as an archival interface).
- [`2026-11-05 Results/`](2026-11-05%20Results/): original workbooks and extracted outputs.
- [`2026-11-10 Results/`](2026-11-10%20Results/): original workbooks and extracted outputs.

Choose a CSV from an `Extracted` folder in Criterion attainment, or choose a pair
in Level-up comparison. On directory-listing hosts, the links above also browse
the archives; on static hosts without listings, select files from a local checkout.
The comparison's included historical snapshots are retained. No extra cards are
created for individual datasets or the dated pandas implementation.

`survey/developer/` contains the population-lesson exporter, test scripts, and
documentation for the existing lessons in `general_fundamentals/`. Those are
supporting educational/developer resources, not additional management tools.
The exporter requires explicit execution and is never run by the hub. Its old
CLI path remains a wrapper. Workbook-specific survey tests remain available,
but ordinary Tools QA uses only synthetic workbooks.

`student-portraits/developer/crate_dummy_pngs.bat` creates **zero-byte**
filename fixtures, not usable images; its historical list is retained. The old
batch entry point and former manager developer launcher delegate to it. Run only
in a disposable output directory, never against real student data; the utility
was not executed for this consolidation. The historical list exists in one location.
Tests for class views, instructions, countdowns, and school-day timers now live
in `teacher/tests/`, alongside the teacher functionality they verify.

## Compatibility

The four former student management URLs (`student-picture-manager/index.html`,
`student-group-assignment/index.html`, `students_manager.html`, and
`students_grade_assign.html`) redirect directly to `student-portraits/manager/index.html`.
The gallery URL and `students_visualizer.html` remain available. The other
original top-level attainment HTML names and
`teacher/pages/survey_visualization.html` redirect to the canonical interfaces,
retaining query parameters and fragments, with a fallback anchor. See the exact
[migration map](REORGANIZATION.md). The legacy Python module re-exports the engine
API as well as preserving CLI behavior. `export-survey-simulation.cjs` preserves
both its Node exports and explicit CLI execution. First-party source imports,
test paths, docs, and launchers were rebased; vendor distributions were untouched.

## Verification

See [verified results and known runtime limits](VERIFICATION.md), including the
unrelated class-view resize assertion reproduced with the unchanged baseline.

From the repository root, with Python, Node 24+, Playwright resolvable via
`NODE_PATH` or a local installation, and Chrome installed:

```powershell
node --test --test-isolation=none teacher/tests/school-day-timer.test.js teacher/tests/tasks-countdown.test.js teacher/tools/student-portraits/tests/student-name-matcher.test.js teacher/tools/student-portraits/tests/filesystem.test.cjs teacher/tools/storage_management/tests/frontend.test.cjs teacher/tools/survey/developer/population-simulation-only.test.cjs
python -B teacher/tools/assessment-extraction/test_extraction.py
node teacher/tools/tests/hub.browser.cjs
node teacher/tools/pdf_manipulation/tests/core.test.mjs
python -B teacher/tools/pdf_manipulation/tests/server_test.py
node teacher/tools/pdf_manipulation/tests/functional.cjs
python -B -m unittest discover -s teacher/tools/storage_management/tests -t .
node teacher/tests/instructions-navigation.browser.cjs
node teacher/tests/class-view.browser.cjs
```

The hub browser test serves under `/global_economics/`, intercepts survey data with a generated
workbook, substitutes synthetic comparison snapshots before execution, rejects
dated dataset requests, and uses synthetic portrait/file handles. It checks all
seven cards, direct Manager coverage, return links, redirects, search, dark mode, keyboard focus, no-JS links,
and 1440/390/320-pixel layouts, with representative workflows. It starts temporary
loopback helper instances and shuts them down. Screenshots and its report go in
`.build/tools-reorganization/qa/`. Native filesystem capability/permission tests
use synthetic handle adapters; browser API availability still governs real edits.
The optional Docker conversion runtime has its own requirements and is not
claimed to run unless that engine is installed.

## Adding a tool

Create a named directory with a useful `index.html`; keep its code, docs, and
focused tests there. Add one semantic `.tool-card` anchor to the appropriate
section in the hub, including an accessible name, accurate description, inline
SVG and requirement label. Update the static initial count, this README, and
cross-tool browser expectations. Search discovers cards from the HTML, without
a duplicated registry. Use relative URLs and the return bar; an isolated service
must supply a supported return route. Reuse established runtime boundaries,
validate inputs, and verify a synthetic workflow and mobile layout before adding
a card. Preserve old public URLs and CLI entry points when moving an existing tool.
