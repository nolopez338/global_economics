# Tools reorganization verification

Verified on 2026-11-29 with Python 3.11.4, Node 24.22.3 and installed Chrome via
Playwright. Commands and runtime setup are in [README.md](README.md).

## Passed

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

## Known limits and unrelated baseline failure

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
