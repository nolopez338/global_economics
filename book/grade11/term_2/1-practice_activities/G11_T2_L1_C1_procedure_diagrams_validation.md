# C1 procedure-map update and validation

Target: `G11_T2_L1_C1_practice.tex`. Review date: 2026-12-07.

## Inventory and scope

The captured input contained **no procedure-summary diagrams and no diagram-helper inputs**. Its two introductory examples, five general problems (two worked tasks each) and two advanced problems (two worked tasks each) were already explained and solved. No independent or assessed answers were added.

The update adds **18 maps without duplicate placements**: two detailed introductory maps, two symbolic maps following the written procedure, and 14 compact actual-value summaries. Each summary follows its existing reasoning and precedes the original return navigation. Titles and maps are unbreakable; a page-break penalty keeps the following navigation with the summary. Original headings, criteria, mathematics, questions, tables, labels and navigation commands remain intact.

### Family, stages and dependencies

| Family | Stages | Cases and actual dependencies |
| --- | --- | --- |
| `cOneMatch` | Define the group; name population parameters; read/calculate sample statistics | Population scope supplies population parameter identities. Selected units supply sample statistics. Separate vertical lanes preserve these dependencies. Corresponding quantities estimate the same measure in the population; the map does not imply exact equality or a causal sample-to-population transformation. |
| `cOneCompare` | Check scope and measures; identify the two cases; compare summaries; interpret | Redraw, expanded-scope and benchmark cases retain their original identities. Two case outputs feed separate ports of the wide comparison card. Both are required by subtraction; the June benchmark inputs are stated explicitly inside the final advanced comparison. The introductory case matches draws to targets and explicitly withholds an unavailable numerical difference. |

The first five contexts retain mean, standard deviation and proportion. The retailer retains two means, fee SD and two proportions. The processor retains two means and two proportions, both July draws, June population benchmarks and all eight draw-to-June differences. The market's second sample size and count remain unspecified.

### Exact insertion anchors

Every row below means **after the reasoning under the original label and before its next `\secInicio`**. The two symbolic maps appear in the listed order at the same procedure anchor.

| Map label | Existing reasoning anchor | Map command |
| --- | --- | --- |
| `map:c1-intro-match` | `subsec:c1-population-and-sample` | `\COneIntroMatch` |
| `map:c1-intro-compare` | `sol:c1-quick-check` | `\COneIntroCompare` |
| `map:c1-symbolic-match` | `subsec:c1-procedure` | `\COneSymbolicMatch` |
| `map:c1-symbolic-compare` | `subsec:c1-procedure` | `\COneSymbolicCompare` |
| `map:c1-1-a` | `sol:c1-1-a` | `\COneMarketMatch` |
| `map:c1-1-b` | `sol:c1-1-b` | `\COneMarketCompare` |
| `map:c1-2-a` | `sol:c1-2-a` | `\COneCheckoutMatch` |
| `map:c1-2-b` | `sol:c1-2-b` | `\COneCheckoutCompare` |
| `map:c1-3-a` | `sol:c1-3-a` | `\COneTransitMatch` |
| `map:c1-3-b` | `sol:c1-3-b` | `\COneTransitCompare` |
| `map:c1-4-a` | `sol:c1-4-a` | `\COneCoffeeMatch` |
| `map:c1-4-b` | `sol:c1-4-b` | `\COneCoffeeCompare` |
| `map:c1-5-a` | `sol:c1-5-a` | `\COneLoansMatch` |
| `map:c1-5-b` | `sol:c1-5-b` | `\COneLoansCompare` |
| `map:c1-retailer-a` | `sol:c1-merchant-fees-a` | `\COneRetailerMatch` |
| `map:c1-retailer-b` | `sol:c1-merchant-fees-b` | `\COneRetailerCompare` |
| `map:c1-processor-a` | `sol:c1-settlement-a` | `\COneProcessorMatch` |
| `map:c1-processor-b` | `sol:c1-settlement-b` | `\COneProcessorCompare` |

The introductory maps link to `subsec:c1-procedure`; the symbolic maps link back to their respective detailed introductory maps. The notation reference and its original example links are retained.

## Routing checks

All 36 document arrow shafts use cardinal boundary ports. Matching maps use the canonical orthogonal `\PPConnect`. Comparison maps use vertical shafts with target coordinates projected from each case's south port onto the wide result's north boundary. Thus both endpoints share x exactly; every shaft, including entry and exit, is vertical. There are no annotation leaders, exterior routes, structural crossings, shared trunks or ambiguous junctions in this document. Inter-row space reserves clearance for arrowheads. Cards remain neutral white with thin gray borders and their permitted subtle card corners; connector styles explicitly use sharp corners.

The existing canonical fixture builder was also run in a task-owned temporary directory with `--audit-connectors`: enabled and disabled builds each settled in two passes, with 64 audited segments and zero violations. Its four pages exercise sequences, parallel forks, genuine joins, unequal cards, exterior feedback, lateral ports and crossings distinguished from junctions. All fixture pages were rendered in enabled, disabled and grayscale settings for visual review. These synthetic fixtures supplement the actual document's repository-renderer variants.

The PDF shaft inspector checks canonical gray strokes after PDF transforms. It excludes filled arrowheads, card borders and other stroke palettes. Segment checks do not prove clearance; rendered inspection is required separately.

## Mathematical and source checks

- Removing only the two added inputs and 18 map calls reconstructs the captured original source exactly after newline normalization.
- All 14 original worked-task labels remain, and each has exactly one following compact map before return navigation.
- Independently checked 16 count/sample-size proportions, 32 numerical subtractions, percentage-point interpretation, units and the four scope/sample-size changes.
- Retained unknown parameters, the distinction between a sample and its size, each measure's condition, and the limitation of sample comparisons for population conclusions.
- Reused the existing population/sample/count, mean, SD and proportion highlight roles. No semantic color definition or renderer was changed; the delivered highlight toggle is preserved.
- No genuine mathematical graph occurs in the target or the new maps. **No sloping-graph conflict exists; no mathematical geometry was staircased.**

## Changed delivery files and isolation

1. `G11_T2_L1_C1_practice.tex`: two private inputs and 18 map calls.
2. `G11_T2_L1_C1_procedure_diagrams.tex`: C1 family definitions and map content/layout.
3. `c1_support/practice_procedure_diagrams.tex`: exact current canonical v2.1 snapshot, private to C1.
4. `G11_T2_L1_C1_practice.pdf`: matching verified output, replaced only after final inspection.
5. This validation report.

No shared preamble, palette, registry, deployed neighboring helper or skill asset was edited by this task. Other chats changed several neighboring sources during this run; those concurrent changes were preserved and are identified in the temporary source-check report, rather than claimed as hash-unchanged. No neighboring document was rebuilt by this task.

## Build, render and navigation verification

**Passed.** Built from the activity directory with pdfLaTeX through `latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error`, with an absolute task-owned `-outdir`. The enabled build settled after four passes, including the layout corrections; the disabled build was rebuilt after each relevant correction and settled. No undefined references, rerun requests, duplicate destinations, missing glyphs, diagram-library warnings or overfull vertical boxes remain.

| Check | Enabled | Disabled | Grayscale |
| --- | --- | --- | --- |
| Actual repository preamble and highlight renderer | Yes | Yes; only the temporary copy toggles highlights off | Rendered from the final enabled PDF |
| PDF pages | 29 | 27 | 29 rendered |
| Canonical structural shafts / serialized segments | 36 / 72; zero nonorthogonal strokes | 36 / 72; zero nonorthogonal strokes | Same final PDF geometry; checked visually |
| Named destinations / internal links | 89 / 184; no errors | 87 / 181; no errors | Same PDF destinations |
| Manual inspection | Every final page, 1–29 | Every affected diagram at reading size | Every affected diagram at reading size |

All 18 diagrams were inspected in each setting, including every entry and exit, shaft segment, arrowhead, card boundary, formula, highlight, label and interpretation. No collisions or clipped diagram content were found. Normal-size type is retained throughout; no scaling or negative-spacing repair was introduced. The native document routes have no bends or crossings because the dependency lanes and target ports align vertically. The separately inspected routing fixtures cover crisp bends and crossing/junction distinctions.

| Diagram | Enabled / grayscale page | Disabled page |
| --- | --- | --- |
| Introductory matching | 3 | 3 |
| Introductory redraw/redefinition | 4 | 3 |
| Symbolic matching; symbolic comparison | 9; 9 | 8; 8 |
| Market tasks 1; 2 | 11; 12 | 10; 11 |
| Checkout tasks 1; 2 | 13; 14 | 12; 13 |
| Transit tasks 1; 2 | 15; 17 | 14; 16 |
| Coffee tasks 1; 2 | 18; 19 | 17; 18 |
| Loan tasks 1; 2 | 20; 22 | 19; 20 |
| Retailer tasks 1; 2 | 24; 26 | 22; 24 |
| Processor tasks 1; 2 | 27; 29 | 25; 27 |

The style was calibrated against the required Grade 10 C3 reference's page 5. Final reading-size images are in `enabled/final-render/`, `disabled/final-render/` and `grayscale/final-render/` under the evidence directory. Fixture pages 1–4 were inspected in all three settings.

### Residual diagnostics and conflicts

- **No unresolved routing or mathematical-graph conflict.** All required diagram placements and all three visual modes were checked.
- One unchanged notation-table entry gives a **1.75208 pt horizontal overflow warning**: the population-standard-deviation concept in the enabled notation reference (page 7). Inspection shows the label and marker remain clear of the neighboring definition. It was retained to keep this diagram task local; no warning was suppressed.
- PDFium clips part of the repeated notation-table header in its page-8 image. An independent Poppler rendering (`enabled/page8-poppler.png`) shows the complete header with normal page clearance. This is a rendering discrepancy, not missing PDF content. All diagrams render completely in the inspected PDFium images.
- An attempted intermediate preview encountered a PDF still being written. It was discarded as evidence; all final checks and images use the settled output.
- No validation check required for this task remains unperformed. The final enabled PDF was copied beside the source only after inspection, with a matching SHA-256 hash checked against the isolated build.

Evidence is kept under `tmp/c1-orthogonal-review-20261207/`: captured source, hashes, insertion inventory, task-specific arithmetic/content checks, build logs, PDF path audits, navigation reports and rendered page images. Existing reusable validation tools were used; no new general-purpose validation asset was needed.

## Subsequent conceptual and card revision — 2026-12-07

This revision retains the preceding family/dependency inventory and all 18 insertion anchors. The results below supersede the earlier page counts, diagnostics and page-location table for the current delivery.

### Content and source preservation

- Expanded the electricity-bill introduction to distinguish a parameter's definite value for a fixed population and measure from investigators' incomplete knowledge. The concise, explicitly separate omniscient-observer analogy does not replace the mathematical definition. Practical census obstacles and the complete, accurate register exception connect to the existing June benchmarks.
- Added a clearly hypothetical engineering/social-science degree comparison with common location, period, age/degree eligibility, employment scope, earnings measure and units. It distinguishes observed sample differences from population differences, sampling variation from selection bias, averages from individual comparisons, and association from causation. No empirical earnings claim or invented numerical earnings result is made.
- Added a short estimation-quality preview for sample mean/population mean and sample SD/population SD, with no general ranking of estimators and no formal inferential procedures.
- All seven Task 1 sample cards now have separate, ordered quantity entries matching their parameter cards: three quantities in each general problem, five in the retailer and four in the processor. The advanced entries identify their contextual meanings. No bullets, values, subscripts or units were removed.
- All seven Task 2 result cards now use the existing component-level semantic highlights for symbols, substitutions, differences and percentage-point results. June population benchmarks retain the population macros; July samples and differences depending on those samples retain the sample macros. Operators and units remain outside the wrappers. The introductory and symbolic comparison cards also retain consistent sample/population treatments.
- Source comparison against the captured working copy confirms unchanged original labels and unchanged content from the notation section onward, apart from one local SD concept-label wrap and two pagination directives. Thus official C1 wording, existing tasks, data, calculations, assessment boundaries and navigation are preserved. No shared renderer, registry, palette or helper was edited.
- The task-specific content check independently verified 26 fraction occurrences and 36 numerical subtraction occurrences. These include repeated summaries, both July draws and all June benchmark subtractions. Percentage-point conversions and contextual meanings were checked manually.

### Compilation and navigation

Both variants were built with the existing pdfLaTeX/latexmk toolchain from the activity directory into isolated directories under `tmp/c1-concepts-20261207/`. Final builds settled successfully with **no LaTeX warnings, overfull/underfull boxes, missing glyphs or unresolved references**. The earlier 1.75208 pt notation-table warning was repaired locally by allowing a break between the highlighted concept's words. The delivered highlight toggle remains commented, as supplied.

| Final check | Highlights enabled | Highlights disabled |
| --- | --- | --- |
| Physical pages | 29 | 28 |
| Internal links checked | 188 | 185 |
| Navigation errors | 0 | 0 |
| Canonical connector shafts / serialized segments | 36 / 72 | 36 / 72 |
| Nonorthogonal connector violations | 0 | 0 |

The enabled PDF has 90 named destinations. Evaluated criteria remains visible and unnumbered on the title/contents page and absent from the contents and PDF outline. Original task-to-solution, contents, problem-list and return-link patterns were checked against the preserved labels and actual PDF destinations.

### Rendered inspection

Every final enabled page (1–29) was rendered at 110 dpi and inspected. All 18 diagrams, including each revised Task 1 and Task 2 card, were reviewed individually with highlights enabled, disabled and in grayscale. Formula wrapping, complete subscripts, highlights, units, card padding, arrow entry/exit clearance and return navigation remain readable. The last comparison fits at the original document type size; no whole-diagram scaling or font reduction was used. The transit problem opening now stays together, and the final explanatory paragraph is kept off a one-word continuation before the final map.

| Diagram | Enabled / grayscale page | Disabled page |
| --- | --- | --- |
| Introductory matching; comparison | 3; 4 | 3; 4 |
| Symbolic matching; comparison | 9; 9 | 9; 9 |
| Market tasks 1; 2 | 11; 12 | 11; 12 |
| Checkout tasks 1; 2 | 13; 14 | 13; 14 |
| Transit tasks 1; 2 | 16; 17 | 15; 17 |
| Coffee tasks 1; 2 | 18; 19 | 18; 19 |
| Loan tasks 1; 2 | 20; 22 | 20; 21 |
| Retailer tasks 1; 2 | 24; 26 | 23; 25 |
| Processor tasks 1; 2 | 27; 29 | 26; 28 |

Final evidence is in `enabled/delivery-render/`, `disabled/delivery-render/` and `grayscale/delivery-render/` under `tmp/c1-concepts-20261207/`, alongside source snapshots, build logs, link reports, connector audits and the task-specific content check. Intermediate renders were superseded after pagination repairs. No new general-purpose validation helper was created; existing skill validators were reused.

No unresolved conceptual, mathematical, routing or visual verification limitation remains. The delivery PDF was replaced only after final inspection, and its SHA-256 hash matches the isolated enabled build.
