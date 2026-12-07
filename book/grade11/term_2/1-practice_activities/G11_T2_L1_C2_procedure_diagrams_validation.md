# C2 procedure maps and orthogonal routing — 7 December 2026

## Scope and changed delivery files

- `G11_T2_L1_C2_practice.tex`: 35 map placements, four orthogonal annotation leaders, and a practice-local invocation of the existing `HighlightViewerLongtableFix`.
- `G11_T2_L1_C2_practice.pdf`: matching enabled-highlight delivery PDF, published after final verification.
- `c2_support/C2_procedure_maps.tex`: C2 family declarations, stage identities and actual-data/symbolic renderings.
- `c2_support/practice_procedure_diagrams.tex`: byte-for-byte snapshot of the current portable v2.1 skill asset.
- This validation record.

Working builds, snapshots, logs, calculation evidence, source diff and images are retained under `tmp/c2-orthogonal-review/` at the repository root. Existing shared helpers, preambles, highlight definitions and neighboring documents were not edited by this task. Some neighboring files changed concurrently; those changes were left untouched. The directory-level v1 helper was hash-checked unchanged.

## Initial inventory and deployment

The starting C2 source contained **zero procedure-summary maps**, nine mathematical figures and four diagonal normal-tail annotation leaders. It loaded the exam/article preamble and the shared highlight renderer/registry. The included preamble supplies `QuestionsTasks`, `SectionProblemsTableOfContents`, `SectionProblemLink` and `secInicio`; their definitions and every existing invocation were preserved.

The existing directory-level `practice_procedure_diagrams.tex` was v1.0 and was not an input of C2. Rather than replace it, C2 inputs a private v2.1 snapshot through `c2_support/C2_procedure_maps.tex`. All new inputs are repository-relative. No skill-path lookup, externalization, shell escape or special asset search path is required. The snapshot declares TikZ, xcolor, amsmath, xparse, varwidth, and TikZ arrows.meta/positioning/calc.

The Grade 10 C3 reference's page 5, “Task 1 summary: shared states and induced distributions,” was inspected for visual calibration. Cards retain normal document type, natural heights, white fills and thin gray outlines. Single-case cards fit their content; parallel levels use aligned columns. No whole-map scaling, tiny fonts, negative spacing or oversized stage containers were introduced.

## Family, case and dependency inventory

| Family | Recognizable stages | Dependencies and cases |
| --- | --- | --- |
| `c2-estimate` | Identify quantities; Calculate SE; Choose the cutoff; Calculate MoE; State the interval; Check full width | Known population SD and sample size determine SE. Chosen confidence independently determines alpha, the two tail areas and the critical value. SE and the critical value combine at MoE. The observed sample mean locates the endpoints; the endpoints determine the interval and width. |
| `c2-coverage` | Read simulation evidence; Count covering intervals; Calculate observed coverage; Compare with nominal confidence | The known fixed simulation mean and endpoint evidence identify covering intervals. Covering count and total determine the finite-run rate. That rate is compared with the nominal percentage, giving absolute error in percentage points. |

Task 1 maps intentionally keep confidence settings separate from the SE calculation. Task 2 maps branch the shared mean/SE into one, two or three confidence-level columns, preserving each column to its endpoints and width. Task 3 maps use a separate denominator for each level; misses, grouped counts and nested categories are retained in the actual counting expressions.

The cycling investigations use the same stage identities in relevant subsets: SE; normal cutoff; interval; three nested confidence levels; five simulated intervals; two independent spread/sample-size comparisons; and confidence changes with SE carried unchanged. No numerical dependency from SE to the normal cutoff is asserted. In the last map each cutoff card explicitly carries the unchanged SE onward to MoE.

Forks and genuine joins have neutral junction dots. No unrelated structural flows cross in the delivered maps. A source-to-target arrow means that the source supplies quantities used or carried into the destination; it does not imply an unsupported causal claim.

## Required placements and explanation links

Every summary occurs after the corresponding written reasoning and before its original return navigation. Steps 1 and 3 of the comprehensive example have no original return arrows; their summaries occur before the next step's page break. No question statement or assessed task received a new solution.

| Map IDs | Exact source anchor and placement |
| --- | --- |
| `intro-estimate` | After `subsec:c2-cycling-example`, before its `secInicio` |
| `intro-coverage` | After `subsec:c2-coverage-example`, before its `secInicio` |
| `symbolic-estimate`, `symbolic-coverage` | After the written practice procedure and its units/reporting paragraph; before “Observed coverage and the fixed mean” |
| `cycling-se`, `cycling-cutoff`, `cycling-interval`, `cycling-levels`, `cycling-coverage`, `cycling-sensitivity`, `cycling-confidence` | After the full reasoning of comprehensive Steps 1 through 7, respectively |
| `c2-1-a`, `c2-1-b`, `c2-1-c` | After reasoning at `sol:c2-1-a`, `sol:c2-1-b`, `sol:c2-1-c` |
| `c2-2-a`, `c2-2-b`, `c2-2-c` | After reasoning at `sol:c2-2-a`, `sol:c2-2-b`, `sol:c2-2-c` |
| `c2-3-a`, `c2-3-b`, `c2-3-c` | After reasoning at `sol:c2-3-a`, `sol:c2-3-b`, `sol:c2-3-c` |
| `c2-compare-three-a`, `c2-compare-three-b`, `c2-compare-three-c` | After reasoning at the corresponding `sol:c2-compare-three-*` labels |
| `c2-advanced-a-a`, `c2-advanced-a-b`, `c2-advanced-a-c` | After reasoning at the corresponding `sol:c2-advanced-a-*` labels |
| `c2-advanced-b-a`, `c2-advanced-b-b`, `c2-advanced-b-c` | After reasoning at the corresponding `sol:c2-advanced-b-*` labels |
| `c2-advanced-c-a`, `c2-advanced-c-b`, `c2-advanced-c-c` | After reasoning at the corresponding `sol:c2-advanced-c-*` labels |
| `c2-advanced-d-a`, `c2-advanced-d-b`, `c2-advanced-d-c` | After reasoning at the corresponding `sol:c2-advanced-d-*` labels |

Detailed and worked estimate maps link back to the cycling interval explanation; coverage maps link back to the repeated-sampling explanation. Both symbolic maps also link to the new stable `subsec:c2-written-procedure` anchor. The two introductory minipage wrappers were opened into normal document flow so their full-size maps can paginate without enclosing the entire example in one oversized box.

## Structural connector check

The v2.1 `PPConnect` helper routes through a midpoint channel between opposing cardinal ports and forces sharp bends. All explicit `PPRoute` branches/joins use cardinal anchors, projection coordinates and reserved inter-row channels. The sample-mean correspondence into the endpoint card uses east-to-west ports with an orthogonal corridor. Structural lines use miter joins; rounded card corners do not affect connector geometry.

The four normal-tail leaders depart vertically from south anchors, turn along the reserved axis-height 0.065 channel, then enter the tail vertically at the original mathematical target. Their targets and the normal curves were not altered.

The canonical PDF shaft inspector checks transformed gray!75 stroke paths, including entry/exit segments. It excludes filled arrowheads, rounded card borders and mathematical plot strokes. Arrowheads, label clearance, highlights and genuine-junction semantics also require and received rendered inspection; the automated path audit alone is not an overlap detector.

## Mathematical, source and assessment checks

- All original labels remain in their original order; all original task/solution navigation remains intact.
- Every original `addplot` command is byte-identical to the starting source. Existing prose, givens, formulas, results, criterion wording, answer options and worked reasoning were preserved.
- There are 35 unique invocations and definitions, including exactly one actual-value summary after each of the 24 task solutions.
- Decimal arithmetic independently checked 18 interval cases: SE, critical-value multiplication, both endpoints and full width. Those values were checked against the original source.
- Exact fractions were used for coverage and absolute percentage-point differences. The reported 99% cycling width was checked as 45.15 − 34.85 = 10.30 minutes. The parcel subgroups were checked as 9/10 and 14/15, preserving their finite-run interpretation.
- Semantic macros and the delivered highlight toggle were retained. No new mathematical color meanings were assigned. Counts remain coverage evidence; confidence and percentage-point error retain their separate roles.

## Build, render and navigation checks

The full practice was built from its source directory with `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error`, using the isolated `tmp/c2-orthogonal-review/enabled/` output directory. Latexmk finished with all targets up to date: **96 pages**. The final log has no errors, infinite-shrink diagnostics, overfull boxes, missing glyphs, undefined references, duplicate targets or unsettled-reference requests. Sixteen underfull alignment diagnostics remain in the unchanged four-column information tables; their ragged paragraphs, blank cells and continued rows were inspected and fit without clipping.

The earlier longtable infinite-shrink diagnostic was also present in a pre-task archived C2 build. The existing registry's `HighlightViewerLongtableFix` was reused at this practice's preamble level, replacing the infinite-shrink footer glue with the repository's existing finite-shrink compatibility behavior. This repairs the actual output routine rather than suppressing diagnostics. It does not edit the shared helper or its other consumers.

| Check | Actual evidence/result |
| --- | --- |
| Full-document enabled rendering | All 96 pages rendered at 110 dpi and inspected using 24 four-page sheets, with individual page checks for close footer/navigation clearances. All 35 integrated maps were also inspected at reading size in the actual-preamble snapshot. |
| Required map placements | PDF pages 4, 5, 9, 10, 12, 13, 14, 16, 18, 20, 22, 26, 28, 30, 33, 36, 39, 42, 44, 46, 50, 54, 57, 61, 63, 66, 69, 72, 75, 79, 81, 84, 88, 92, 96. `integrated-map-pages.json` pairs every map ID with its exact source line and PDF page. |
| Highlight-disabled rendering | An isolated local snapshot uses the actual practice preamble, semantic renderer, C2 helper and copied declared preamble dependencies. All 37 pages—35 maps plus the two annotation figures—were compiled to settled references, rendered and inspected individually. |
| Enabled snapshot and grayscale | The same 37 actual-content pages were compiled with highlights enabled, then rendered in color and grayscale at 110 dpi. Every page in both sets was inspected individually for all shaft segments, boundary-normal entry/exit, arrowheads, labels, junction dots, formula/highlight clearance and readable content. |
| Toggle content retention | All visible quantities, symbols, values, units and interpretation survive both settings. Raw extraction differences were limited to PDF font encodings of radicals and large parentheses; these glyphs were visually checked. No semantic content disappeared. |
| PDF structural-path audit | Full enabled PDF, enabled snapshot and disabled snapshot each contain **144 canonical shaft strokes / 432 segments / zero diagonal or curve violations**. The gray!75 auditor covers the actual map shafts and the four annotation leaders, including entry/exit. Filled arrowheads and other visual-clearance properties were inspected separately. |
| Native routing fixtures | Four pages per enabled/disabled mode, plus four grayscale pages, all inspected. The fixture builder compiled twice per mode, settled references, checked portability and found 64 shaft segments with zero violations per mode. It exercises a sequence, unequal cards, fork/join, exterior feedback, horizontal ports and crossing-versus-junction semantics. |
| PDF navigation | **198 named destinations and 292 internal links**, all valid. Every Arabic aux label matched its physical destination page; zero skipped labels and zero navigation errors. Contents, example links, written-procedure links, task-to-solution links and all return-arrow patterns were checked against the rendered destination headings. |
| Source/delivery identity | Root source and both C2 support files were hash-checked unchanged after the final build and inspections. The delivered PDF is copied byte-for-byte from the successfully built and inspected enabled PDF. |

Evidence files include `navigation-report.json`, `full-shaft-audit.json`, `enabled-snapshot-shaft-audit.json`, `disabled-shaft-audit.json`, `content-checks.json`, `variant-checks.json`, `integrated-map-pages.json`, the final source hashes, and all rendered pages. The isolated snapshots' `.fls` files confirm their local copied dependencies; they do not resolve assets through the skill tree.

## Preserved source issue outside the diagram change

The existing Task 1 instructions request the Type groups “Population parameters,” “Sample statistics” and “Procedure Settings.” Several existing solution-table Type cells instead expand registry **definitions**, including the population-mean, simulation-mean, alpha and tail-area rows (for example, PDF pages 25–26). This mismatch predates this task and was left unchanged under the explicit content/structure preservation scope. It is a remaining content issue, not a connector or rendering failure.

## Genuine mathematical-geometry conflict

Five existing figures contain essential nonorthogonal mathematical geometry: the normal-density curve under “Choosing the critical value,” the Step 2 normal-density curve (E), the Step 6 sloping population-spread graph (B), the Step 6 inverse-square-root sample-size curve (D), and the Step 7 inverse-normal confidence curve (C).

These are authentic mathematical plots, not structural connectors. They were retained unchanged and not staircased. They remain the explicit conflict with any literal ban extending to *all* visible sloping/curved lines. Structural shafts and annotation leaders are subject to, and checked against, the strict orthogonal rule. The remaining four interval figures use their original data and geometry as well.

## Reused validation assets

The current skill fixture builder, PDF connector-path inspector, PDF review renderer and PDF navigation inspector were reused. No new general-purpose validator or shared skill asset was created or changed; the temporary calculation and preservation checks contain only this activity's expectations.
