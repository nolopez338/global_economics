# C4 orthogonal procedure diagrams — validation

Validated 7 December 2026 with the current `math-summary-diagrams-home-practice` and `update-latex-complete` skills and their routing, deployment and verification resources.

## Changed delivery files

- [Activity source](G10_T2_L1_C4_practice_activity.tex): one explanatory sentence identifying genuine shared-input fork dots; mathematical content and navigation preserved.
- [Map definitions](G10_T2_L1_C4_practice_maps.tex): updated the existing routes in place, including explicit fork corridors and junction dots; uses only C4-specific support.
- [C4-specific helper](G10_T2_L1_C4_procedure_diagrams.tex): exact canonical v2.1 snapshot, replacing its unused v2.0 snapshot.
- [Matching enabled PDF](G10_T2_L1_C4_practice_activity.pdf): 118 US Letter pages, original highlight setting retained.
- This validation record, replacing the obsolete 47-map inventory with the current 22-map inventory.

## Diagram and helper inventory

There are **22 existing maps**: four detailed introductory maps, two reusable symbolic maps and 16 actual-value compact summaries. No required placement is missing; no map or map invocation was added or duplicated. All 198 stage-card contents, row declarations and four graph-node contents remain unchanged.

| Family | Stages and genuine dependencies | Cases |
| --- | --- | --- |
| Model | M1 trials/count → M2 shared count masses → M3 value maps → M4 ordered distributions → M5 strict losses | Shared masses fork into two or three monetary plans. Symbolic branches distinguish increasing/decreasing rules, keeping values attached to their probabilities. |
| Expectation | E1 fixed rules/count mean → E2 initial expectations → E3 vary only p → E4 each plan’s own zero/signs → E5 graph/interpretation checks | Each monetary plan retains its own column and coefficients. Two detailed introductory maps also connect checks to paired genuine expectation graphs. No cross-plan joins or unsupported independence claims. |

The root inputs `G10_T2_L1_C4_practice_maps.tex`. That file formerly loaded shared `practice_procedure_diagrams_v2.tex` (v2.0), whose `PPConnect` used direct `to` edges. It now loads the C4-specific helper. The shared v1 and v2 deployments remain byte-identical to the starting copies. The C4-specific helper has only this activity’s map file as its classroom consumer. No absolute skill path, special TEXINPUTS, network, shell escape or externalization was introduced.

## Required placement coverage

Detailed maps follow the corresponding introductory worked reasoning, compact maps follow every Task 1/Task 2 worked solution before its original return navigation, and symbolic maps follow the reusable written steps. Introductory explanations remain at `ex:intro-one` and `ex:intro-two` (PDF pages 4 and 18); the notation/procedure section begins at page 32, with written reusable steps on pages 34 and 36. Symbolic maps link back to the detailed introductions; compact maps retain their explanatory/procedure links.

| Existing macro | Stable insertion anchor | Enabled / disabled PDF page |
| --- | --- | --- |
| `CFourArtDetailedModel` | `c4-map-art-detailed-model` | 12 / 12 |
| `CFourArtDetailedExpectation` | `c4-map-art-detailed-expectation` | 16 / 16 |
| `CFourArtModel` | `c4-map-art-model` | 13 / 13 |
| `CFourArtExpectation` | `c4-map-art-expectation` | 17 / 17 |
| `CFourInternetDetailedModel` | `c4-map-internet-detailed-model` | 26 / 26 |
| `CFourInternetDetailedExpectation` | `c4-map-internet-detailed-expectation` | 30 / 30 |
| `CFourInternetModel` | `c4-map-internet-model` | 27 / 27 |
| `CFourInternetExpectation` | `c4-map-internet-expectation` | 31 / 31 |
| `CFourInventoryModel` | `c4-map-inventory-model` | 46 / 46 |
| `CFourInventoryExpectation` | `c4-map-inventory-expectation` | 49 / 49 |
| `CFourCoffeeModel` | `c4-map-coffee-model` | 58 / 58 |
| `CFourCoffeeExpectation` | `c4-map-coffee-expectation` | 61 / 61 |
| `CFourEnergyModel` | `c4-map-energy-model` | 70 / 70 |
| `CFourEnergyExpectation` | `c4-map-energy-expectation` | 73 / 73 |
| `CFourManufacturingModel` | `c4-map-manufacturing-model` | 82 / 82 |
| `CFourManufacturingExpectation` | `c4-map-manufacturing-expectation` | 85 / 85 |
| `CFourRestaurantModel` | `c4-map-restaurant-model` | 96 / 96 |
| `CFourRestaurantExpectation` | `c4-map-restaurant-expectation` | 101 / 101 |
| `CFourAgricultureModel` | `c4-map-agriculture-model` | 112 / 112 |
| `CFourAgricultureExpectation` | `c4-map-agriculture-expectation` | 117 / 117 |
| `CFourSymbolicModel` | `c4-symbolic-model` | 35 / 35 |
| `CFourSymbolicExpectation` | `c4-symbolic-expectation` | 37 / 37 |

## Connector geometry check

Every sequential edge uses opposing cardinal ports and explicit projected midpoint waypoints. Shared-input forks leave south, turn into a reserved horizontal channel 2 mm below the shared card, and enter the target at north; row gaps are at least 4 mm. Small neutral dots mark genuine reuse junctions. Case-column edges stay within their own unobstructed corridors. No unrelated crossings, feedback routes, annotation leaders or joins occur in this activity.

The starting PDF contained 180 structural strokes with **44 diagonal violations**. Both final variants contain **180 strokes / 540 transformed line segments, zero diagonal or curved shaft violations**, including entry and exit segments. The existing PDF path inspector audits the canonical gray shaft strokes, excluding filled arrowheads, card borders, junction dots and mathematical graphs. Source review found no additional noncanonical structural routes. Visual inspection separately checked complete paths, sharp bends, boundary-normal ports, arrowheads, dots and clearance from mathematics, highlights, headings and labels. Magnified entry/fork crops confirmed the small straight edge and junction geometry. No scaling, tiny type, negative spacing or rounded connector bends were introduced.

## Mathematical and source checks

Compared with the task’s starting copies: all equations, card/row/graph contents, labels, links, map calls, criterion wording, questions, worked reasoning, semantic wrappers, highlight toggle, four main sections and return-navigation calls are preserved. The root’s sole content addition is the fork-dot explanation on page 11. Independent/assessed work was not newly solved.

Exact rational checks covered all eight binomial models and 18 monetary plans: PMF normalization and mass numerators; count and monetary CDF numerators; ordered value–mass correspondence for increasing/decreasing rules; all eight requested count-event fractions and rounding; all 18 strict-loss fractions and rounding; displayed initial expectations, weighted means, break-even roots, endpoint values and zero substitutions. Strict losses exclude zero USD; p=0/1 endpoint distributions and sign directions remain intact.

## Compilation and navigation check

Built from the activity directory with `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error` and isolated output directories under `tmp/c4-orthogonal-20261207`. Both variants converged; the enabled build completed its reference-settling pass. Both final logs have no errors, undefined references, duplicate destinations, missing glyphs, overfull/underfull boxes or library warnings.

Both PDFs have 118 pages and 235 named destinations. All 58 aux-bound source labels resolve. Internal links: **265 enabled / 264 disabled**, all valid; wrapping can split one visible link into multiple annotations. Contents, examples, symbolic/detailed explanation links, task/solution links, problem lists and return arrows retain their targets.

## Enabled render check

Rendered every final page at 100 dpi using the existing PDF review renderer. All 118 baseline enabled pages were reviewed on numbered contact sheets, and a zero-tolerance final pixel comparison confirmed **95 pages unchanged**. The only changed pages are page 11 and all 22 diagram pages listed above. All 23 changed final pages were inspected individually at normal reading size; every affected diagram’s complete routes, arrowheads, labels, cards, highlights and graph connections fit clearly.

The final PDF retains normal document-size type and the reference’s white compact cards with thin gray frames. The specified visual authority, C3 page 5 “Task 1 summary: shared states and induced distributions,” was inspected before accepting the layout.

## Disabled render check

Compiled an isolated copy with the actual `GTenHighlightsfalse` switch before the palette-dependent graph definitions. Rendered all 118 pages at 100 dpi, reviewed all 14 contact sheets, and inspected every one of the 22 diagram pages individually. Complete notation, values, case names, formulas, units, graph data and dependencies remain visible; routes and arrowheads retain clearance independently of highlight padding.

## Grayscale render check

Rendered the final enabled PDF in grayscale. Inspected every one of the 22 diagram pages individually at 100 dpi. Content, case identities, arrow directions, fork dots and borders remain understandable without color distinctions; no connector touches mathematical content or highlight regions. This is a digital render review, not a physical printer proof.

## Isolated support and mathematical-geometry cases

The current native routing fixtures compiled to four pages in each highlight mode with settled references and clean diagnostics. Both shaft audits passed (64 segments per variant). All four fixture pages were inspected in enabled, disabled and grayscale modes, including sequence, unequal-card fork/join, exterior feedback, horizontal ports, and crossings distinguished from junctions. The fixture builder also verified portable local asset lookup.

A separate two-page actual-scaffold case preserved increasing and decreasing examples from `BreakEvenGraph` and `CFourMeanGraph`; both builds converged and all pages were inspected in enabled, disabled and grayscale modes. It explicitly records the genuine mathematical slope conflict without a staircase substitution.

## Genuine mathematical slope conflicts and remaining limits

The **18 original individual expectation graphs plus four detailed introductory mini-plots** genuinely slope with trial success probability. Their straight-line geometry, signs, endpoints, units and exact roots are unchanged. These remain an explicit conflict with a literal prohibition extending to mathematical graphs; they are preserved as requested. No structural connector conflict or unperformed requested variant check remains.

## Isolation, evidence and validation assets

The C4-specific helper SHA-256 is `AD6C1C3A7CBDE28E521837A5E622E69FBF89661881397FFBE64E3ACAD3405605`, matching the canonical v2.1 asset. Shared deployment hashes stayed unchanged. Concurrent edits to neighboring sources were observed and left untouched, so no claim is made that all neighboring sources stayed byte-identical. This task’s delivery-file writes are confined to the five files listed above.

Builds, source snapshots, numerical inventory, path/link audits, renderings, comparison report and magnified crops are retained under `tmp/c4-orthogonal-20261207`. Existing fixture, path-inspection, PDF rendering, comparison and link-inspection helpers were reused. No new general-purpose validation asset was required or added. Disabled and grayscale outputs are review artifacts only.
