# C4 orthogonal procedure diagrams — review draft

Review date: 7 December 2026. Enabled build and final rendering review pending.

## Existing diagram and helper inventory

The live source contains 22 maps: four detailed introductory maps, two reusable symbolic maps, and 16 actual-value compact summaries. All required placements already exist; no map was added or duplicated. The earlier validation record described an obsolete 47-map version.

- Model family M1–M5: trials/count → shared count masses → per-plan value maps → ordered distributions → strict losses. Shared masses fork into two or three plans; alternatives stay separate. Increasing/decreasing symbolic cases retain the sign of the monetary slope.
- Expectation family E1–E5: fixed rules/count mean → initial expectations → varying only p → each plan’s own zero/signs → graph/interpretation checks. The two detailed introductory maps also link checks to paired genuine line graphs.
- The root inputs G10_T2_L1_C4_practice_maps.tex. It formerly loaded shared practice_procedure_diagrams_v2.tex (v2.0); its PPConnect used direct `to` edges. The unused C4-specific helper was also v2.0. The separate v1 helper is outside this input chain.
- C4 now loads its own G10_T2_L1_C4_procedure_diagrams.tex, an exact v2.1 canonical snapshot. The shared v1/v2 deployments were not edited. No other classroom source consumes this C4-specific helper.

## Placement anchors

Detailed maps follow the corresponding introductory reasoning; symbolic maps follow the written reusable procedure and link back to both detailed examples. Each compact summary follows its Task 1 or Task 2 reasoning and precedes the original return navigation.

| Macro | Stable anchor | Disabled PDF page |
| --- | --- | --- |
| `CFourArtDetailedModel` | `c4-map-art-detailed-model` | 12 |
| `CFourArtDetailedExpectation` | `c4-map-art-detailed-expectation` | 16 |
| `CFourArtModel` | `c4-map-art-model` | 13 |
| `CFourArtExpectation` | `c4-map-art-expectation` | 17 |
| `CFourInternetDetailedModel` | `c4-map-internet-detailed-model` | 26 |
| `CFourInternetDetailedExpectation` | `c4-map-internet-detailed-expectation` | 30 |
| `CFourInternetModel` | `c4-map-internet-model` | 27 |
| `CFourInternetExpectation` | `c4-map-internet-expectation` | 31 |
| `CFourInventoryModel` | `c4-map-inventory-model` | 46 |
| `CFourInventoryExpectation` | `c4-map-inventory-expectation` | 49 |
| `CFourCoffeeModel` | `c4-map-coffee-model` | 58 |
| `CFourCoffeeExpectation` | `c4-map-coffee-expectation` | 61 |
| `CFourEnergyModel` | `c4-map-energy-model` | 70 |
| `CFourEnergyExpectation` | `c4-map-energy-expectation` | 73 |
| `CFourManufacturingModel` | `c4-map-manufacturing-model` | 82 |
| `CFourManufacturingExpectation` | `c4-map-manufacturing-expectation` | 85 |
| `CFourRestaurantModel` | `c4-map-restaurant-model` | 96 |
| `CFourRestaurantExpectation` | `c4-map-restaurant-expectation` | 101 |
| `CFourAgricultureModel` | `c4-map-agriculture-model` | 112 |
| `CFourAgricultureExpectation` | `c4-map-agriculture-expectation` | 117 |
| `CFourSymbolicModel` | `c4-symbolic-model` | 35 |
| `CFourSymbolicExpectation` | `c4-symbolic-expectation` | 37 |

## Routing changes

PPConnect now uses only cardinal ports and projected midpoint corridors with sharp corners. Each shared-input branch uses an explicit south departure, a horizontal channel 2 mm below the card, and north entry to the target; this lies within the reserved row gap (at least 4 mm). A small neutral dot identifies the genuine reuse fork. Sequential edges stay within their own case columns. No unrelated crossings, annotation leaders, feedback routes or joins occur in this activity. Filled arrowheads and junction dots are distinct from structural shafts. No graph was staircased.

## Mathematical and preservation checks

All existing card/row/graph contents, all labels and example links, all map calls, semantic wrappers, toggles, criteria, questions, worked reasoning and return navigation are preserved against the starting copies. The root source adds only the sentence explaining the fork dot. Exact-rational checks cover all eight numerical models and 18 plans: PMF normalization, M2 mass/CDF numerators, weighted expectations, roots, endpoints and strict-loss masses. No independent or assessed solutions were added.

## Completed checks and pending checks

- Disabled full-document build: latexmk converged, 118 US Letter pages, no final errors, warnings, overfull/underfull boxes, unresolved references or missing glyphs. All 264 internal links and all aux-bound labels resolve.
- Disabled shaft audit: 180 strokes, 540 transformed segments, zero diagonal or curve violations. Starting PDF: 180 strokes, 180 segments, 44 diagonal violations.
- Disabled review: all 118 pages reviewed on numbered contact sheets; all 22 map pages independently inspected at 100 dpi, including complete exits, bends, junctions, entries and arrowheads.
- Canonical native fixtures: enabled/disabled builds settled, four pages each; 64 segments per variant, zero shaft violations. All four pages inspected in enabled, disabled and grayscale modes, including unequal cards, genuine join, feedback, horizontal ports, and crossings versus junctions.
- Visual authority: inspected C3 page 5, “Task 1 summary: shared states and induced distributions.”
- Enabled document build and final enabled/grayscale review pending.

## Genuine mathematical slope conflicts

All 18 individual BreakEvenGraph expectation plots and the four line plots inside the two detailed introductory expectation maps genuinely slope with the trial probability. Their endpoints, roots, slope signs and straight-line geometry remain unchanged. They conflict with a literal ban covering mathematical graphs, but are required mathematical content; no staircase substitution was made. The structural-connector contract is applied separately and strictly.

## Isolation and evidence

Builds and evidence stay in tmp/c4-orthogonal-20261207. Shared helper hashes remain unchanged. Concurrent edits to neighboring C1/C2/C3/C5 sources were observed and left untouched; a claim that all neighboring files stayed byte-identical would be inaccurate. Our delivery-file writes are confined to the root C4 source, C4 map definitions, C4 helper, C4 PDF and this record. Existing validation helpers were reused; no new general-purpose validation asset was required.
