# C3 procedure diagrams: implementation and verification

Activity: `G11_T2_L1_C3_practice.tex` (English, Grade 11 Term 2 C3).

## Delivered files and deployment

- `G11_T2_L1_C3_practice.tex`: integrated diagrams, their explanations and links; local wrapping and navigation clearance.
- `practice_procedure_diagrams.tex`: deployed canonical version 1.0, byte-identical to the skill asset. No existing local copy was present at the initial inspection. The source inputs this snapshot by filename after the shared preamble and highlights. No shared library, highlight renderer, registry, or neighboring activity was changed.
- `G11_T2_L1_C3_practice.pdf`: matching final build, with the existing highlights-enabled setting preserved.
- This verification record.

## Family, stage, case and dependency inventory

| Family | Ordered stages | Cases and dependencies |
| --- | --- | --- |
| Known-SD normal interval | Inputs and controls → SE and cutoff → Margin → Endpoints and width → Checks and context | Shared population SD and centre feed vertically aligned cases. With confidence fixed, each sample size determines SE, then margin. With size and SE fixed, confidence selects the supplied cutoff, then margin. Endpoints use the same centre; full width is twice the margin. |
| Competing-design extension | The same interval stages, inserting Compare designs between Endpoints and width and Checks and context | Both sample size and confidence change. The A and B lanes merge into the cutoff ratio times the SE ratio. The result determines which width is smaller; nominal confidence is compared separately. |
| Graphing | Calculations → Supporting coordinates → Numerical axes and plots → Checks and context | Table rows supply all required coordinate pairs. Numeric axes preserve horizontal/vertical order, units, percentages and actual spacing. Markers represent table rows; curves represent the model. The checks depend on which quantities are fixed. |
| Confidence under a budget | Budget cap → SE and cutoff → Feasibility inequality → Highest listed choice → Endpoints and width → Checks and context | The integer cap supplies the minimum affordable SE. Dividing the target by that SE bounds the cutoff. Select the highest feasible supplied level; verify its margin and the next higher listed level's failure at the cap. Smaller affordable samples cannot rescue the failed level. |

Stage fragments are declared once in the preamble and reused by the complete families and linked-panel families. The 11 LaTeX family declarations comprise these four reasoning structures and their panel fragments, rather than 11 unrelated methods. Panels explicitly name their continuation values and preserve case order. Neutral frames and directed connectors do not assign additional color meanings.

## Insertion anchors and coverage

41 diagram panels: 10 detailed introductory panels, 7 symbolic panels and 24 worked-summary panels.

| Source anchor | Insertion and coverage |
| --- | --- |
| `subsec:c3-transport-example`, `diag:c3-size-detail` | Immediately after Example 1's reasoning: transport SD 20, centre 60, confidence 95%, sizes 100/400; substitutions, SE 2/1, margins 3.920/1.960, endpoints, widths and controlled comparison. |
| `subsec:c3-quick-check`, `diag:c3-confidence-detail` | Immediately after Example 2's reasoning: fixed size 100 and SE 2; confidence 90%/99%, cutoffs 1.645/2.576, margins 3.290/5.152, endpoints and widths. The explanation establishes how to read each lane, stage, quantity, unit and arrow. |
| `diag:c3-graph-detail` | Detailed graphing chain using both transport examples, with coordinate conventions, numeric axes, model/marker distinctions and contextual checks. Explains nominal confidence versus theoretical coverage from rounded cutoffs. |
| `diag:c3-design-detail` | Introduces the comparison extension with the existing electricity data before symbolic or compact use. A/B lanes retain the base stage identities, then merge at Compare designs. |
| `diag:c3-budget-detail` | Introduces the genuinely distinct inverse budget decision using the existing market-survey data, before symbolic or compact use. |
| `diag:c3-symbolic`, in `sec:notation-and-procedure` | After the written six-step procedure and coverage explanation: interval and graphing maps, the comparison extension and budget maps. Explicitly maps stage names/order to the written steps and links to the detailed introductory anchors. The notation reference remains four columns. |
| `sol:c3-1-a`, `diag:c3-1-a` | After the complete size-graph reasoning, before its final return: grocery SD 30, centre 84; actual interval lanes at size 100/400; all seven required table rows and all three size graphs covered by the graphing chain. |
| `sol:c3-1-b`, `diag:c3-1-b` | After the completed confidence investigation and context, before its final return: fixed SE 3, confidence lanes 90%/99%; actual endpoints/widths; all ten supplied confidence levels and three confidence graphs. |
| `sol:c3-2-a`, `diag:c3-2-a` | After the complete size-graph reasoning, before its final return: freight SD 80 USD, centre 250 USD; size 100/400 lanes; all seven required rows and three graphs. |
| `sol:c3-2-b`, `diag:c3-2-b` | After the completed confidence investigation and context, before its final return: fixed SE 8 USD, confidence lanes 90%/99%; endpoints/widths and all ten listed levels/three graphs. |
| `sol:c3-3`, `diag:c3-3` | After the complete electricity graph and interpretation, before the final return: both designs' SE, cutoffs, margins, interval geometry, competing effects, ratio, common graph and conclusion. |
| `sol:c3-5`, `diag:c3-5` | After the completed budget graph and interpretation, before the final return: budget cap, minimum SE, feasibility inequality, selected 97%, next listed 98% failure, selected interval geometry, ten listed markers and contextual graph checks. |

The last landscape blocks of the size investigations and competing-design solution close before the new portrait summaries. Existing returns remain present with the same targets. No diagrams were placed in the question blocks and no additional independent/assessed work was solved.

## Mathematical and preservation checks

- The exact C3 criterion, English content, four section headings, all four question blocks, all original worked reasoning, the rounding policy, 15 existing TikZ source blocks (including the reusable normal-panel definition), 21 tabular source blocks and all original return commands were retained.
- Independently recalculated SE and margins for seven required sizes in each general context, margins for all ten supplied confidence levels, interval endpoints and widths in every added actual-value summary, and theoretical normal coverage from every supplied rounded cutoff. The twelve general-task graph marker sets agree with their formulas to within their stored coordinate precision.
- Electricity comparison: SE 10 and 5; margins 19.600 and 12.880; widths 39.200 and 25.760 thousand COP. The margin ratio is `(2.576/1.960)*sqrt(100/400) = 0.657142857...`. B is narrower despite higher nominal confidence.
- Budget: `6,000,000/15,000 = 400` households; SE `40/sqrt(400) = 2` thousand COP; feasibility `2z* <= 4.500`, equivalently `z* <= 2.250`. The largest feasible listed level is 97%, with margin 4.340; 98% gives 4.652 and fails even at the cap. The selected endpoints are 70.660 and 79.340; full width is 8.680 thousand COP.
- Nominal confidence labels are preserved. For example, cutoff 2.170 corresponds to nominal 97% but theoretical coverage about 96.99932%; cutoff 2.576 corresponds to nominal 99% but coverage about 99.00049%. Curves and markers retain their distinct meanings.
- The supplied three-decimal cutoffs remain the numerical decision inputs. Square roots/intermediate results remain unrounded until reporting.

## Build, PDF and visual checks

Both enabled and disabled builds completed successfully with pdfLaTeX through `latexmk`, with repeated engine runs until references and contents settled. Each final PDF has 57 pages. The final logs contain no LaTeX/package errors, undefined references, duplicate destinations, rerun requests, missing characters, overfull/underfull boxes, reserved-height warnings, or infinite-glue-shrink diagnostics.

Build from the activity's directory:

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=C:/Users/orlan/Desktop/SanBartolo/global_economics/tmp/c3-procedure-review/enabled-final G11_T2_L1_C3_practice.tex
```

The disabled source was an isolated temporary copy differing only in the existing highlight switch. A source comparison verified identical mathematics, labels, values, units, notes and connectors. It used the same repository preamble and deployed local library, without a skill-asset search path.

All 57 pages of each edition were rendered at 105 dpi with the skill's existing `render_pdf_review.py`. All pages were reviewed in numbered contact sheets; all new diagram pages and dense notation regions were additionally inspected as individual page images at normal reading size. A complete grayscale rendering of the enabled PDF was reviewed, with individual grayscale checks of the detailed, symbolic, competing-design and budget maps. The final rerender after the last semantic-formatting correction changed only pages 5, 17, 32 and 47 in color and grayscale; each was reinspected. The other 53 rendered pages remained byte-identical to their inspected images; all 57 disabled page images remained byte-identical.

Layout repairs included adequate lane heights, wrapped notation/concept labels, panel-heading grouping, shortened neutral arrowheads with explicit text clearance, and positive clearance above return navigation. The local longtable output repair changes glue only; tables, legends, and shared definitions retain their content. Complete indexed symbols keep their established semantic roles, and relation signs remain outside the new highlights. No new diagram uses reduced font sizes, whole-diagram scaling or negative spacing.

PDF destination inspection checked all internal link annotations: 139 in the enabled PDF and 140 in the disabled PDF, with 110 named destinations in each. The annotation-count difference is caused by different line wrapping of linked text, not a missing target. All links resolve. All 29 specifically checked original/new navigation anchors point to valid pages, including every worked solution, problem, introduction, procedure, detailed explanation and summary anchor.

| Diagram coverage | Final PDF pages |
| --- | --- |
| Detailed sample-size comparison | 3–4 |
| Detailed confidence comparison | 5–6 |
| Detailed graphing family | 7 |
| Detailed competing-design extension | 8–9 |
| Detailed budget family | 10 |
| Symbolic interval, graphing, comparison and budget maps | 15–18 |
| `sol:c3-1-a` summary | 24–25 |
| `sol:c3-1-b` summary | 32–33 |
| `sol:c3-2-a` summary | 39–40 |
| `sol:c3-2-b` summary | 47–48 |
| `sol:c3-3` summary | 51–52 |
| `sol:c3-5` summary | 56–57 |

The delivered PDF was copied only after the final source build, log checks, mathematical/source audits, link inspection, and final render review. Its bytes match the verified build PDF. The ordinary shared repository preamble remains the declared document dependency. Unresolved limitations: none identified in the requested scope.

The complete-update skill's existing PDF review renderer was reused. The numerical/source checks are specific to this activity and remain in the task's temporary validation directory. No reusable validation asset or shared skill file was added or changed.
