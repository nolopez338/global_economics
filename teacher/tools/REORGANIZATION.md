# Tools inventory and migration map

Inventory based on the HTML event handlers, Python entry points, imports, tests,
and repository references, before moving files. Historical inputs/outputs are not
part of the migration. No repository AGENTS.md files were found.

| Old path (relative to teacher/tools unless stated) | Canonical destination | Role / dependency decision |
|---|---|---|
| students_visualizer.html | student-portraits/index.html | Read-only PNG gallery, group filters and name-recall practice; distinct from file editing |
| assets/js/student-name-matcher.js | student-portraits/student-name-matcher.js | Portrait practice matching, used only by this page and its test |
| tests/student-name-matcher.test.js | student-portraits/tests/student-name-matcher.test.js | Unit test |
| students_manager.html; student-picture-manager/index.html | student-portraits/manager/index.html | Direct compatibility redirects to unified picture management and group assignment |
| students_grade_assign.html; student-group-assignment/index.html | student-portraits/manager/index.html | Direct compatibility redirects; native rename contract now covers all PNG renames |
| criterion_attainment_histograms.html | criterion-attainment/index.html | CSV snapshot, criterion distributions, class comparison, record filters |
| criterion_attainment_level_up_report.html | level-up-comparison/index.html | Matched before/after criterion transitions, quality exclusions and drilldowns; existing embedded snapshots retained |
| extract_results.py | assessment-extraction/extract_results.py | Current dependency-free Python extractor, optional xlrd for binary XLS; original CLI becomes an import-compatible wrapper |
| teacher/pages/survey_visualization.html | survey/index.html | Survey workbook explorer, filters, ranking, statistics and exports |
| teacher/assets/js/survey-core.js, survey-dashboard.js | survey/js/ (same names) | Survey-only logic; exporter/tests updated |
| teacher/assets/css/survey-visualization.css | survey/css/survey-visualization.css | Survey styles |
| survey-dashboard.md, survey-core.test.cjs | survey/README.md, survey/tests/survey-core.test.cjs | Documentation and tests; workbook-dependent tests documented, not used for synthetic QA |
| export-survey-simulation.cjs | survey/developer/export-survey-simulation.cjs | Developer dataset exporter, not a teacher-facing tool; legacy CLI wrapper retained |
| population-simulation*.cjs, population-simulation.md | survey/developer/ (same names) | Tests and documentation for lessons in general_fundamentals; not extra tools or copied lessons |
| tests/ except student matcher | teacher/tests/ (same names) | Tests for schedule/class/instructions utilities outside Tools |
| crate_dummy_pngs.bat, file_names.txt | student-portraits/developer/ (same names) | Developer zero-byte fixture generator and historical filename list; not a portrait creator |
| pdf_manipulation/ | unchanged | Complete PDF application, bundled libraries/workers/licenses and optional isolated conversion server |
| storage_management/ | unchanged | Browser read-only inventory and authenticated loopback helper; preserve existing safeguards and in-progress changes |
| 2026-* folders, including results.py and dated HTML | unchanged | Historical datasets, earlier pandas extraction implementation and snapshot viewer; no separate tool cards |

HTML moves receive redirects retaining query strings and fragments. Dated HTML
remains an archival interface, not a redirect. Survey SheetJS stays in
teacher/assets/vendor because it is already a bundled vendor distribution.
The hub assets directory contains shared hub/navigation resources only.
No localStorage/sessionStorage keys are renamed; HTTP moves retain the same
origin. Browser file permissions may require selecting a folder again. Local
helpers use their own origins and do not inherit static-host storage.

## Student consolidation (2026-11-30)

The initial reorganization kept three student interfaces. The gallery and name
practice remain at `student-portraits/index.html`; **Manager** at
`student-portraits/manager/index.html` now combines picture management and group
assignment using one selected project, collection, and filesystem service.
Gallery CSS/JS moved into feature-local `css/` and `js/`; the name matcher retains
its existing path. `shared/filenames.js` owns the prefix parsing needed by both
pages. All filesystem mutation code lives in `manager/js/filesystem.js`.
Native handle `move()` is required for every PNG rename; text-list writes are
separate. There is no PNG copy/delete fallback. Folder selection is initially
read-only; writes require an explicit action. Partial rename/list outcomes have
an explicit retry path. See [workflow and fallback details](student-portraits/README.md).

The old application directories contain redirects/notices only, plus the former
picture-manager developer batch launcher as a delegating compatibility wrapper.
The root batch launcher also delegates to the new developer location. Historical
list contents were moved without duplication, and the zero-byte fixture utility
was not run. Real portraits and datasets were not migrated. The hub now has seven
cards. Compatibility scripts preserve query strings/fragments with direct targets
and ordinary fallback anchors, and relative links support `/global_economics/`.
