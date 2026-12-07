# C2 procedure-diagram update — 7 December 2026

## Changed delivery files

- [G10_T2_L1_C2_practice_activity.tex](G10_T2_L1_C2_practice_activity.tex): integrated maps, replaced curved correspondence shafts and routed annotation leaders.
- [G10_T2_L1_C2_practice_activity.pdf](G10_T2_L1_C2_practice_activity.pdf): matching inspected highlights-enabled PDF, 60 pages.
- [G10_T2_L1_C2_practice_maps.tex](G10_T2_L1_C2_practice_maps.tex): C2-only families, detailed/symbolic maps and task-specific summaries.
- [G10_T2_L1_C2_diagram_support.tex](G10_T2_L1_C2_diagram_support.tex): exact version 2.1 canonical library snapshot, separately named to isolate existing deployments.
- This validation report.

## Starting inventory and included helpers

The starting source contained no procedure-summary maps and did not input a procedure-map library. It contained twelve stacked PMF/CDF comparison figures with 53 calls to a curved midpoint-correspondence helper, twelve jump-label leaders, and a separate bars-to-stems demonstration. Existing mathematical graphs are discrete bars/stems and horizontal CDF steps; none requires genuine sloping mathematical geometry.

Read the current two requested skills and their routing, design/API, validation and full verification references. Calibrated the map hierarchy against the named C3 reference PDF page 5. Read the live preamble chain, navigation definitions, highlight renderer/roles and discrete bar helper. The shared inputs remain `preamble_exams.tex`, its inherited preambles, `highlights/highlights.tex`, `highlights/specific_highlights.tex`, and `graphs/G10_T2_bar_graphs.tex`.

The directory already held version 1.0 and 2.0 procedure-library snapshots. Neither was migrated or overwritten. The C4 consumer of version 2.0 remains separate. The new C2 input uses its own version 2.1 snapshot and no skill-path lookup, shell escape or network dependency.

## Families, cases and genuine dependencies

| Family/component | Stages and dependencies |
| --- | --- |
| PMF construction | Complete outcomes/probabilities and units → apply the justified model and full numerical value rule → group mutually exclusive outcomes sharing a value → verify nonnegative masses and total 1. |
| CDF construction | Sort supported values with their masses → accumulate numerical heights → assign real cutoff intervals with tails → check jumps, right-continuity and limits. Infinite support retains its recurrence and limiting argument. |
| Point-mass/CDF correspondence | A point mass corresponds to the same-size cumulative jump; the arrow expresses correspondence, not a new outcome or causal dependence. |
| SNS model-stage detail | Retain A/B/C memory → count surviving strings using the stated initial state → identify first completion. It preserves overlapping attempts. |
| Reserve model-stage detail | Define the minimum reserve event → reversible first-visit swap → identify the terminal counting target → later count images and subtract nested tails. |

The payment introduction keeps cash and cards in parallel, then combines their masses only in the total-mass check. Its join is marked with a neutral dot. Other maps retain actual values, substitutions and units for each case; counting, conditional mixture, independent decisions, fixed costs, bonuses, waivers and caps stay in their own model calculations.

## Required placements

43 new maps: two detailed introductory maps, two symbolic procedure maps, 24 task-completion summaries, thirteen representation/correspondence summaries, and two intermediate summaries. Existing comparison figures were updated in place rather than duplicated. All worked summaries precede the existing return navigation. No independent or assessed task was solved.

| Introduction/procedure anchor | Root source line | Enabled PDF page | Disabled PDF page |
| --- | ---: | ---: | ---: |
| `\CTwoIntroPMF` | 127 | 3 | 3 |
| `\CTwoIntroCDF` | 134 | 4 | 3 |
| `\CTwoSymbolicMaps` | 315 | 12 | 11 |
| Second map inside `\CTwoSymbolicMaps` | 315 | 12 | 11 |

Detailed maps link to `map:ctwo-pmf-rule` / `map:ctwo-cdf-rule`; symbolic maps link back to `map:ctwo-pmf-intro` / `map:ctwo-cdf-intro`. The written two-task procedure and advanced model explanations remain linked.

| Worked case | PMF source line / enabled page | CDF source line / enabled page | Correspondence source line / enabled page |
| --- | --- | --- | --- |
| Payment fee | 151 / 5 | 168 / 6 | 248 / 8 |
| School shop fees | 355 / 14 | 374 / 15 | 418 / 16 |
| Bike late fees | 446 / 17 | 465 / 18 | 509 / 19 |
| Recycling payments | 545 / 20 | 566 / 21 | 614 / 22 |
| Daily claims | 649 / 23 | 670 / 24 | 718 / 25 |
| Notebook revenue | 767 / 27 | 790 / 28 | 838 / 29 |
| Signed investment | 886 / 31 | 911 / 32 | 963 / 33 |
| Promotional refund | 1000 / 35 | 1019 / 36 | 1063 / 37 |
| Fundraising payout | 1147 / 40 | 1173 / 41 | 1225 / 42 |
| Maintenance charge | 1308 / 45 | 1344 / 46 | 1400 / 47 |
| waiting for SNS | 1480 / 50 | 1523 / 51 | 1589 / 53 |
| Opening reserve | 1665 / 57 | 1713 / 59 | 1769 / 60 |

Additional anchors: `\CTwoStemSummary` at root line 208, `\CTwoCallsContinuation` at line 1437, and `\CTwoReserveContinuation` at line 1614. Every diagram's physical page is listed in the mode-specific `panels/inventory.json` review artifacts.

## Orthogonal connectors and clearance

The 53 existing correspondence shafts now each have horizontal exit, vertical corridor and horizontal entry segments, using a 4 mm lane to the right of their supported value. Paths force sharp corners and miter joins. The top axis title is placed above the plot, clear of these lanes. Jump annotations normally approach from the left. The small SNS jump uses a separate left-side corridor and explicit horizontal/vertical waypoints through unused plot space.

Procedure cards use cardinal anchors. Adjacent vertical/horizontal edges use the library's midpoint-channel routing. The introductory total-mass join uses explicit projections and a dot. Correspondence shafts cross axes/grid lines without junction dots; the explanatory prose identifies those crossings. There are no curves or rounded bends in structural paths. Card/highlight corners and filled arrowhead outlines retain their own visual shapes.

| PDF shaft audit | Stroke paths | Segments, including entry/exit | Violations |
| --- | ---: | ---: | ---: |
| enabled | 156 | 441 | 0 |
| disabled | 156 | 441 | 0 |

Used the existing `inspect_connector_paths.py` on the actual PDFs with the canonical gray!75 shaft ink. Its transformed-path check rejects diagonal segments and curve operators; it excludes filled arrowheads, card borders and mathematical graph strokes. Source review and reading-size image inspection separately checked complete routes, arrowheads, labels, highlights, card clearance and crossing/junction meaning. Automated path checks alone do not establish obstacle clearance.

## Compilation and navigation

Built from the activity directory with `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error`, using task-owned temporary output directories. Both final builds reached “All targets … are up-to-date”. Final logs contain no errors, undefined references, rerun requests, missing glyphs, package warnings or overfull/underfull boxes. A temporary interrupted build left an incomplete auxiliary file; it was discarded by using a fresh enabled build directory. It is not the delivered output.

- enabled: 60 pages; 130 named destinations; 259 internal links checked, zero navigation errors. Aux label/page bindings agree with physical destinations.
- disabled: 59 pages; 129 named destinations; 259 internal links checked, zero navigation errors. Aux label/page bindings agree with physical destinations.

Original section/subsection headings, source labels, worked-stage/task declarations, criterion wording and graph data were preserved. All original `addplot` commands and `GTenPMFGraph` calls compare exactly with the pre-task source snapshot. New summary links use distinct labels.

## Enabled, disabled and grayscale inspection

Rendered every page at 90 dpi using the existing PDF review renderer. Reviewed full-page contact sheets and dense pages, plus 55 individual diagram panels per mode at the original render scale (43 summary maps and twelve existing comparison figures). Inspected every structural entry, exit, shaft segment and bend in enabled, disabled and grayscale output. Mathematics, values, units, notes and dependencies remain present without highlights; stems versus steps and explicit labels remain distinguishable in grayscale. No font shrinking, whole-map scaling, negative-spacing repair or staircasing of mathematical graphs was introduced.

The canonical isolated routing fixtures were also compiled twice in enabled and disabled modes and inspected in grayscale: four pages per mode, with chain, unequal fork/join, same-side feedback, lateral ports, independent crossing and explicit junction cases. Each fixture PDF audit checked 64 shaft segments with zero violations. These synthetic fixtures supplement the actual repository-renderer document builds; they do not replace them.

Review artifacts are under `tmp/c2-orthogonal-review-20261207/`: final build logs/auxiliaries, connector-audit and navigation JSON, per-page renders, numbered diagram panels, mathematical checks and source/shared-input hashes. Only the matching enabled PDF is delivered beside the source.

## Mathematical and source checks

Verified eleven finite PMF totals and all corresponding CDF increments with exact fractions. Independently enumerated all 35 ticket selections, the sixteen conditional printer patterns with their mixture weights, all 252 balanced receipt/payment strings, and all S/N strings through length ten. Confirmed the hidden-condition equations, SNS recurrence/masses/survival remainder, reserve tail differences, cap aggregation and numerical interpretations. The original graph coordinates, uneven support spacing, endpoint conventions and infinite-support preview boundaries are unchanged.

## Support isolation and validation assets

This task wrote only the C2 source, its matching PDF, its two separately named support files, this report and task-owned temporary review artifacts. It did not edit shared preambles, registry mappings, graph helpers, existing library deployments or neighboring activities. The shared preamble checkpoint remained unchanged through the final builds. Neighboring C1/C3/C5 files changed concurrently outside this task; their drift is recorded separately in `mathematical-checks.json` and was left untouched.

Reused the current skill-owned render, navigation, fixture and path-inspection tools. No new general-purpose validation helper was created, so no validation-skill asset update was required. The temporary C2 math/panel/report scripts contain document-specific expectations.

## Unresolved conflicts

None. No genuine sloping mathematical graph occurs in the target. All structural routes are orthogonal; no mathematical graph was staircased, rotated, removed or numerically altered. All requested build and render modes were available and checked.
