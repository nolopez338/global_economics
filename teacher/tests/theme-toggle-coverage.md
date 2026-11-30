# Teacher theme coverage

Reviewed 2026-11-30. The recursive inventory contains **46 HTML pages**: 11 static existing controls, 2 dynamically generated existing controls, and 33 newly added controls. All pages are included; 19 are automatic redirects with fallback content. No applicable AGENTS.md files were found in teacher/ or its ancestor directories.

The shared source of switch markup, accessible names, state, storage, and events is `../assets/js/theme-toggle.js`. The shared visual and placement source is `../assets/css/theme-toggle.css`. All pages load both with depth-correct relative paths. Existing controls keep their parent sections, including the class and full-schedule renderers. The schedule Plain control retains its original markup, CSS, and handler.

New switches use `teacher-theme-placement`: a safe-area-aware row in normal flow. Projection instruction pages reserve space beside their existing header controls and include the new switch inside their fullscreen shell, preserving the 720px projection layout. The class redirect fallback links are now visible if navigation fails; redirect destinations and scripts are unchanged.

The controller reads `scheduleTeacherTheme` synchronously in the head, selects the root palette, applies `body.dark-theme`, and defaults to light. Storage exceptions retain the in-memory selection. Storage events synchronize tabs, including preference removal and clear. The timer adapts the shared `teacher-theme-change` event to its existing `data-theme` palette. Dynamic renderers use the same factory; initialization is idempotent and uses no polling or mutation observation.

## Recursive checklist

Each checked row was exercised in Chrome at 1440px and 390px: exactly one switch, accessible name and checkbox state, both SVG icons, selected thumb position, initial light default with a dark OS preference, toggle, saved dark reload, idempotent initialization, changed page background, and valid shared assets. Newly placed switches also pass top-right bounds and navigation/heading/control overlap checks. Redirect fallback testing suppresses navigation only in the test server; a separate pass follows every unmodified redirect and checks query/hash behavior.

| Page under teacher/ | Original control | Current placement | Redirect fallback | Checked |
| --- | --- | --- | --- | --- |
| `pages/class.html` | Dynamic | Preserved | — | [x] |
| `pages/class_schedules/10A.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/10B.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/10C.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/10D.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/10E.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/10Seminars.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/11A.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/11B.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/11C.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/11D.html` | None | Top right | Yes | [x] |
| `pages/class_schedules/11E.html` | None | Top right | Yes | [x] |
| `pages/class_view.html` | Static | Preserved | — | [x] |
| `pages/full_schedule.html` | Dynamic | Preserved | — | [x] |
| `pages/general_calendar.html` | Static | Preserved | — | [x] |
| `pages/instructions/catchup_instructions.html` | None | Top right | — | [x] |
| `pages/instructions/class_instructions.html` | None | Top right | — | [x] |
| `pages/instructions/exam_instructions.html` | None | Top right | — | [x] |
| `pages/instructions.html` | None | Top right | — | [x] |
| `pages/magis.html` | Static | Preserved | — | [x] |
| `pages/materials.html` | Static | Preserved | — | [x] |
| `pages/seminarios.html` | Static | Preserved | — | [x] |
| `pages/study-hour.html` | Static | Preserved | — | [x] |
| `pages/survey_visualization.html` | None | Top right | Yes | [x] |
| `pages/tasks.html` | Static | Preserved | — | [x] |
| `pages/timer_view.html` | Static | Preserved | — | [x] |
| `pause/game_subtraction.html` | None | Top right | — | [x] |
| `schedule-teacher.html` | Static | Preserved | — | [x] |
| `schedule.html` | Static | Preserved | — | [x] |
| `tools/2026-09-29_Results/criterion_attainment_histograms.html` | None | Top right | — | [x] |
| `tools/assessment-extraction/index.html` | None | Top right | — | [x] |
| `tools/criterion-attainment/index.html` | None | Top right | — | [x] |
| `tools/criterion_attainment_histograms.html` | None | Top right | Yes | [x] |
| `tools/criterion_attainment_level_up_report.html` | None | Top right | Yes | [x] |
| `tools/index.html` | Static | Preserved | — | [x] |
| `tools/level-up-comparison/index.html` | None | Top right | — | [x] |
| `tools/pdf_manipulation/index.html` | None | Top right | — | [x] |
| `tools/storage_management/index.html` | None | Top right | — | [x] |
| `tools/student-group-assignment/index.html` | None | Top right | Yes | [x] |
| `tools/student-picture-manager/index.html` | None | Top right | Yes | [x] |
| `tools/student-portraits/index.html` | None | Top right | — | [x] |
| `tools/student-portraits/manager/index.html` | None | Top right | — | [x] |
| `tools/students_grade_assign.html` | None | Top right | Yes | [x] |
| `tools/students_manager.html` | None | Top right | Yes | [x] |
| `tools/students_visualizer.html` | None | Top right | Yes | [x] |
| `tools/survey/index.html` | None | Top right | — | [x] |

## Verification

Final theme regression result: **92 page/viewport checks passed, 0 failures, 0 console/script/resource diagnostics**. Generated 100 screenshots covering 24 representative pages in both themes and widths, plus loaded chart details. Reviewed desktop/mobile contact sheets and full-size views for chart, PDF card, instruction, and redirect fallback contrast and placement.

- `node teacher/tests/theme-toggle.browser.cjs`: full page matrix plus keyboard Space and visible focus, reduced motion, Plain independence, dynamic full-schedule rerendering, projection fullscreen, localStorage denial, cross-tab selection/removal/clear, loaded criterion/survey charts, native dialog palette, and real redirects. The optional PDF helper capability response is stubbed as offline; browser PDF modules are served normally. Results and screenshots are generated in `.build/theme-qa/` (ignored by Git).
- Existing browser suites: `class-view.browser.cjs`, `class-instructions.browser.cjs`, `instructions-countdown.browser.cjs`, and `instructions-navigation.browser.cjs`. The countdown color assertions now cover both selectable instruction palettes.
- Existing Node checks: timer, tasks, PDF core, storage frontend, portrait filenames, portrait filesystem, and survey core: 58 passed, 1 failed. The unchanged survey benchmark expects 158 columns, while the current workbook supplies 159 (`survey-core.test.cjs:92`). The test, workbook, and survey-core implementation were verified unchanged. The six non-survey suites were also rerun independently: 41 passed.
- `git diff --check` and JavaScript syntax checks.

## Practical limits

Browser validation uses installed Chrome with desktop and mobile viewport emulation. Other browser engines and physical devices were not exercised. Switching themes requires JavaScript; local helper operations, native file permissions, and external services are outside this theme change. No new theme files or styles are loaded by pages outside teacher/. The only change outside teacher/ is the QA-output ignore entry in the repository .gitignore.
