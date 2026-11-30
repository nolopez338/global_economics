"""Write the requested task handoff from this C4 activity's verified inventories."""
from pathlib import Path
import json,re,hashlib
here=Path(__file__).parent
root=here.parents[1]
source=root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C4_practice.tex'
s=source.read_text(encoding='utf-8')
content=json.loads((here/'content-checks.json').read_text())
pdf=json.loads((here/'pdf-checks.json').read_text())
lines=s.splitlines()
def line(needle): return next(i for i,t in enumerate(lines,1) if needle in t)
rows=[]
for label,count in content['solution_coverage'].items():
    rows.append(f"  {label}: source line {line('% BEGIN procedure summary '+label)}; {count} panels; solution begins on PDF page {pdf['verified_labels'][label][0]}.")
report=f'''C4 MATHEMATICAL PROCEDURE DIAGRAM HANDOFF

Deliverables
  Updated source: {source.name} (filename preserved)
  Matching PDF: {source.with_suffix('.pdf').name}; {pdf['pages']['on']} pages; highlights enabled.
  Required local support: practice_procedure_diagrams.tex, neutral library v1.0.

Scope and preservation
  Every original source line survives unchanged and in its original order.
  The exact C4 criterion, English language, four sections, all questions,
  contexts, numerical data, worked reasoning, tables, rounding rules, legends,
  semantic macro definitions and navigation calls are preserved.
  Changes consist of family declarations, explanatory additions, diagram
  integration, positive space reservations and final-panel/navigation grouping.
  No independent task has been newly solved.

Family and stage inventory (definitions are independent of example values)
  c4-forward:
    known: Knowns and confidence
    cutoff: Construction cutoff
    uncertainty: SE and margin
    bounds: Endpoints and width
    decision: Interpret and check
  c4-recover-n:
    known: Report knowns (L,U,C,z*,sigma; unknown x-bar,n)
    center: Midpoint and half-width
    recover: Recover sample size
    rebuild: Reconstruct endpoints
    decision: Interpret and check
  c4-recover-sd:
    known: Report knowns (L,U,C,z*,n; unknown x-bar,sigma)
    center: Midpoint and half-width
    recover: Recover population SD
    rebuild: Reconstruct endpoints
    decision: Interpret and check
  c4-rounded:
    known: Report precision
    center: Midpoint and half-width (explicit provisional exact assumption)
    test: Candidate construction (labeled forward-check extension)
    rounded: Compare rounded outputs
    decision: Interpret and check
  Related inverse families reuse stage IDs and common declaration fragments.
  Each full family is factored into linked 3-stage and 2-stage panels; continuation
  text identifies the carried values, units and same-lane relationships.
  Each inverse report has its own knowns and unknowns. Only completed recoveries
  are compared; no reports are combined as simultaneous equations.

Introductory and symbolic anchors
  ex:intro-one / diag:intro-forward: line {line('label{{diag:intro-forward}}') if False else line('label{diag:intro-forward}')}; courier 420,50,100,95%,1.96.
    Detailed forward chain follows the original reasoning.
  ex:intro-two / diag:intro-sd: line {line('label{diag:intro-sd}')}; warehouse endpoints 48.355,51.645;
    midpoint 50, half-width 1.645, n=100, cutoff 1.645, recovered sigma=10 USD.
  diag:intro-n: line {line('label{diag:intro-n}')}; explicitly labeled reverse check of that
    same warehouse record, with sigma=10 known and n temporarily hidden.
    n=(1.645*10/1.645)^2=100 pallets; no invented independent scenario.
  diag:intro-rounded: line {line('label{diag:intro-rounded}')}; exact versus rounded warehouse
    limits, provisional inversion, candidate n=100 and n=64, and mean 50.05.
  Relationships and practice procedure: line {line('Relationships and practice procedure')}.
  diag:symbolic-families: line {line('label{diag:symbolic-families}')}; three base symbolic chains.
  diag:symbolic-rounded: line {line('label{diag:symbolic-rounded}')}; precision explanation and
    symbolic candidate/rounding extension. All four chains link to their detailed
    introductory explanations. The original four-column notation reference is intact.

Worked placement coverage (all after completed reasoning and before secInicio)
{chr(10).join(rows)}
  Total: 48 panels = 8 introductory + 8 symbolic + 32 worked-summary panels.
  Each of the three forward solutions covers all four n/confidence combinations,
  with two aligned confidence lanes per sample size and linked endpoint panels.
  Each inverse solution includes both reports as separate aligned lanes.
  Advanced 1 has separate Audit A n recovery, Audit B sigma recovery, and B's
  subsequent 99% construction and width comparison. Advanced 2 includes all three
  rounded-report counterexample records (two counts and an alternative mean).

Independent mathematical checks
  12 forward cases checked exactly using decimal arithmetic, including SE,
  stated cutoff, margin, both endpoints and total width.
  15 independent inverse records checked (12 general reports, both advanced audits,
  and the warehouse introduction). For each: midpoint and half-width; recovery
  of n and sigma independently; and forward reconstruction of both endpoints.
  General n recoveries: couriers 64 and 100; pallets 36 and 100; shipments 81 and 144.
  General sigma recoveries: couriers 80 and 60; pallets 12 and 18; shipments 24 and 32.
  Advanced audits: x-bar_A=x-bar_B=60; n_A=64; sigma_B=12; SE_A=2; SE_B=1.5.
  Widths: 7.84 and 5.88 USD; ratio 0.75=12/16.
  Audit B at 99%: E=3.864; endpoints [56.136,63.864]; W=7.728;
    5.88 < 7.728 < 7.84. Equal observed means do not prove equal population means.
  Six rounding counterexamples checked through forward construction and rounding:
    Warehouse: (x-bar,n)=(50,100),(50,64),(50.05,100), all display [48,52].
    Courier: (410,60),(410,64),(410.05,64), all display [390,430].
  Provisional exact inversions: 67.650625 and 61.4656, respectively.
  No recovered historical count is rounded upward. Ceiling 62 is explicitly
  identified as the different minimum-planned-sample-size calculation.
  Confidence/significance, population SD/SE, and means/individual observations
  are distinguished in explanations and checks. Reporting requirements agree
  with the original conclusions.

Deployment and dependencies
  Compared the existing local deployment with the canonical skill asset before
  integration; they were byte-identical, so no overwrite or migration was needed.
  No existing local input consumer was found at that initial inspection.
  Support SHA-256: {hashlib.sha256((source.parent/'practice_procedure_diagrams.tex').read_bytes()).hexdigest()}.
  The source inputs support by filename after its established preamble/highlights.
  Production build runs from the source directory and uses the declared relative
  repository preamble paths, with no skill-asset TEXINPUTS lookup or absolute input.
  The support library loads its own TikZ/amsmath/xparse/arrows.meta/positioning
  dependencies and preserves the existing highlight toggle and semantic roles.
  No shared preamble, palette, renderer or authoritative skill asset was modified.

Build, PDF and render validation
  pdfLaTeX via latexmk, isolated tmp/c4-diagrams/final-build and off directories.
  Repeated passes until contents, labels and references settled; final logs checked
  for errors, overfull boxes, reserved-height warnings, missing glyphs, undefined
  references, duplicate labels/destinations and outstanding rerun requests.
  Final enabled and disabled PDFs: {pdf['pages']['on']} and {pdf['pages']['off']} pages.
  {len(pdf['verified_labels'])} source labels checked against PDF named destinations and page numbers;
  {len(pdf['links'])} internal link annotations resolve. Every referenced affected anchor,
  task-to-solution target, problem link and return-link pattern was checked.
  Evaluated criteria remains absent from the PDF outline and numbered contents.
  Numerical digit inventory identical across toggles: {pdf['numerical_digit_inventory_equal']}.
  Full extracted character inventory identical: {pdf['extracted_character_inventory_equal']}.
  Whitespace-normalized extracted text identical: {pdf['normalized_text_equal']}.
  Full extraction equality is not asserted: TeX math font styles encode some
  radicals and large parentheses differently in the two PDFs. Page-count and
  contents-page-number changes are also expected (62 enabled versus 59 disabled).
  Source/toggle inspection and all 48 rendered three-mode panel comparisons
  verified the actual mathematics, words, values, units and connectors remain.
  Every final page rendered and visually reviewed. Every diagram inspected at
  normal reading size in enabled, disabled and grayscale views; stage order,
  lane alignment, substitutions, units, wrapping, borders, arrow entry/exit,
  panel continuation, page fit, nearby text and return navigation reviewed.
  Repairs: panel-title page separation; arrowheads moved into clear inter-stage
  gaps; excess lane spacing adjusted; final panel, closing text and navigation
  kept in one natural-size block to prevent arrow-only pages.
  No diagram scaling, tiny fonts, negative spacing or new mathematical colors.

Isolated API integration fixture
  Copied the actual home-practice scaffold and neutral library into a fresh fixture
  directory; declared the repository preamble dependency explicitly.
  Exercised detailed/symbolic/compact modes, repeated input and pictures, two shared
  input cases, a three-case extension with an additional operation, a distinct
  inverse family, long headings/multiline math, a table panel, branches/merge and
  linked panels. Enabled and disabled builds settled; all three fixture pages
  inspected in both modes and grayscale. No layout or reserved-height warnings.

Validation assets and limits
  Reused the update-latex-complete PDF review renderer. Additional scripts in this
  task's temporary directory encode this particular C4 source, expected cases,
  labels and report; no new general-purpose skill validator was introduced.
  Rectangle inventories and clean logs support inspection, and do not constitute
  automatic overlap detection. Mathematical and visual checks were also performed.
  Unresolved document issues: none found in the requested scope. Full-text PDF
  extraction equality is a validation limitation, addressed by numerical checks
  and rendered mathematical inspection, not an unresolved visible glyph defect.
  The normal repository preamble remains a declared dependency when sharing
  the LaTeX source. The build tool emitted a harmless Perl locale fallback notice;
  the final LaTeX logs have no errors or layout/reference warnings.
'''
(here/'validation-report.txt').write_text(report,encoding='utf-8')
print('Wrote task handoff:',here/'validation-report.txt')
