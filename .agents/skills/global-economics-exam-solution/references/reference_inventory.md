# Reference inventory and implementation map

Authority: current workspace `book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_solution_1_1.tex` (including uncommitted edits). The `_1.tex` pair is the older presentation, not a content specification. Both source/PDF pairs are read-only. Inventory recorded before implementation.

| Source element | Classification | Owner / implementation | Documentation / demonstration |
| --- | --- | --- | --- |
| Article class, geometry, math, booktabs, tabularx, enumitem, mdframed, TikZ/PGFPlots, hyperref/bookmark, scored numbering, TOC and return arrows | Shared repository inputs | `preamble_exams.tex` inheritance; never copy these implementations | Build guide; scaffold front matter and links |
| Highlight strokes, semantic roles, toggle, registry and term palettes | Shared repository inputs | Support imports `highlights/highlights.tex` and `highlights/specific_highlights.tex`; palette chosen by document | Build/probability guides; scaffold legend and enabled/disabled fixtures |
| Compact marker padding (.6/.3 mm) | Reusable local LaTeX | Support applies existing marker style once, without replacing renderer | Build guide; scaffold highlighted atoms |
| Scored heading color tied to `links3`, separate TOC/bookmark title | Reusable local LaTeX | Support guarded patch of shared `sectionScored` using local section alias | API guide; scored scaffold questions |
| Natural-width neutral task node, large/compact font, 6pt width deduction, fixed score separation, wrapping and phantom anchor | Reusable local LaTeX | Support `ExamTaskHeading` | API guide; long-heading fixture and task labels |
| Required result: .70 local outer width, .4pt border, 8pt horizontal / 6pt vertical padding, 2mm corners, pale green, no highlight dependency | Reusable local LaTeX | Support `RequiredResultBox`, configurable widths/colors/style | API guide; all canonical scaffold answers |
| Partial credit: .54 local outer width (.23 margins), gray .4pt border, 8/6pt padding, 2mm corners; inner-width wrapping table and separated total | Reusable local LaTeX | Support `ProposedPartialCredit` and `ExamCreditTable`; existing table bodies remain accepted, preserving official content/status separately | Guide; long rubric and exact totals in scaffold |
| Headerless variable/units/support table and meaningful step openings | Reusable local LaTeX | Support `KeyVariable` / `KeyStep`; symbol, units, row-label setup | Guide; probability scaffold and non-probability variant |
| Compact centered title, subsection spacing, .98 line spread, 2pt parskip, arraystretch 1, 2em emergency stretch | Reusable local LaTeX | Support defaults; body font via `ExamSolutionBody`; document can override | Guide; scaffold |
| Title, author, PDF metadata, body size, selected palette, criterion IDs, task labels, point overview columns, threshold/policy wording | Configurable document setup | Document `title`, `hypersetup`, palette and `ExamSolutionSetup`; overview uses ordinary tables | Guide; scaffold plus different-grade/units fixture |
| PMF/CDF ink and fill colors, grayscale/off behavior, keyaxis/keyCombined, mass/step/shadow and endpoint styles | Probability-specific functionality | Support graph styles and setup color refresh | Probability guide; probability example asset and comparison fixture |
| Midpoint coordinates, vertical jump translation, 3mm curved correspondence bow behind ink, first-support correspondence; matching reading text | Probability-specific functionality | Support `keyMass`, `keyPhantom`, `keyCorrespondence`, `keyConnectionReading`; configurable function symbols | Probability guide; comparison example |
| Repeated .34/.66 PMF, .44/.56 CDF and .32/.68 unframed pairs, 12pt gap, graph label budgets | Reusable local LaTeX mechanics; topic-specific ratios | Support `ExamResultPair` computes local widths; document selects ratio and plot sizes | API/probability guides; paired scaffold groups |
| Compact summary display/table spacing; direct unframed answer payloads at available section width | Reusable local LaTeX | Support `ExamSolutionSummary` spacing only; plain named content macros called directly, no parsing or frame suppression | Guide; scaffold summary |
| Outcome/composition rows, face sums, bonus/cap rules, probability coordinates, interval functions, definitions and contextual interpretations | Exercise-specific content | Document content macros; never universal helpers | Probability example demonstrates five logical groups |
| Diagonal corner cell in Q2 addition table | Exercise-specific mathematical table notation | Remains document content, not a dependency connector | Inventory; no generic corner helper needed |
| Exact page count, clearpages, 26/36-baseline reservations, 8/10cm summary reservations | Exercise-specific pagination | Do not promote; use small openings and measured group budgets | Guide; inspect each generated key |

## Conflicts resolved

- Replace request-only summaries with a default full-key summary, omittable explicitly.
- Replace verbose task subsections and old CreditDescription/varwidth rubric contract with neutral task headings and distinct gray wrapping rubric frames. Keep proposed status explicit in marking policy (even when heading is Partial credit); official allocations retain official status.
- Keep result-box placement task-appropriate; there is no all-results-first rule.
- Structural/dependency connectors retain orthogonal routing. Curved midpoint arrows are a narrowly authorized PMF--CDF mathematical correspondence exception; their reading text describes curves.
- Canonical content lives once in plain document macros, invoked inside required boxes and directly in summary. No arbitrary-TeX summary parser and no global frame-disable trick.
- Reference contexts, numerical data, USD, six questions, three tasks, criteria and normalization exclusions remain examples/configuration, never universal requirements.
