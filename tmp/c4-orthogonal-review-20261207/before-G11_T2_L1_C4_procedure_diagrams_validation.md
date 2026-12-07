# C4 two-task practice: verification record

Updated 2026-12-07 for `G11_T2_L1_C4_practice.tex` and its matching 33-page PDF.

## Scope and preserved dependencies

The classroom activity supplied the two-task structure; its source and PDF are unchanged. The practice retains its own contexts, five offered counts in each general problem, five courier and warehouse combinations, and ten freight combinations. The official C4 wording, four-section home-practice structure, shared macros, highlight roles, toggle setting and retained navigation labels are preserved.

Inspected both included diagram files and searched repository consumers. Only this practice consumes them. `G11_T2_L1_C4_procedure_diagrams.tex` is a neutral version 2 library and remains unchanged. The local decision-map file now contains two families and 14 maps, each invoked exactly once. Shared preambles, highlight definitions, the annex and other lessons were not edited by this task.

## Two tasks and mathematical validation

Each of the three general and two advanced problems has exactly two task links and two worked solutions, including highlighted restatements generated from the same prompt macros:

1. Choose the cheapest offered study using supplied counts, known population SD, construction margin and interval, collection cost, exponential uncertainty penalty and total cost.
2. Compare estimated sample SD and full interval width using supplied counts, confidence information, cutoffs and endpoints. Population SD remains unknown in this approximate extension.

The document-specific audit independently recalculated all 31 cost rows and 19 sample-SD rows using 45-digit Decimal arithmetic, checking displayed margins, endpoints, monetary components, totals, sample SDs and widths. All cost decisions use unrounded values. The introductory example calculations and the advanced endpoint-rounding bounds were also checked. Freight's margin 3.70125 now displays as 3.7013, and its lower endpoint 116.29875 as 116.2988, using decimal half-up rounding.

| Problem | Cheapest supplied count | Confidence | Total cost |
| --- | --- | --- | --- |
| General courier | 196 | 95% | 1,609,941.68 COP |
| General warehouse | 144 | 95% | 704.11 USD |
| General freight | 144 | 90% | 820.93 USD |
| Advanced warehouse | 144 | 95% | 704.11 USD |
| Advanced courier | 64 | 95% | 2,695,730.83 COP |

Advanced warehouse retains the four original counts and sample means, adding 99% offers beside the 95% offers. Its independent approximate studies reuse the original endpoints with explicitly supplied counts and confidence cutoffs. Advanced courier treats 60, 64 and 100 observations as three distinct fully specified offers, then compares independent approximate studies with rounded endpoints. Nominal estimates and rounding bounds identify C as largest in estimated sample SD and A as widest; no count is inferred.

Source and extracted PDF audits found no screening, eligibility, historical-count reconstruction, inverse count formulas, ceiling rules, required-count planning or obsolete numbered-stage content. The four PDF outline entries match the numbered sections; Evaluated criteria remains visible and outside the outline and contents.

## Diagram coverage and dependencies

The retained cost family branches supplied study inputs into collection cost and margin; margin feeds bounds and penalty; the monetary costs combine for the offered-cost comparison. The sample-SD family reads half-width from endpoints, uses the supplied count and cutoff for estimated SD, and compares full width separately. The advanced summaries record their actual data, substitutions, intermediate margins, results and units. Rounding is treated within the same two task types.

Two detailed maps follow the two introductory examples, two symbolic maps follow the reusable procedure, and ten summaries follow the ten worked solutions before return navigation. Cards retain neutral thin borders, normal text sizes, content-driven heights and explicit arrows. No whole-diagram scaling or library migration was introduced.

| Anchor | Enabled PDF page |
| --- | --- |
| `diag:intro-cost` | 3 |
| `diag:intro-sample` | 4 |
| `diag:symbolic-cost` | 7 |
| `diag:symbolic-sample` | 7 |
| `map:CfourCourierCost` | 11 |
| `map:CfourCourierSample` | 13 |
| `map:CfourWarehouseCost` | 16 |
| `map:CfourWarehouseSample` | 18 |
| `map:CfourFreightCost` | 21 |
| `map:CfourFreightSample` | 23 |
| `map:CfourAdvancedOneCost` | 27 |
| `map:CfourAdvancedOneSample` | 28 |
| `map:CfourAdvancedTwoCost` | 31 |
| `map:CfourAdvancedTwoSample` | 33 |

## Build, links and rendered verification

Built with pdfLaTeX/latexmk from the source directory into isolated directories under `tmp/c4-two-task/`. The delivered highlighted edition and the temporary highlights-disabled edition each contain 33 Letter pages. Both final logs have no LaTeX warnings, unresolved references, missing glyphs, overfull or underfull boxes, or diagram width warnings.

The existing navigation inspector checked 80 named destinations, 105 internal links and every standard aux label/page binding in each edition, with no errors. Inspected contents, problem and task navigation, retained solution targets, example/notation links, diagram method links and return arrows.

Rendered every page of both editions and a grayscale rendering at 105 dpi. Reviewed every document page and all 14 maps at readable size, including grayscale maps and both reference tables. Checked formula/table fit, card padding, connector routes, units, labels, navigation clearance, page breaks and stale content. Reflowed the advanced courier cost substitution to remove an overlong line and grouped the advanced warehouse offer domain to keep each supplied quantity clear. The final map-domain refinement changed only page 27 in both editions; the other 32 pages are pixel-identical at the review resolution to the already inspected pages. Inspected the final changed page in color, disabled and grayscale renderings.

The source/math audit, build logs, extracted text, PDF navigation reports, full page renders and pixel comparisons are retained under `tmp/c4-two-task/`. Existing reusable validation tools were reused without changes; the task-specific audit contains this document's expectations only. `git diff --check` passes for the revised delivery sources.

## Delivery and limits

Delivered `G11_T2_L1_C4_practice.tex`, its matching highlighted PDF, and the necessary local decision-map update. No requested check remains incomplete. Physical printing was not tested; layout acceptance is based on rendered inspection. No automatic overlap-detection claim is made.

PDF SHA-256: `2b30b71fa51d3eae0fb9f8d6565ca4f2e51b19f59e2960dacd8317ac37754a1c`.
Source SHA-256: `8f0b4679ec11c262cb6bb44d8d74a4883482e798fafe7f6d79d3e155f32d76ec`.
Decision maps SHA-256: `880d2b8caa7058c81f16bff6670d87fef2866d002be20da66583da45a30af61e`.
