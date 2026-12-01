# C4 compact-card mathematical maps — validation

Validated 30 November 2026 using the current `math-summary-diagrams-home-practice` and `update-latex-complete` implementations.

## Changed delivery files

- [Activity source](G10_T2_L1_C4_practice_activity.tex): explicit, content-sized `PracticeMap` layouts throughout introductory, symbolic and worked summaries.
- [Matching PDF](G10_T2_L1_C4_practice_activity.pdf): 93 US Letter pages, with the original enabled-highlight setting retained (previous PDF: 102 pages).
- [Document-specific support](G10_T2_L1_C4_procedure_diagrams.tex): an exact snapshot of canonical diagram library version 2.0.
- This validation record.

## Deployment and preservation

Inspected the deployed version 1.0 support file, its implementation and input references before migration. The Grade 10 directory's old filename was consumed by C4; the two Grade 11 activities resolve their own directory's deployed snapshot. The existing Grade 10 support file remains byte-for-byte unchanged. The new C4-specific filename has exactly one classroom-source consumer, this activity.

No local mathematical or highlight definitions were moved into the neutral library. The activity retains its local graph helper, coordinated palette, legend customization, semantic wrappers, highlight toggle, preamble and navigation definitions. Immediate neighboring files were checked against before-task SHA-256 hashes and remained unchanged. Other concurrent workspace changes were left alone.

The new support snapshot's SHA-256 is `AEE876CDFDEB6109BDE5E3F1ABDE5B9ECA99338642AD9E8A7458FC65136D59E6`, matching the skill asset. It is input by a relative filename beside the activity; no skill-directory search path, special `TEXINPUTS`, shell escape or externalization is used.

## Family, case and dependency inventory

The former 64 fixed-height diagrams are now 47 explicit maps. Combining each numerical model/mass pair and each worked expectation pair removes compulsory panels without deleting mathematical content. The symbolic expectation pair is also one map, with an explicit change from alternative columns to sign-case columns.

| Family | Stage identities and dependencies | Layout and case handling |
| --- | --- | --- |
| Binomial model | Conditions → indicators and count | A short horizontal chain; conditions supply the binomial assumptions. |
| Count-to-money map | Count masses → monetary transformations | Shared masses once above two or three alternative cards. Mapping retains probabilities; monetary outputs remain functions of the same count. |
| Composite numerical model | Conditions → count → masses → monetary alternatives | One connected map combines the preceding two families; only the actual monetary alternatives branch. |
| Distributions | Ordered support/PMF → real-threshold CDF | A horizontal count chain, followed by aligned monetary support/CDF rows. Increasing and decreasing cases preserve floor/ceiling direction, ordered money and degenerate endpoints. |
| Events | Request → integer count event → probability/meaning | Numerical count requests use a separate three-card chain above parallel loss procedures; symbolic count requests and strict losses retain their own cases. No four-column template. |
| Expectations | Initial averages → general formulas → own zero/strict signs → graph checks | Shared initial count mean above two or three numerical alternative columns. All four stages fit on one map page. In the symbolic map, a shared rule explicitly selects the sign of `b_i`; the lower columns are sign cases for any alternative, rather than numbered alternatives. |

Arrows show the supplied assumptions, calculations, generalization or value–count association described locally. No arrows assert independent monetary outcomes, cross-alternative comparisons or unsupported joins. Existing individual graphs and their explanations remain in the worked reasoning before the summaries.

## Insertion anchors and coverage

Every numerical Task 1 summary follows the distribution/probability/loss reasoning; every Task 2 summary follows the expectation, sign and graph reasoning. Both remain before the original return navigation. Historical label names are intentionally retained.

| Source context | Model-summary anchor; PDF pages | Expectation explanation/map anchor; PDF pages |
| --- | --- | --- |
| Introductory art-print stall | `diag:c4-art-model`; 6–8 | `diag:c4-art-decision`; explanation 11, map 12 |
| Introductory livestream work | `diag:c4-internet-model`; 16–18 | `diag:c4-internet-decision`; explanation 21, map 22 |
| Campus sticker sales | `diag:c4-inventory-model`; 34–36 | `diag:c4-inventory-decision`; 39 |
| Campus fair / CV workshop | `diag:c4-coffee-model`; 43–45 | `diag:c4-coffee-decision`; 48 |
| Freelance digital projects | `diag:c4-energy-model`; 52–54 | `diag:c4-energy-decision`; 57 |
| Graduation photography | `diag:c4-manufacturing-model`; 61–63 | `diag:c4-manufacturing-decision`; 66 |
| Advanced concert venues | `diag:c4-restaurant-model`; 72–74 | `diag:c4-restaurant-decision`; 79 |
| Advanced fitness sessions | `diag:c4-agriculture-model`; 85–87 | `diag:c4-agriculture-decision`; 92 |

The reusable symbolic procedure begins at `diag:c4-symbolic`, pages 25–29. Its seven maps follow the corresponding written steps. Introductory explanations remain linked through `ex:intro-one`, `ex:intro-two` and the four introductory diagram anchors. All 16 worked-solution anchors (`sol:c4-…-model` / `sol:c4-…-decision`) and original `secInicio`, task links and problem-list calls are preserved.

Useful PDF entry points: [first detailed model](G10_T2_L1_C4_practice_activity.pdf#page=6), [first expectation map](G10_T2_L1_C4_practice_activity.pdf#page=12), [symbolic procedure](G10_T2_L1_C4_practice_activity.pdf#page=25), [advanced expectation map](G10_T2_L1_C4_practice_activity.pdf#page=92).

## Mathematical and source checks

- Compared all 274 original card contents against the new stage cards, allowing only whitespace, manual line-break consolidation and commas between previously separate mass-list rows. Mathematical expressions, case names, explanations, semantic wrappers and units were retained.
- Independently recomputed all eight numerical binomial models using exact rational arithmetic: normalization, 26 requested/loss probabilities and their four-decimal rounding, and 18 initial expectations and exact break-even roots.
- Checked mapped payoffs, weighted expectations, zero substitutions, increasing/decreasing CDF inequalities at support values and intervening real thresholds, tails, and `p=0,1` endpoint distributions. Sign intervals and graph endpoints agree with the unchanged affine rules.
- Preserved criterion wording, questions, supplied reasoning and solution visibility. No independent or assessed answers were added.
- Checked all 53 source labels against actual PDF destinations in both variants. All 222 internal PDF link annotations resolve in each variant, covering contents, examples, task/solution links, problem lists and return navigation.

## Build and visual verification

Built from the activity directory using `latexmk -pdf -interaction=nonstopmode -halt-on-error`, with all auxiliaries in isolated task directories under `tmp/c4-compact-maps-20261130/`. Both enabled and disabled builds converged after multiple passes. Final logs contain no LaTeX/package errors, undefined references, duplicate destinations, missing-character warnings, overfull/underfull boxes or diagram-library warnings.

Calibrated the design against the specified C3 reference page 5, “Task 1 summary: shared states and induced distributions.” Used normal document-size type, white individual cards, thin neutral gray outlines, subtle rounded corners and restrained connectors. No whole-map scaling, smaller diagram fonts, negative spacing or fixed-height stage containers were introduced.

Used the existing complete-update skill's `render_pdf_review.py` and `compare_pdf_rendering.py`; no new general-purpose validation asset was needed. Rendered all pages at 96 dpi. Reviewed the document overview on numbered contact sheets and every diagram page individually at normal reading size in enabled, disabled and enabled-grayscale states:

`6–8, 12, 16–18, 22, 25–29, 34–36, 39, 43–45, 48, 52–54, 57, 61–63, 66, 72–74, 79, 85–87, 92`.

Also inspected affected introductory graph/explanation pages `10–11` and `20–21` individually. Repaired orphaned diagram headings, compulsory expectation-panel breaks, fragmented introductory explanations and ambiguous symbolic sign-case correspondence. Checked card wrapping, top alignment, complete connector paths, arrowheads, highlights, graph labels and return-arrow clearance. A magnified check confirmed the operators in the highlighted advanced expectation formulas remain visible.

After the last repairs, pixel comparison at the same 96 dpi confirmed that 80 pages in each variant were identical to the earlier reviewed build. The 13 changed pages (`10–12, 20–22, 29, 39, 48, 57, 66, 79, 92`) were inspected again; the final grayscale rendering was inspected for these changes too. Both final variants remain 93 pages with matching physical dimensions. Inspection images, build logs, content/navigation audits and comparison reports are retained only in the task's temporary directory.

## Remaining limits

No known mathematical, connector, clipping or alignment issue remains in the reviewed output. Validation used PDFium rendering, including grayscale conversion; no physical printer proof was made. The ordinary repository preamble/highlight dependencies remain required. Introductory expectation explanations occupy the page before their full map to preserve readable type and a coherent one-page map. Disabled and grayscale variants are validation outputs, not additional delivery PDFs.
