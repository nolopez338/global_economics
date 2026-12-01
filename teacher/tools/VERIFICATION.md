# Tools reorganization verification

## Student portraits consolidation — 2026-11-30

Verified with Node 24.19.0, Python 3.14.3, Playwright and installed Chrome
158.0.8127.88. Playwright was resolved from the existing bundled runtime through
`NODE_PATH`; no repository dependency was added.

- The combined focused JavaScript command in [README.md](README.md) passed:
  **45 tests, zero failures**, including the unchanged student-name-matcher tests,
  20 new filesystem/group-logic tests, and retained teacher timer/task, storage,
  and population-simulation coverage.
- `node teacher/tools/tests/hub.browser.cjs` passed with zero collected browser
  errors. The server uses `/global_economics/` to exercise repository-subpath
  deployment. All seven cards, the exact consolidated title, management/group/name
  search discovery, theme, keyboard focus, and existing unrelated tool workflows
  remain covered. Manager receives direct coverage outside the card loop.
- Gallery checks passed for PNG previews, multi-portrait sorting, keyboard group
  filters, search, name practice and its answer feedback. Gallery → Manager →
  gallery, Manager → Tools/schedule, and no-JavaScript navigation passed.
- Eight compatibility routes (including the four direct Manager routes and the
  existing gallery route) preserve query strings/fragments when scripting runs.
  Every fallback anchor resolves directly to its canonical destination without
  JavaScript; static fallback links cannot append dynamic query/fragment values.
- One selected synthetic project supported filename editing and A–E reassignment
  in one page session. Image bytes remained identical; instrumented PNG creation,
  writable and deletion counts stayed zero. Native move, verified list saving,
  directory collision checks, missing/stale lists, read-only downloads, mixed and
  absent handle capabilities, denied write permissions, picker/confirmation
  cancellation, invalid filenames, rename failure, and completed rename followed
  by list-write failure/retry all passed. Unit tests additionally cover failed
  verification/rescan, post-move list permission denial, cancelled move, external
  file changes, vanished source, duplicate names, case-only edits and operation locking.
- Desktop (1440px), 390px and 320px layouts passed no-horizontal-overflow assertions
  for the gallery, practice, direct Manager, loaded Manager and assignment mode.
  Rendered desktop and narrow screenshots were inspected for fit, navigation
  wrapping, focus and control labels.
- A local link/asset audit passed for all eight affected/compatibility HTML files.
  Developer resource contents match their original Git versions after newline
  normalization. Matcher source and historical dataset paths have no diff. The
  developer batch utility was not run. Scoped `git diff --check` passed.

The full browser suite starts synthetic loopback servers and shuts them down.
Its report and screenshots are in `.build/tools-reorganization/qa/` (ignored),
including `manager-loaded-*`, `manager-assignment-*`, `gallery-loaded-*`, and
`gallery-practice-*`. The restricted network sandbox initially blocked Chrome's
loopback navigation with `ERR_NETWORK_ACCESS_DENIED`; rerunning the authorized
synthetic suite outside that network sandbox passed. There is no remaining test
blocker for this change.

Real OS directory pickers, real browser permission grants, and native local-disk
`FileSystemFileHandle.move()` were **not** verified. Synthetic adapters establish
application behavior, not browser/OS support for that API. Unsupported handles
remain read-only for PNG changes. Real portraits and student datasets were not
used or migrated. No commit, push or deployment was performed.

## Initial reorganization results (2026-11-29)

Verified on 2026-11-29 with Python 3.11.4, Node 24.22.3 and installed Chrome via
Playwright. Commands and runtime setup are in [README.md](README.md).

### Passed in the initial reorganization

- Cross-tool browser suite: all nine cards and return links under `/repo/`,
  schedule bottom entry, search and live empty state, no-JavaScript card links,
  keyboard focus, shared dark-mode state, and 1440/390/320 px layouts.
- Representative synthetic workflows: portrait folder and name practice;
  filename rename/list synchronization; native group-prefix assignment through
  synthetic browser file handles; attainment CSV upload; before/after CSV
  comparison with an actual matched transition; survey workbook parsing,
  distributions and CSV export; storage browser inventory and CSV export;
  authenticated local Python extraction and an actual downloaded results ZIP.
- Isolated storage bootstrap and PDF module readiness; direct return URLs and
  standalone return-help routes. Windows PDF `.mjs` MIME detection repaired and
  checked by HTTP assertions. Ordinary localhost repository hosting no longer
  probes the isolated storage API.
- Six compatibility HTML URLs retain query parameters and fragments.
- 25 focused JavaScript tests passed (teacher timers/tasks, portrait matcher,
  storage frontend contracts, public simulation checks).
- Six Python extraction tests passed: HTML-XLS, XLSX, repeated observations,
  exact output columns/manifest/period percentages, partial failures, bounded
  inputs, compatible imports, cross-origin/auth rejection and real HTTP upload.
- PDF core checks and six Python server tests passed. Existing full PDF browser
  suite passed: page ordering/dimensions, merge/split/extract/every-N/export,
  JPG/PNG input, EXIF orientation, PDF rendering, real ZIP/PDF/image signatures,
  invalid/encrypted input, cancellation, local workers, and mobile/tablet fit.
- Storage Python suite: 20 tests, one platform-specific skip, no failures.
- Relocated instruction navigation, instruction countdown, and class-instruction
  browser suites passed, including narrow layouts, keyboard controls and timers.
- First-party HTML link/asset audit found zero missing local targets. Moved
  relative imports resolve. Rendered hub, comparison, extraction results and
  individual mobile pages were inspected; narrow input overflow, header layout,
  return-link contrast and CSP conflicts were repaired.
- Source preservation assertions passed: the canonical extraction engine is
  byte-equivalent after newline normalization; included historical snapshot data
  is unchanged; dated folders and bundled PDF vendor files have no diff.
- Scoped `git diff --check` passed.

Generated screenshots and the final machine-readable hub report are in
`.build/tools-reorganization/qa/` (ignored). Tests use a generated survey workbook,
replace embedded comparison snapshots before page execution, and deny requests
to historical originals/extracted datasets. Real student records were not used
as test inputs. Existing user changes in storage and unrelated files were kept.

### Known limits and unrelated baseline failure (initial reorganization)

`node teacher/tests/class-view.browser.cjs` fails its page-width assertion for
`resize-page`. The unchanged HEAD version of that test, with only its filesystem
root adjusted for execution, reproduces the same failure at the same assertion.
Class-view production code was not changed by this reorganization. Its other
teacher-navigation coverage is complemented by the passing hub/instruction suites.

The workbook-dependent `survey-core.test.cjs` and restricted population suite
remain available at their new paths, but were not run against the real workbook.
The synthetic survey integration test covers the moved runtime and exports.
Browser filesystem permissions and native `move()` availability depend on the
browser; synthetic handle tests do not assert that unsupported native APIs exist.
Docker/LibreOffice optional conversions require the separately installed engine;
absent-engine behavior and isolation contracts were tested, without claiming a
live Office conversion. No commit, push or deployment was performed.
