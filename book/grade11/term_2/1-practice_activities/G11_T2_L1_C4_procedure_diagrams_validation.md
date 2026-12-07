# C4 procedure-diagram verification record

Updated 2026-12-07 for [the practice source](G11_T2_L1_C4_practice.tex) and its matching [34-page PDF](G11_T2_L1_C4_practice.pdf). This record supersedes the earlier diagram review and uses the actual task-start files, including their pre-existing edits, as its baseline.

## Inventory and placement coverage

Read the current `math-summary-diagrams-home-practice` and `update-latex-complete` skills, their routing/design/validation/build references, the canonical library and fixtures, the actual preamble chain, navigation definitions, highlight renderer and registry loaders, and both C4 diagram helpers. Inspected the designated Grade 10 visual reference, physical page 5, “Task 1 summary: shared states and induced distributions.”

All required maps already existed: two detailed introductory maps, two symbolic maps and ten actual-value worked-solution summaries. Each is invoked exactly once. No missing map or placement was found, so none was duplicated or inserted. All summary invocations remain after their worked reasoning and before return navigation. The detailed explanations are `ex:intro-one` and `ex:intro-two`; the reusable written steps are in `sec:notation-and-procedure`. Symbolic maps link back to the detailed maps, and worked summaries link to their symbolic method.

| Existing invocation | Source line | Stable diagram label | PDF page (enabled and disabled) |
| --- | ---: | --- | ---: |
| `CfourIntroCost` | 147 | `diag:intro-cost` | 3 |
| `CfourIntroSample` | 163 | `diag:intro-sample` | 4 |
| `CfourSymbolicCost` | 216 | `diag:symbolic-cost` | 7 |
| `CfourSymbolicSample` | 217 | `diag:symbolic-sample` | 7 |
| `CfourCourierCost` | 275 | `map:CfourCourierCost` | 11 |
| `CfourCourierSample` | 302 | `map:CfourCourierSample` | 13 |
| `CfourWarehouseCost` | 348 | `map:CfourWarehouseCost` | 16 |
| `CfourWarehouseSample` | 375 | `map:CfourWarehouseSample` | 18 |
| `CfourFreightCost` | 432 | `map:CfourFreightCost` | 21 |
| `CfourFreightSample` | 459 | `map:CfourFreightSample` | 23 |
| `CfourAdvancedOneCost` | 553 | `map:CfourAdvancedOneCost` | 27 |
| `CfourAdvancedOneSample` | 571 | `map:CfourAdvancedOneSample` | 29 |
| `CfourAdvancedTwoCost` | 621 | `map:CfourAdvancedTwoCost` | 32 |
| `CfourAdvancedTwoSample` | 648 | `map:CfourAdvancedTwoSample` | 34 |

## Families, cases and genuine dependencies

The `c4cost` family retains five stage identities: study/cost inputs; collection cost; standard error and margin; uncertainty penalty; total and comparison. Inputs branch to collection and uncertainty; uncertainty feeds the penalty; collection and penalty independently enter the total card. The shared input trunk is a genuine fork and now has a small neutral junction dot. The total card combines the two monetary components through separate ports. The introductory map evaluates one study; general courier and warehouse compare five offers each, freight ten, advanced warehouse eight and advanced courier three. Actual-value summaries retain their chosen offer, substitutions, intermediate values, monetary results and units; comparison tables retain the other offers.

The `c4sample` family retains inputs; margin from endpoints; estimated sample SD; largest SD; largest Margin of Error. Edges are inputs to margin, inputs to sample-SD estimation (supplied count and cutoff), margin to sample-SD estimation, estimated SD to its comparison, and margin directly to its separate comparison. Exterior bypasses preserve that independence. The introduction compares first/second studies; courier, warehouse, freight and advanced warehouse retain A–D; advanced courier retains A–C and its endpoint-rounding bounds. No false dependency, crossing or omitted branch was introduced. There are no annotation leaders in these maps.

## Structural connector check

Only this practice consumes [the C4 renderer](G11_T2_L1_C4_procedure_diagrams.tex) and [the C4 map definitions](G11_T2_L1_C4_decision_maps.tex), as confirmed by repository consumer search. The renderer was deliberately updated from its uncustomized v2.0 snapshot to the current canonical v2.1 snapshot; the complete diff is limited to orthogonal routing, opposing-cardinal-port validation and sharp connector styling. It remains a portable filename-only input beside the source. No shared preamble, highlight library, skill asset or neighboring document was changed.

`PPConnect` now uses explicit midpoint-channel projections rather than direct diagonal `to` paths. Connector styles force sharp corners and miter joins; cards keep their existing neutral styling. The existing explicit bypasses retain their reserved 5mm side corridors: x=2mm on the left and x=linewidth−2mm on the right, leaving approximately 3mm between shaft and intervening full-width cards. West/east ports depart and arrive horizontally; north/south ports vertically. All adjacent waypoints share x or y. No connector labels need compound-path placement. The cost fork dot distinguishes its genuine junction; the document requires no unrelated crossings.

The existing PDF path inspector audited every canonical gray!75 shaft after PDF transforms, including entry and exit segments. The task-start PDF had 70 violating diagonal/curved segments. Final enabled and disabled PDFs each have **70 shafts, 210 horizontal/vertical segments and zero violations**. Filled arrowheads and junction dots are excluded by that tool and were inspected visually. The audit supplements, and does not replace, the clearance review.

## Mathematical and preservation check

The task-specific audit independently recalculated all 31 cost rows and 19 sample-SD rows with 45-digit Decimal arithmetic, including displayed construction margins, interval endpoints, monetary components/totals, estimated SDs and the advanced endpoint-rounding bounds. The introductory calculations were also reviewed. Decisions continue to use unrounded totals.

The source audit confirms that the practice content is identical to the captured baseline after removing comment-only lines, the complete map mathematical payload is unchanged, and every dependency-edge invocation is unchanged. The four numbered sections, ten worked solutions, official C4 wording, givens, units, assumptions, semantic mappings, delivered highlight toggle, stable labels and navigation are preserved. No independent or assessed answer was added.

The final PDF has the same 34 Letter pages as the task-start PDF. At 110 dpi the 21 pages without diagrams are pixel-identical; differences on pages 3, 4, 7, 11, 13, 16, 18, 21, 23, 27, 29, 32 and 34 are confined to the connector regions.

## Compilation and navigation check

Built from the source directory with pdfLaTeX/latexmk into fresh isolated `enabled/` and `disabled/` folders under `tmp/c4-orthogonal-review-20261207/`, using `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -recorder -outdir=...`. The disabled source is a temporary snapshot using the actual `GTenHighlightsfalse` toggle. Both builds settled after two passes. Both final logs are free of errors, warnings, unresolved references, missing glyphs, overfull/underfull boxes and diagram-width warnings.

The existing navigation inspector checked 81 named destinations, all 107 internal links and every standard aux label/page binding in each edition, with zero errors. Reviewed the contents, task/solution destinations, diagram method/example links and return navigation in the rendered pages. The sources were hash-checked against the build inputs before copying the inspected enabled PDF beside the source.

## Enabled, disabled and grayscale visual check

Rendered all pages at 110 dpi with the existing PDF review/comparison tools. Opened and inspected all 34 final enabled pages, and every affected map at readable page size in both disabled and grayscale output: pages 3, 4, 7, 11, 13, 16, 18, 21, 23, 27, 29, 32 and 34 (14 maps). Checked each shaft segment from exit through bends to entry, arrowhead clearance, cardinal ports, junction semantics, side corridors, mathematics/highlight clearance, card borders/padding, text wrapping, navigation, page bounds and footer separation. All pass; no scaling, tiny type or negative-spacing repair was introduced.

Ran the existing printable fixture builder with `--audit-connectors` in a separate task-owned fixture directory. Its detailed, symbolic, compact, unequal-card fork/join/feedback, lateral-port and crossing-versus-junction cases pass in enabled/disabled output (four pages each, 64 audited segments each). Inspected all four pages in each of enabled, disabled and grayscale states. The actual practice builds above separately verify integration with the real repository renderer and palette; the synthetic fixture toggle is not used as evidence for that integration.

## Changed files, evidence and limitations

Changed delivery files: this record, `G11_T2_L1_C4_practice.tex` (one explanatory input comment), `G11_T2_L1_C4_procedure_diagrams.tex` (local v2.1 renderer), `G11_T2_L1_C4_decision_maps.tex` (fork dot and routing comments), and the matching `G11_T2_L1_C4_practice.pdf`. Temporary sources, logs, source/math audit, route reports, link reports, fixtures, comparison images and grayscale/disabled renders remain under `tmp/c4-orthogonal-review-20261207/`. Existing reusable validators were reused without modification; no new general-purpose validation asset was created.

No genuine sloping mathematical graph occurs in the target maps, so there is no mathematical-geometry conflict and nothing was staircased. No requested check remains incomplete. Physical printing was not tested; visual acceptance is based on the inspected renders. Automatic path inspection is limited to canonical shaft strokes and makes no automatic overlap-detection claim.

Delivered PDF SHA-256: `0742a0031c3afebb1964d063e203e74ddaecebcdd94a587f72574e73622bec02`.
