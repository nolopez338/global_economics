# C4 diagram inventory, before authoring

Source: the complete current G10_T2_L1_C4_practice_activity.tex, preserved as before.tex. Both introductions, notation/procedure, four general problems, both advanced problems and closing errors were reviewed. All 16 task solutions are visible; no new solutions are authorized outside those boundaries.

| Scenario / solution ID stem | n | p0 | (a,b), table order | Directions | Requested event |
|---|---:|---|---|---|---|
| art | 4 | 2/5 | (-20,20), (-40,40) | increasing / increasing | X=2 |
| internet | 3 | 1/10 | (100,-40), (60,-25) | decreasing / decreasing | X>=1 |
| inventory | 4 | 2/5 | (-40,30), (-20,50) | increasing / increasing | X<=2 |
| coffee | 4 | 1/2 | (-40,35), (100,-30) | increasing / decreasing | 1<=X<=3 |
| energy | 4 | 1/4 | (-30,30), (-60,30) | increasing / increasing | X=1 |
| manufacturing | 3 | 3/5 | (-100,100), (-100,200) | increasing / increasing | X>=2 |
| restaurant | 5 | 9/25 | (-80,36), (-20,48), (-100,100) | three increasing | 2<=X<=4 |
| agriculture | 4 | 1/2 | (-70,40), (-30,55), (-150,75) | three increasing | X<=1 |

Family c4-model: M1 trials/indicators/four conditions/count; M2 shared masses and complete count distribution; M3 affine value transformations retaining those masses; M4 sorted monetary supports, complete PMFs/CDFs and endpoint distributions; M5 integer strict-loss events and probabilities. Shared n,p and the entire q vector are computed once. M1->M2 supplies the binomial parameters. M2->M3 supplies masses to the induced value distributions, with fixed a,b. Each M3_i->M4_i sorts that alternative's images with masses attached, then M4_i->M5_i selects only negative images. Increasing images use k=0,...,n; decreasing use k=n,...,0. No monetary alternatives join. Requested count probabilities depend only on M2.

Family c4-expectation: E1 fixed n,a,b and initial p0, E[X]=np0; E2 initial monetary expectations; E3 variable-p expectation a+bnp; E4 each exact zero and strict sign intervals on [0,1]; E5 separate line/endpoint/root checks and contextual interpretation. Initial and variable-p expectations are parallel evaluations, not a change of monetary rules. E3_i feeds E4_i and E5_i; E4_i provides E5_i's root. No pairwise intersection is required. Positive/negative intervals reverse with b<0. Three alternatives extend the same stages without adding a comparison operation.

Endpoint distributions: at p=0, X=0 and Y_i=a_i almost surely; at p=1, X=n and Y_i=a_i+b_i*n almost surely. Degenerate PMFs and CDFs follow from these singleton supports. Interior roots remain exact. Zero realized payoffs are excluded from losses (notably art, energy, manufacturing, restaurant third, agriculture third). Expectation has USD/period units; loss probabilities are unitless.

Integration: four detailed actual-data maps after the two introductions' two task reasonings; two symbolic maps beside the corresponding written procedures; 16 compact actual-value maps before each worked task's existing secInicio. Detailed maps explain arrows, quantities and table/CDF conventions, and symbolic/compact maps link back to them. Existing question text, reasoning, labels, criteria, semantic roles, highlight toggle and four-section hierarchy remain byte-preserved by insertion-only changes.

Deployment: local v1 snapshot inspected; repository search finds no consumer of this directory's snapshot (the fundamentals consumer resolves its own copy). C3 uses document-local c3card/c3flow maps. Preserve that snapshot and all neighboring sources/PDFs. Deploy the exact canonical v2 asset under practice_procedure_diagrams_v2.tex and input it only from the C4 map definitions.
