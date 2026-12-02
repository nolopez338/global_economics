from pathlib import Path
from fractions import Fraction as F
import json, hashlib
ROOT=Path.cwd();WORK=ROOT/'.build/g10_t2_versions_1_5_1_7';DEST=ROOT/'book/grade10/term_2/4-learning_evidences'
audit=json.loads((WORK/'verification.json').read_text());production=json.loads((WORK/'production.json').read_text());renders=json.loads((WORK/'render_results.json').read_text());links=json.loads((WORK/'all_links.json').read_text());models=json.loads((WORK/'models.json').read_text())
audit['production']=production;audit['rendering']=renders;audit['navigation']=links
audit['visual_review']={'pages':109,'all_pages_inspected':True,'findings':'Headers, tables, graphs, page breaks and two dedicated response sheets fit. Regular 10-dollar labels resolve crowding on the wider new blank axes. Inherited 0.8pt response-frame warnings have no visible clipping or overlap.'}
audit['delivered_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in DEST.iterdir() if p.is_file() and any(p.stem==d['name'] for d in production['documents']) and p.suffix in ('.tex','.pdf')}
name='G10_T2_L1_C1C2_versions_1_5_1_7_verification.json'
with (DEST/name).open('x',encoding='utf-8') as f:json.dump(audit,f,indent=2)
text=r'''# Versions 1.5–1.7: comparison and verification

Exactly three new exam–solution pairs were created at the explicitly requested names, directly from `G10_T2_L1_C1C2_exam_1.tex` and `G10_T2_L1_C1C2_exam_solution_1.tex`. Both source files govern; neither the unnumbered pair nor a previous alternate was used for derivation. Collision searches covered source and build-output locations; new artifacts were created exclusively. Each solution was calculated and verified before its student exam was derived. Existing subdivision rubrics and marking policies were retained, with only new targets and contextual wording adapted.

The live designated pair has **C1 = 8, C2 = 18, overall = 26 points**. Some earlier reports list 6/14/20; those claims conflict with the present sources and were not used. There are six questions and 18 scored tasks per pair. Every exam has four Letter portrait pages, including the two dedicated response sheets. Each new key has 27 pages.

## Created and updated deliverables

| Version | Student exam | Worked solution |
|---|---|---|
'''
for v in range(1,8):
    ex=f'G10_T2_L1_C1C2_exam_1_{v}';so=f'G10_T2_L1_C1C2_exam_solution_1_{v}'
    text+=f'| 1.{v} | [LaTeX]({ex}.tex) · [PDF]({ex}.pdf) | '+(f'[LaTeX]({so}.tex) · [PDF]({so}.pdf)' if v>=5 else 'Existing key unchanged')+' |\n'
text+=r'''
## Context comparison

All six questions have supplied narratives; there are no abstract or student-created-scenario exceptions. All monetary quantities remain in USD. None of the new settings requires an additional conversion, operand, measurement or assumption.

| Q | Designated source 1 | Read-only comparison contexts: unnumbered; 1.1; 1.2; 1.3; 1.4 | New 1.5 | New 1.6 | New 1.7 | Preserved mathematical roles |
|---|---|---|---|---|---|---|
| 1 | Meal reservations | Customer orders; workshop registrations; bicycle tours; energy-saving trials; archive licensing offers | Colony survival and winter beehive rental receipts, less a veterinary fee | Egg-laying events and egg sales, less feed cost | Gem discoveries in rock samples and sale proceeds, less assay cost | Three ordered independent Bernoulli outcomes; each success earns one amount, failure earns zero; multiply by success count, then subtract one cost |
| 2 | Distributor promotional credits | Supplier loyalty credits; utility rebates; packaging rewards; recording royalties; recovered-material sales | Daily takings at two vending machines | Earnings from two wind turbines in separate regions | Sale proceeds from two fishing traps | Two independent three-level monetary variables; nine ordered pairs; add exactly two payments; group to six sums |
| 3 | Produce-crate delivery fees | Parcel delivery; museum audio guides; cloakroom charges; design licences; soil mineral profiles | Telescope observing modes and operating charges | Water-treatment categories and costs | Fabric colour recipes and dye costs | Eight exclusive categories with given probabilities; paired mapping to four monetary values |
| 4 | Equipment-protection payouts | Warranty claims; sports assistance; theatre complaints; appliance recovery; research participation | Photography award categories and payments | Rental-deposit settlements and returns | Cooperative dividend categories and payments | Eight distinct outcomes; four paired monetary values; one voucher counted at face value |
| 5 | Travel-booking resolutions | Marketplace credits; course-service credits; courier credits; fragment conservation; fruit procurement | Drill-bit wear and refurbishment costs | Storm damage to forest parcels and restoration costs | Security incidents and response costs | Seven outcomes A–G; B←A, C←A, D←B, E=B, F←E, G=F; normalize seven coefficients; group 2/2/3 |
| 6 | Library fundraiser tickets | Market tickets; garden vouchers; shelter coupons; scrap lots; recovery files | Refunds on returned bottles with a sorting incentive and cap | Stamp purchases with a collection bonus and budget cap | Equipment rental modules with a mixed-equipment bonus and payment cap | Uniform unordered subsets of three physical objects; three value classes; conditional bonus before cap; nine compositions and seven grouped final values |

These replace the underlying activities, objects and measured quantities, rather than merely changing names, currencies or option order. The new Q1 keys consistently use S/F for success/failure. General sampling wording uses “distinct-item” to match the new objects.

## Mathematical procedure and numerical distinctness checks

The accompanying JSON records **272 corresponding steps per version**, including operation, operand count, operand values, result, dependencies and reasoning. It covers the designated source, the four existing comparable versions and the three new versions. The common Q1/Q2/Q6 models are additionally compared to the unnumbered original. Corresponding raw givens are checked independently of the step trace.

| Q | Preserved operation sequence and grouping | Outcome rows / support size |
|---|---|---|
| 1 | Three complements; eight three-factor independent products; contribution × success count, then subtract fixed cost; grouped sums; target mass for exactly two successes | 8 / 4 |
| 2 | Nine two-factor independent products and nine two-operand monetary sums; group equal sums; add the two ordered-outcome masses at the mixed-value target | 9 / 6 |
| 3–4 | Copy given category probabilities and monetary mappings; add exactly two probabilities per group; increasing-support cumulative prefixes; CDF jumps; boundary-aware event sums | 8 / 4 each |
| 5 | Four coefficient multiplications and two equality copies with the same dependency network; sum seven coefficients; solve normalization; multiply coefficients by baseline mass; group 2/2/3; CDF and event calculations | 7 / 3 |
| 6 | Population sum; binomial denominator; three binomial factors per composition, then multiply and divide; two face-value products and their sum; conditional bonus; cap; same two paired aggregations; CDF and event sums | 9 / 7 |

All replaceable givens, corresponding operands and non-forced results differ from their counterparts in the designated source, versions 1.1–1.4 and the other new versions. The common models additionally differ from the unnumbered original. All new Q3–4 category probabilities differ from corresponding original probabilities; original monetary values and corresponding Q5 likelihood factors were also checked. Repeated numerals in unrelated mathematical roles are not treated as corresponding retained data.

Exact rational calculations verify every PMF, normalization, cumulative prefix, jump and requested event. Independent polynomial convolution verifies Q1; independent two-variable convolution verifies Q2; exhaustive enumeration of physically distinct subsets independently verifies Q6. Each new PMF has the source's grouping pattern, support order, feasible signs and boundary rules. No special value removes a source operation. The larger likelihood coefficients and inventories use the same arithmetic and binomial procedures; their sizes were kept to the smallest feasible inventories in the search order.

| Q | Key new data: 1.5 / 1.6 / 1.7 | Answers to task (c): 1.5 / 1.6 / 1.7 |
|---|---|---|
'''
def answer(q,d):
    inds=([2],) if q==1 else (([4],) if q==2 else (([0,1],[3]) if q==3 else (([0],[2,3]) if q==4 else (([0],[2]) if q==5 else ([0,1,2],[5,6])))))
    return ', '.join(str(sum((F(d['masses'][i]) for i in group),F(0))) for group in inds)
for q in range(1,7):
    dat=[]
    for v in ('5','6','7'):
        d=models[v][str(q)]
        if q==1:dat.append('p='+','.join(str(float(F(x))) for x in d['p'])+f'; unit {d["unit"]}, cost {d["cost"]}')
        elif q==2:dat.append('values '+','.join(map(str,d['values']))+'; marginals '+','.join(str(float(F(x))) for x in d['p'])+' / '+','.join(str(float(F(x))) for x in d['r']))
        elif q in (3,4):dat.append('support '+','.join(map(str,d['support']))+'; PMF '+','.join(str(float(F(x))) for x in d['masses']))
        elif q==5:dat.append('multipliers '+','.join(map(str,d['ratios']))+f'; normalizer {d["den"]}; values '+','.join(map(str,d['values'])))
        else:dat.append('inventories '+','.join(map(str,d['counts']))+'; values '+','.join(map(str,d['values']))+f'; bonus {d["bonus"]}; cap {d["cap"]}; denominator {d["den"]}')
    text+=f'| {q} | '+' **/** '.join(dat)+' | '+' **/** '.join(answer(q,models[v][str(q)]) for v in ('5','6','7'))+' |\n'
text+=r'''
## Unavoidable numerical repetitions

The JSON explicitly lists each repeated corresponding field involving a new version and its justification. Equivalent fixed repetitions are grouped here:

- Institutional dates, question/task numbering, marks, criterion totals, four-point passing thresholds, the one-point penalty and response-sheet numbering are fixed assessment structure.
- Zero represents no receipt/charge, an absent category's contribution, no conditional bonus, an unsupported PMF value or the lower CDF tail. One is the probability normalization, upper CDF tail, complement minuend or an indicator value. Retaining these does not preserve a replaceable positive payment or probability.
- Q1's success counts 0–3, binary trial count and eight ordered outcomes; Q2's three possible levels and nine ordered pairs; and Q6's draw size three and composition coordinates are structural.
- Q5 sets a=P(A), so A has coefficient one. E=B and G=F are equality assignments; their implicit unit factors cannot change without adding multiplication steps absent from the source. The four replaceable likelihood multipliers and every non-forced derived coefficient/probability change across versions.
- Q6's high-value inventory must remain **two**. Raising it to three introduces composition (0,0,3); lowering it removes the two-high-value compositions. Both alter the required nine-row sample space and procedure. Consequently C(n,0)=1, C(2,2)=1, C(2,1)=2 and their structural factors recur. Both other inventories, all non-forced counts, the population total, denominator, probabilities, positive values, bonuses and caps change.
- The required aggregation makes (1,1,1) and (1,0,2) equal below the cap, forcing bonus = high value − low value. Two other compositions share the cap. Those equalities are preserved within each version, while the shared monetary values change across versions. Plot grids, axis limits, exact-fraction syntax and mathematical constants are presentation or method constants.

## Selection and dependent-outcome checks

No question asks for the winning decision option, so option-selection diversification does not apply. Q6 samples a random subset. Its coupled bonus/cap outcomes were verified together:

| Version | Shared uncapped amount from (1,1,1) and (1,0,2) | Shared cap from (0,2,1) and (0,1,2) |
|---|---:|---:|
| Source 1 | 28 | 30 |
| New 1.5 | 44 | 47 |
| New 1.6 | 48 | 51 |
| New 1.7 | 52 | 55 |

## Mark reconciliation and pair agreement checks

| Question | Criterion | Tasks (a), (b), (c) | Question total |
|---|---|---|---:|
| 1 | C1 | 1, 1.5, 1.5 | 4 |
| 2 | C1 | 1, 1.5, 1.5 | 4 |
| 3 | C2 | 0.5, 1.5, 1 | 3 |
| 4 | C2 | 0.5, 1.5, 1 | 3 |
| 5 | C2 | 2, 2, 1 | 5 |
| 6 | C2 | 2.5, 3, 1.5 | 7 |
| Total | C1 = 8; C2 = 18 | | 26 |

All 18 rubric sums per new key reconcile, including the source's task-(c) splits: Q3–5 are 0.5/0.5; Q6 is 0.5/1. The score matrices agree with the prompts. Proposed partial-credit subdivisions retain their status. PMF positivity/normalization checks carry no separate points, while deriving Q5 normalization and checking its relationships remain assessed; CDF checks retain their credit. Independent passing requirements, penalties, demonstrated-procedure rules and arithmetic-error follow-through policies are unchanged.

The exact question paragraphs, titles, data, units, numbering, scored task prompts and allocations agree within each pair. Worked answers and solution-only annotations are absent from student copies. Source-context identifiers were checked and removed from new narratives and worked answers.

## Version-header checks

Each exam 1.1–1.7 has a centered third line `VERSION 1.n`, immediately below the school year in the existing right-hand institutional cell, matching the requested expanded display. The cell widths, font styling and shared preambles are unchanged. Each new solution title carries the matching visible version, with V1.n also in PDF metadata. Byte-for-byte comparison confirms that exams 1.1–1.4 differ from their saved pre-task sources only by inserting their single version line; no extra local spacing change was needed.

## Compilation, rendering and navigation checks

All ten documents were compiled twice with pdfLaTeX in separate isolated build directories. The PDFs beside the sources exactly match the inspected build outputs. All seven exams remain four pages, and all three new keys remain 27 pages: **109 rendered pages inspected** using Poppler images, with independent PDFium text-bound checks. Header fit, readable tables and graphs, actual monetary spacing, CDF endpoints, page breaks, clipping/overlap and response space were checked. Wider new response axes use regular ten-dollar labels without changing graph or writing-area dimensions. All pages are Letter portrait.

The three new keys have no overfull-box, unresolved-reference or duplicate-label warnings. Student documents retain sixteen inherited 0.8-point horizontal-box notices per exam from response-table frames; inspection found no visible clipping, overlap or lost writing space. These remain deliberately unchanged in old exams because only their headers were authorized for editing. All 70 internal links per key resolve, with question/solution/contents destination pages matching the aux labels: **210 links, no errors**.

## Preservation and integrity checks

The pre-task hash baseline covers **482 artifacts**, including all pre-existing LaTeX sources, the assessment folder's existing outputs and the shared preamble tree. The only task changes to existing artifacts are the four authorized exam header insertions and their four refreshed PDFs. The designated source pair, unnumbered pair, all prior solution keys, other existing assessment artifacts and shared build dependencies remain unchanged. The build recorder identifies 31 repository inputs across these jobs; every pre-existing input is covered by the baseline.

An unrelated concurrent edit changed `.agents/skills/global-economics-exam/assets/template_exam.tex` after the baseline. It was already modified in the working tree at task start and received further edits during this task. This task did not edit that template, and it is not an input to these builds. Other concurrent skill/document moves observed in git status were likewise left untouched. Therefore the report claims preservation of the assessment sources and shared build dependencies, rather than an unchanged entire working tree. The JSON records this external change separately.

## Comparison limitations

The unnumbered original has different grouping structures in Q3–4 and a different likelihood network in Q5, and its first question's key explicitly states independence while its student prompt does not. It was inspected as a context/data comparison reference; exact procedural equivalence is assessed against the designated version-1 pair. Existing pairs 1.1–1.4 were checked from their current LaTeX; their keys were read-only references, and only their student headers were edited as authorized. There are no unresolved calculation, pairing, scoring or visible-layout defects. The inherited response-frame notices and unrelated concurrent template edit are disclosed above.

The complete step comparison, repeated-field justifications, navigation results, build-input coverage and delivered-file SHA-256 values are in [the verification JSON](G10_T2_L1_C1C2_versions_1_5_1_7_verification.json).
'''
with (DEST/'G10_T2_L1_C1C2_versions_1_5_1_7_report.md').open('x',encoding='utf-8') as f:f.write(text)
print('Created comparison report and full verification record.')
