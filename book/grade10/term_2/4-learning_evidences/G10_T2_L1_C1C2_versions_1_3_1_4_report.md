# Versions 1_3 and 1_4: generation and verification report

Exactly two additional exam–solution pairs were derived directly from the designated `G10_T2_L1_C1C2_exam_1.tex` and `G10_T2_L1_C1C2_exam_solution_1.tex`. The explicit source solution and requested output filenames govern. Availability was checked before exclusive creation; no existing artifact was overwritten.

Both exams retain the base's English, institutional information, grading policies, six questions, task labels, score matrix, Letter portrait format and two dedicated response sheets. Each exam has 4 pages; each solution has 27 pages. The solution-first calculations were verified before deriving the student copies and finalizing the 18 partial-credit tables in each key. All eight final files are beside this report.

## Context comparisons and mathematical roles

The original unnumbered pair and pairs 1_1 and 1_2 were inspected read-only. They were comparison references only. All six questions contain supplied narratives; there are no abstract or student-created-scenario exceptions. All quantities remain in USD, with no additional measurements, conversion steps or assumptions.

| Q | Designated base 1 | Other inspected contexts: original; 1_1; 1_2 | New 1_3 | New 1_4 | Preserved quantity-to-role mapping |
|---|---|---|---|---|---|
| 1 | Three meal reservations | Customer orders; workshop registrations; bicycle tours | Independent energy-saving trials | Independent archive licensing offers | Success/acceptance earns one amount; failure/rejection earns zero; deduct one fixed cost; ordered independent Bernoulli trials |
| 2 | Two distributor promotional credits | Supplier loyalty credits; utility rebates; packaging rewards | Two sound recordings' monthly royalties | Two recovered-material batches' inspection-dependent sale payments | Two independent three-level monetary outcomes; retain order; add the two payments |
| 3 | Produce-crate delivery fees | Parcel delivery; museum audio guides; festival cloakroom | Digital-design licence categories | Soil-sample mineral profiles | Eight exclusive categories with supplied probabilities; pairwise grouping into four monetary charges |
| 4 | Equipment-protection payouts | Warranty claims; sports assistance; theatre complaints | Appliance disposal agreements and recovery proceeds | Field-research participation and compensation | Eight named exclusive outcomes; four paired monetary values; value one voucher at face value |
| 5 | Travel-booking resolution credits | Marketplace likelihood credits; course-service credits; courier-service credits | Archaeological-fragment conservation charges | Fruit-lot quality grades and procurement payments | Seven named outcomes A–G, same likelihood dependency network, grouping 2/2/3 into three monetary values |
| 6 | Library fundraiser tickets | Community-market tickets; garden fundraiser vouchers; animal-shelter coupons | Physically distinct scrap lots and salvage payments | Physically distinct recovery files and commissions | Uniform unordered subsets of three; three value classes; conditional mixed-class bonus before a payment cap |

These changes replace the underlying activities and measured quantities, rather than merely renaming participants or places. The general instruction now says “distinct-item subsets” so it applies to lots and files without retaining the old ticket context.

## Procedure and numerical checks

The audit records 241 corresponding arithmetic steps per new version, with operations, operand counts, values, results and dependencies, compared against the base and inspected alternates. Each new version has the same step sequence and arities as the base. The complete record is in `G10_T2_L1_C1C2_versions_1_3_1_4_verification.json`.

| Q | Preserved procedure | Outcome rows / grouped support size |
|---|---|---|
| 1 | Three complements; eight three-factor products; contribution × success count, then subtract cost; group; retrieve the exact-two-success mass | 8 / 4 |
| 2 | Nine two-payment sums and two-factor probability products; group equal sums; add the two mixed-payment masses | 9 / 6 |
| 3–4 | Map supplied category probabilities; add exactly two masses per group; cumulative prefixes; CDF jumps; boundary-aware event sums | 8 / 4 each |
| 5 | Translate B←A, C←A, D←B, E=B, F←E, G=F; normalize seven coefficients; obtain seven probabilities; group 2/2/3; CDF and event probabilities | 7 / 3 |
| 6 | Three binomial factors per composition; divide by total subsets; add face values, conditional bonus, then cap; retain both two-composition aggregations; CDF and event sums | 9 / 7 |

All replaceable givens differ from their corresponding roles in the inspected versions and the other new version. All non-forced corresponding intermediate operands and results also differ. Exact rational arithmetic verifies every PMF, cumulative sum and requested event. Independent polynomial/convolution checks verify Q1–2; exhaustive enumeration of all physical subsets independently verifies Q6.

| Q | Key new data, 1_3 | Key new data, 1_4 | Verified answers to (c), 1_3 / 1_4 |
|---|---|---|---|
| 1 | Success probabilities 0.30, 0.45, 0.55; contribution 12; cost 7; target 17 | 0.80, 0.65, 0.35; contribution 14; cost 10; target 18 | 1299/4000 / 963/2000 |
| 2 | Values 0,6,14; first probabilities .45,.35,.20; second .25,.35,.40; target 20 | Values 0,7,16; first .50,.15,.35; second .55,.10,.35; target 23 | 21/100 / 7/80 |
| 3 | Support 0,7,14,27; PMF .15,.32,.33,.20; thresholds 14,27 | Support 0,8,15,29; PMF .31,.38,.10,.21; thresholds 15,29 | (47/100,1/5) / (69/100,21/100) |
| 4 | Support 0,9,20,32; PMF .34,.33,.17,.16; thresholds 9,20 | Support 0,10,21,35; PMF .12,.24,.31,.33; thresholds 10,21 | (17/50,33/100) / (3/25,16/25) |
| 5 | Multipliers 5,4,5,5; coefficients 1,5,4,25,5,25,25; denominator 90; values 0,10,19 | Multipliers 6,5,6,6; coefficients 1,6,5,36,6,36,36; denominator 126; values 0,11,21 | (1/15,11/18) / (1/18,13/21) |
| 6 | Inventories 6,6,2; values 0,7,17; bonus 10; cap 36; denominator C(14,3)=364 | Inventories 7,8,2; values 0,8,19; bonus 11; cap 41; denominator C(17,3)=680 | (50/91,57/182) / (359/680,183/680) |

## Unavoidable repetitions

- Institutional dates, question/subpart numbering, criteria, marks, passing thresholds, penalties, prescribed outcome counts and grouping sizes are assessment structure, not replaceable problem data.
- Zero means no receipt, no charge or no bonus. Its use preserves the base's monetary mapping and absence of an extra payment term. Probability normalization, CDF tails, unsupported PMF values and the zero-success gross amount necessarily retain 0 or 1.
- Q1's success counts 0–3, the two binary outcomes, the eight triples, Q2's three levels and nine ordered pairs, and Q6's composition coordinates and draw size three remain fixed by the required sample spaces and operand counts.
- Q5's coefficient of A is 1 because `a=P(A)`. The equality assignments E=B and G=F remain equality assignments: changing their implicit unit factors would introduce multiplication steps absent from the base.
- Q6's high-value inventory remains **2**. Raising it to 3 adds composition (0,0,3); lowering it removes compositions with two high-value items. Both changes violate the required nine compositions. Binomial identities C(n,0)=1, C(2,2)=1 and C(2,1)=2 therefore recur. The other two inventories, total population, denominator, non-forced counts, probabilities, face values, bonuses and caps all change.
- Grouping forces equal final values for compositions (1,1,1) and (1,0,2), and forces the two capped compositions to agree within a version. Their common monetary values differ across versions. Repeated numerals in exact-fraction notation or graph grids are representation/plotting constants, not retained problem givens. The JSON audit lists every repeated corresponding operand explicitly.

## Selection outcomes

No question asks students to select a winning investment, project or answer option. Q6 selects a random subset, so winner diversification is not applicable. Its dependent payout outcomes were verified jointly:

| Version | Shared uncapped payout from (1,1,1) and (1,0,2) | Cap shared by (0,2,1) and (0,1,2) |
|---|---:|---:|
| Original | 24 | 25 |
| Base 1 | 28 | 30 |
| 1_1 | 20 | 22 |
| 1_2 | 24 | 27 |
| New 1_3 | 34 | 36 |
| New 1_4 | 38 | 41 |

## Score reconciliation and production verification

| Question | C1 | C2 | Task allocations (a,b,c) |
|---|---:|---:|---|
| 1 | 3 | — | 1,1,1 |
| 2 | 3 | — | 1,1,1 |
| 3 | — | 2 | .5,1,.5 |
| 4 | — | 2 | .5,1,.5 |
| 5 | — | 4 | 1,2,1 |
| 6 | — | 6 | 1.5,3,1.5 |
| **Total** | **6** | **14** | **20 overall** |

All 18 rubric totals per key reconcile exactly, including the official (c)(i)/(ii) splits. Proposed subdivisions retain their proposed status. The exclusions for separate PMF positivity/normalization credit, assessed Q5 normalization and relationship checks, and assessed CDF verification are preserved. Both criteria retain their independent four-point passing requirements and all original marking policies.

Statements, titles, tasks, data, units, tables, numbering and allocations agree within each new pair. Each document was built twice with pdfLaTeX in its own isolated build directory. All 62 rendered pages were visually inspected, including response-sheet space, table fit, actual monetary graph spacing and CDF endpoints. Contents and return-link destinations resolve. Final logs have no overfull boxes, undefined references or duplicate labels. The inherited epstopdf package emits only a harmless disabled-shell-escape warning; no EPS conversion is required.

SHA-256 comparisons confirm that all **102 pre-existing artifacts** recorded in the assessment and shared-preamble trees remain unchanged, including prior sources, PDFs and build outputs. Recorder files confirm that all repository dependencies used by the builds were covered by that baseline.

**Comparison limitation:** the unnumbered original has different grouping structures in Q3–4 and a different likelihood network in Q5. It was checked for context and corresponding given-data distinctness; procedural equivalence is asserted against the explicitly designated base, not against those structurally different original questions. The new versions require no additional mathematical concepts or operation steps; larger integer inventories and likelihood coefficients provide the requested numerical separation.
