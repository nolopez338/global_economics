# C4 decision procedure maps: verification record

Updated 2026-11-30 for `G11_T2_L1_C4_practice.tex` and its matching 40-page PDF.

## Scope and deployment

Read the full activity, the diagram skill, its design/API guide and validation reference, and both local library snapshots. Rendered and inspected the specified Grade 10 C3 PDF page 5, “Task 1 summary: shared states and induced distributions,” before revising layouts.

The activity now inputs the existing C4-specific `G11_T2_L1_C4_procedure_diagrams.tex` version 2 snapshot and the new `G11_T2_L1_C4_decision_maps.tex`. The former remains byte-identical to the canonical skill asset (SHA-256 `6c17bab77d8fc4cb1bb35b8dfde800c4c2c5b230f9a64db284c7242c7a7f3e7b`). The new file owns four family declarations and 21 named PracticeMap renderings; each is invoked once. No fixed-height options, whole-map scaling, tiny type, negative spacing, duplicate declarations or repeated inputs were added.

Reviewed repository consumers and local navigation clearance before choosing the C4-only input. The shared version 1 `practice_procedure_diagrams.tex` remains unchanged (SHA-256 `2a848d36ea4b558a3200ba912f87b885c1592973c08f09e4187f2d74a5e4f3b5`). Neighboring activities, shared preambles, semantic registry and renderer were not changed. No library API change or compatibility migration was needed.

## Procedure and dependency inventory

| Family | Stages and dependencies |
| --- | --- |
| Construction and economic cost | Shared study/cost inputs branch into collection cost and SE/margin. Margin branches into interval/width and exponential penalty. Collection bypasses the statistical outputs; only collection and penalty combine at total cost. The general summaries show actual winning-row substitutions and retain the complete option domain and table comparison. Freight retains its two confidence levels. |
| Inverse reconstruction and screening | Exact endpoints separately determine midpoint and half-width. Half-width plus stated cutoff and known population SD recover historical count. Midpoint and reconstructed margin check that report's endpoints; count alone supplies eligibility. Reports keep their identities and separate unknowns. The advanced composite passes eligible C and D to separate cost calculations, then compares totals. |
| Sample-SD recovery and width | Exact construction endpoints give half-width. Supplied count/cutoff also feed recovery of the sample SD used. A separate branch doubles the half-width for full width. Largest SD and widest interval are compared separately, without a spurious join or claim to know population SD. |
| Rounded-report robustness | The provisional exact-endpoint inversion is diagnostic and has no arrow to an invented historical count. Archived integer cases undergo independent forward construction and endpoint rounding. Compatible counts and unrounded construction margins continue into costs; each rule screens counts before selection. Compare the selected identity across compatible cases to test robustness. The alternative center demonstrates non-identification of the mean. |

Shared quantities are stated once per rendering; side corridors explicitly bypass unrelated cards. Arrows mean transfer of required inputs, construction/check, combination of costs or comparison as explained locally. Rounding uses a separately explained `mapsto` symbol. Cards are white with neutral thin gray borders and content-driven heights. Established highlight roles and the enabled delivery toggle are retained; relations, operators and line breaks stay outside role wrappers.

## Coverage and exact insertion anchors

Five detailed introductory maps follow their relevant reasoning: construction/cost after example 1; inverse recovery after example 2's known-SD calculation; sample-SD/width after its alternative-construction explanation; then the source-grounded rounded-report compatibility and robustness pair. Four symbolic maps follow the written procedure in “Notation Reference and Practice Procedure” and link to the corresponding detailed explanations.

All nine general worked solutions have actual-value summaries after their reasoning and before the original `secInicio` call. Both advanced worked solutions do too: one composite reconstruction/screening/cost map, and one compatibility/decision pair. The rounded pair splits only at the meaningful compatibility-to-decision boundary, repeating outgoing/incoming counts in observations and margins in thousand COP per courier. The symbolic sample map starts on page 10 with highlights disabled and page 11 with highlights enabled; each remains intact.

| Anchor | Enabled PDF page |
| --- | --- |
| `diag:intro-cost` | 3 |
| `diag:intro-inverse` | 4 |
| `diag:intro-sample` | 5 |
| `diag:intro-rounded` | 6 |
| `diag:intro-rounded-decision` | 7 |
| `diag:symbolic-cost` | 10 |
| `diag:symbolic-inverse` | 10 |
| `diag:symbolic-sample` | 11 |
| `diag:symbolic-rounded` | 11 |
| `map:CfourCourierCost` | 15 |
| `map:CfourCourierInverse` | 17 |
| `map:CfourCourierSample` | 19 |
| `map:CfourWarehouseCost` | 22 |
| `map:CfourWarehouseInverse` | 24 |
| `map:CfourWarehouseSample` | 26 |
| `map:CfourFreightCost` | 29 |
| `map:CfourFreightInverse` | 31 |
| `map:CfourFreightSample` | 33 |
| `diag:advanced-screen` | 36 |
| `diag:advanced-rounded-compat` | 39 |
| `diag:advanced-rounded-decision` | 40 |

The existing explanation/section anchors `ex:intro-one`, `ex:intro-two`, `sec:introduction` and `sec:notation-and-procedure` remain. Each general summary's `map:Cfour...` anchor directly follows its corresponding `sol:c4-1-a` through `sol:c4-3-c` reasoning. The advanced anchors directly follow `sol:c4-advanced-1` and `sol:c4-advanced-2` reasoning. New symbolic/detailed links resolve to the anchors above.

## Mathematical and preservation checks

The task-specific audit verifies all 11 prompt macro bodies unchanged, all 26 original labels preserved, and identical original section commands and return-navigation calls. All displayed mathematical derivations and every tabular/tabularx/longtable source remain unchanged. Only diagram definitions/calls, obsolete diagram explanations and necessary integration prose/anchors changed. The original student statements remain unsolved; answers appear only in the existing instructional/worked scope.

Independently recalculated all 20 general forward options and their cost minima, 12 historical count recoveries and reconstructed margins, 12 sample-SD recoveries and widths, four advanced exact-report cost cases, and three rounded-report construction/cost cases. Checked both A rounding tests, the alternative center, provisional count 61.4656, and screening under both thresholds. Winning general totals remain 1,609,941.68 COP, 704.11 USD and 820.93 USD; the advanced exact-report choice remains eligible C at 721.09 USD. Rounded A remains undetermined under n >= 62 and robustly preferred under n >= 60. Freight uses the unrounded margin 3.70125 in its cost substitution while retaining the source's displayed table entries and bounds.

## Builds, navigation and rendered checks

Built with the established pdfLaTeX/latexmk toolchain from the activity directory, with isolated output directories under `tmp/c4-dependency-update/`. Both enabled and disabled editions converged with settled references and 40 Letter pages. Final logs contain no LaTeX warnings, missing glyphs, undefined references, overfull/underfull boxes, obsolete-height diagnostics or library width warnings. The disabled source differs only by activating the existing highlight-off switch.

The existing PDF link inspector verifies 95 named destinations, 116 internal links and all aux label/page bindings in each edition, with no errors. The original navigation patterns, notation/example links, new method links and contents remain present. `git diff --check` passes for the edited delivery sources.

Rendered every page at 105 dpi using the existing PDF review renderer, including complete enabled, disabled and grayscale editions. Inspected every diagram at normal reading size in all three modes: pages 3–7, 10–11, 15, 17, 19, 22, 24, 26, 29, 31, 33, 36, 39–40. Also reviewed the complete enabled contact sheets for document pagination. Checked card padding, formula wrapping, component highlights, unit capitalization, parallel alignment, side-corridor clearance, arrowheads, page boundaries and return navigation.

Repairs included removing a trailing sentence that created a nearly empty page; grouping headings/explanations with maps; explicit bypasses for known inputs; preserving exact SE rather than substituting a rounded intermediate; and moving the arrow-meaning paragraph before the symbolic maps to protect footer/navigation clearance. The final pagination repair changed only pages 9 and 11 in all three rendered editions; those six final images were inspected again. Other final pages are pixel-identical at the review resolution to the already inspected versions. No remaining clipping, connector collision, unreadable diagram label or pagination defect was identified.

Source/math audit, builds, link reports, reference image, all renders and the pagination comparison are retained under `tmp/c4-dependency-update/`. Existing reusable validation tools were reused without changes; the scripts here are specific to this activity.

## Delivery and limitations

The source, new map definitions, existing local version 2 support snapshot and matching enabled PDF are beside one another. No unresolved mathematical, reference or rendered-layout issue was identified in scope. Physical printer output was not tested. Connector routing and pagination remain explicitly authored and visually reviewed; no automatic obstacle-avoidance claim is made.

Delivered PDF SHA-256: `f2a574ba74a90ad61f6800758839d591cb2a3a99e01238cf1aa1c922cd3ee431`.
