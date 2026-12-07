# C1 procedure-diagram update — 2026-12-07

## Changed files and isolation

- `G10_T2_L1_C1_practice_activity.tex`: one local diagram input; two introduction invocations, four symbolic maps through one invocation, and thirty worked-stage summary invocations. Return navigation and the notation heading are kept with their associated material. The infinite-model contextual table has a deliberate row boundary and a locally scoped compatibility call.
- `G10_T2_L1_C1_procedure_diagrams.tex`: C1-only family declarations, map content, marked forks, and explicit opt-in to the existing bounded longtable-footer helper for this document's continued tables.
- `c1_support/practice_procedure_diagrams.tex`: byte-identical snapshot of the current canonical version 2.1 library. Only C1 inputs this snapshot.
- `G10_T2_L1_C1_practice_activity.pdf`: matching enabled PDF; delivery checks recorded below.
- This validation record.

No shared preamble, highlight renderer, registry, graph helper, older diagram snapshot, skill file, or neighboring classroom source/PDF was edited by this task. Reused validation tools were not changed. Task-specific arithmetic, placement checks, logs and images are in `tmp/g10-c1-orthogonal-20261207-9f73/` at the repository root.

## Initial inventory and required coverage

There were **no procedure-summary diagrams or procedure-library inputs** in the target. Existing graphics were 11 outcome-probability graphs, 12 outcome-value graphs and 14 PMF graphs, supplied by `graphs/G10_T2_bar_graphs.tex`; these 37 graph calls remain unchanged. The input preamble is the shared 11-point article scaffold, with the existing coordinated highlight registry, marker padding, graph wrappers, task navigation and solution-stage macros.

The source directory already contained `practice_procedure_diagrams.tex` (v1) and `practice_procedure_diagrams_v2.tex` (v2.0, consumed by C4). Neither was overwritten or migrated. The current library was deployed under the target-only `c1_support/` directory.

The update integrates **36 maps**: 2 detailed introductory maps, 4 symbolic maps, and 30 summaries across 10 already-worked problems. The first missing-mass and stopping-sequence extensions also receive detailed exposition in their first worked-stage maps. No summaries or answers were inserted into attempt prompts or blank guided tables.

## Families, cases and dependencies

| Family | Recognizable stages | Cases and dependency structure |
| --- | --- | --- |
| `c1-given` | Identify outcomes → define/map/support → group/check PMF → select/add/interpret | Payment outcomes; abstract grouping and its three financial versions; payment-method follow-up; delivery bonus and indicator. One shared outcome/mapping input forks to separate variable PMFs in the introductory map. |
| `c1-independent` | Multiply within an ordered outcome → define/map/support → group/check PMF → select/add/interpret | Three visitors at purchase probability 0.4 and two visitors at probability 1/2. Products belong within sequences; sums combine mutually exclusive sequences. Count/revenue masses correspond; the first-position indicator groups separately. |
| `c1-normalization` | Identify exhaustive categories → solve missing mass/common scale → ordinary mapping/PMF/event stages | Daily claims (`q=0.2`); investment (`q=0.3`, rejecting 0.4); finite weights (`c=1/6`). Normalization genuinely precedes substitution of known probabilities. |
| `c1-waiting` | Identify stopping sequences → count through first success → check infinite PMF by partial sums → select/add/interpret | Infinite abstract model and calls/quotes/invoice versions; calls follow-up. Sequence length maps to the attempt count; partial sums approach 1. Exact durations remain separate continuous measurements with no invented distribution. |

The two three-column introductory forks are true shared-input dependencies, explicitly explained and marked with neutral junction dots. Other target maps are sequential chains. No unrelated crossings, feedback paths or annotation leaders were needed; no false joins were introduced.

## Exact insertion anchors and navigation

| Placement | Invocation / anchor |
| --- | --- |
| After Example 1's written explanation and quick check; before its existing return navigation | `\COneIntroGiven`; `map:c1-intro-given`; linked to `map:c1-symbolic-given` and the existing payment example. |
| After Example 2's tables, written explanation and quick check; before return navigation | `\COneIntroIndependent`; `map:c1-intro-independent`; linked to `map:c1-symbolic-independent` and the existing three-visitor example. |
| After all three written practice-procedure steps; before return navigation | `\COneSymbolicMaps`; `map:c1-symbolic-given`, `map:c1-symbolic-independent`, `map:c1-symbolic-normalization`, `map:c1-symbolic-waiting`. These return to their detailed explanations; normalization/waiting also link to the corresponding worked extension. |
| After each existing `\solutiontask` reasoning block and its graphs, before the original `\secInicio` | Macro families below, with `One`, `Two`, `Three` for Tasks 1–3. |

| Existing worked problem | Summary macro prefix | Stable map-label suffixes |
| --- | --- | --- |
| Introductory grouping problem | `\COneGrouping` | `grouping-1`, `grouping-2`, `grouping-3` |
| Payment methods and a fee | `\COnePayment` | `payment-1`, `payment-2`, `payment-3` |
| Daily insurance claims | `\COneClaims` | `claims-1`, `claims-2`, `claims-3` |
| Investment missing mass | `\COneInvestment` | `investment-1`, `investment-2`, `investment-3` |
| School sale | `\COneSale` | `sale-1`, `sale-2`, `sale-3` |
| Notebook buyers | `\COneNotebooks` | `notebooks-1`, `notebooks-2`, `notebooks-3` |
| Advanced finite model | `\COneFinite` | `finite-1`, `finite-2`, `finite-3` |
| Advanced infinite model | `\COneInfinite` | `infinite-1`, `infinite-2`, `infinite-3` |
| Calls until a sale | `\COneCalls` | `calls-1`, `calls-2`, `calls-3` |
| Delivery records | `\COneDelivery` | `delivery-1`, `delivery-2`, `delivery-3` |

All suffixes have prefix `map:c1-`; corresponding `mapend:c1-` anchors delimit the reviewed regions. Original task, solution, subsection, group and contents labels are retained. Existing criterion wording, task order, variables, units, tables, questions and solution visibility are preserved.

## Mathematical and semantic checks

Independent exact-fraction checks confirm the three-visitor count masses `0.216, 0.432, 0.288, 0.064`, indicator masses `0.6, 0.4`, the two-visitor masses `1/4, 1/2, 1/4`, all normalization results, and all requested event probabilities. Waiting counts retain `255/256` displayed probability and `1/256` omitted tail after eight terms; the events through/after three attempts are `7/8` and `1/8`. Bonus/indicator grouping retains masses `0.7, 0.3` and the negative USD bonus.

The maps reuse `GTenHLValue`, `GTenHLSecond`, `GTenHLThird`, `GTenHLOutcome`, `GTenHLProbability` and `GTenHLParameter`. They add no mathematical color meanings. Relations, operators and line breaks remain outside highlight wrappers. Unknown parameters and subsequently substituted known masses remain distinguished. Variable values, probabilities, case names and units are written explicitly and survive disabling highlights.

## Connector validation

Every target shaft is emitted through the current `PPConnect` midpoint-channel implementation with south/north cardinal ports, sharp corners and row corridors. Consecutive waypoint coordinates share x or y, including departures and arrivals. Fork routes use one intentional shared channel; no edge crosses an intervening card, formula, highlight, graph or label. Arrowheads retain boundary clearance.

The canonical isolated fixture builder was compiled twice per setting and audited: 64 connector segments per setting, zero violations. Its four pages per setting were inspected enabled, disabled and grayscale, including unequal cards, true forks/joins, lateral ports, exterior feedback and crossing-versus-junction examples. These synthetic fixtures supplement the actual full-document renderer checks below.

## Enabled render

Passed. The delivered highlight setting remains enabled. The final 47-page PDF was rendered with Poppler at 110 dpi. Every page was inspected through eight numbered contact sheets, with full-page inspection of dense/suspect regions and all 36 maps inspected in normal-size labeled crops. Card contents, headings, highlights, shaft entry/exit segments, arrowheads, branch channels and navigation have clearance. No diagram is split across pages.

Actual-document PDF path audit: **46 shaft strokes, 138 segments, zero diagonal or curved segments**. This audit examines canonical neutral shaft ink; filled arrowheads, card borders, labels and mathematical graphics were checked visually rather than misclassified as shaft strokes.

## Disabled render

Passed. The actual repository `GTenHighlightsfalse` toggle was enabled in an isolated temporary source; the delivered source setting was retained. All 44 pages were rendered with PDFium at 110 dpi and inspected, with Poppler spot checks where thumbnail/PDFium title clipping looked suspect. The full-size independent render confirmed intact titles. The final notation-heading correction changed only pages 6–7; these were re-inspected, and all other rendered page images were hash-identical to the inspected version.

Every map was separately inspected with highlights disabled. Names, notation, probabilities, values, units and dependencies remain present. Actual-document path audit: **46 shaft strokes, 138 segments, zero violations**. All 36 maps remain indivisible.

## Grayscale render

Passed. All 47 enabled-PDF pages were rendered in grayscale with Poppler at 110 dpi. Every one of the 36 map regions was inspected, including each entry/exit shaft segment, bend, arrowhead, fork and its junction marker. Thin neutral borders and arrows remain distinguishable; labels, units and mathematical relationships do not rely on color.

Review evidence comprises 108 labeled map crops (36 × three settings), the six introductory/symbolic maps viewed separately in each setting, and ten labeled worked-problem collages containing all thirty stage summaries in all settings. `diagram-regions.json` records the exact physical pages and crop boundaries for both highlight settings.

## Build diagnostics and PDF navigation

Passed. Builds use pdfLaTeX through latexmk from the source directory with isolated output directories and ordinary relative inputs. References and contents settled; latexmk reports all targets up to date. Both final LaTeX logs have **no errors, undefined references, rerun requests, overfull/underfull boxes, missing glyphs or package warnings**. The continued-table infinite-shrink diagnostic was eliminated through the existing C1-only compatibility opt-in; no diagnostics were suppressed.

The existing PDF navigation inspector resolved **351 internal links in each setting**, checked every available aux label/page binding, and reported zero errors and zero skipped labels. Named destinations: 194 enabled and 191 disabled, including physical-page destinations. The new detailed/symbolic links agree with the source's example/procedure/extension anchors; all original task/solution/return patterns remain intact.

No special asset search path, shell escape, externalization or network dependency was introduced. The current neutral library's canonical and deployed snapshot SHA-256 is `AD6C1C3A7CBDE28E521837A5E622E69FBF89661881397FFBE64E3ACAD3405605`.

## Unresolved conflicts and limits

No genuine sloping mathematical graph was found: the retained mathematical graphics are discrete bar charts. No graph was staircased, rotated, omitted or otherwise altered to satisfy structural routing. **No unresolved routing, layout, mathematical or navigation conflict remains in the changed material.**

The PDF path checker verifies the selected neutral shaft palette, not arbitrary drawing palettes or obstacle avoidance. Rendered inspection supplies the clearance, reading-order and arrowhead evidence; neither the library nor the automated checks claim automatic obstacle routing or universal overlap detection. No new general-purpose validation asset was needed.
