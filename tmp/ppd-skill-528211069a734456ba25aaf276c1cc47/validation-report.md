# Skill update validation

Changed only the four requested skill files (plus isolated temporary evidence):
- SKILL.md
- references/procedure_diagrams.md
- references/validation.md
- assets/practice_procedure_diagrams.tex (version 2.0)

## Reference inspection
Rendered and visually inspected the captured Grade 10 page 5 titled
'Task 1 summary: shared states and induced distributions', and Grade 11 pages 3-6.
Traced CThreeIntroOneSpacedDiagram, its CThreeModelIntroOne optional-argument
wrapper, c3card/c3flow/c3arrow, and CThreeDistributionPair.
The captured positive page, rather than another diagram, guided acceptance.

## Design and API
The new default is compact individually framed white cards, natural heights,
optional content-fitting widths, vertical reasoning, parallel case columns,
wide transformations, aligned representation/graph rows and restrained neutral
connectors. Logical family identities and dependency definitions are separate
from physical row/card placement. No universal probability template is imposed.
Instructional responsibilities, semantic-macro ownership and portable local
copy-and-input deployment remain in place. The guide documents compatibility,
obsolete dimension keys, changed default arrow anchors and deliberate migration.
No deployed snapshot was overwritten.

## Builds and visual review
All accepted fixtures were compiled twice with pdflatex. Review used 108-dpi
full-page images at normal reading size, including the final geometry revision:
- repository-enabled / repository-disabled: four pages each, using a synthetic
  copy of the actual home-practice scaffold prefix and copied repository preamble.
  Page 1: shared states, two wide transformations, three aligned CDF/PMF columns,
  six real graphs and interpretation, including a decreasing transformation.
  Page 2: detailed, symbolic and compact distance/rate maps and return navigation.
  Pages 3-4: multiline calculations, table, extension and explicit continuation.
  All 12 enabled/disabled/grayscale page images were inspected.
- guide-example: the actual runnable example from the design guide, one page.
- smoke: repeated asset input, explicit map, compatibility calls, branches,
  merge and annotations.
- compatibility: PPCell, PPShared, PPPanel (table and real graph), PPExtension,
  PPAnnotation, legacy dimensions, natural-width cards and an annotated edge.
- labels: direct and orthogonal annotated connectors, routing around a wider card.
- dimensions: measured the equal-column width for a 160mm map with 10mm corridors
  and an explicit 100mm card with 4pt padding. Both measurements matched within
  1pt including the expected anchor clearance. Full-page render inspected.
- independent/tariffs: independent forward test, three pages, shared input,
  three case columns, credit extension, comparison merge and all three modes.
  The evaluating agent inspected all final normal and grayscale pages after
  refreshing the final asset. Costs 26/32/38, payable 20/26/32, differences 6/12.

Accepted final build logs have no errors, overfull/underfull boxes, missing glyphs
or unresolved references. Only the two expected obsolete-height warnings occur
in the intentional compatibility test.

A rejected unsplit audit fixture measured 900.4845pt deep against 726.31372pt
usable height before the geometry correction. Its clipped render was inspected
and rejected. The final accepted two-part fixture fits on both pages and carries
D4=480km and T4=11h explicitly across the boundary. Final totals:
D8=895km, T8=20h, average=44.75km/h.

Duplicate node IDs, shared/case mixtures and missing case content were each
rejected by the compiler, rather than accepted with ambiguous or omitted math.
The skill quick validator passed; local reference links resolve; git diff
--check passed for the skill.

Probability values were independently recomputed: X has masses 3/4 at 0 and 1/4
at 1; Y=10X-2 has masses 3/4 at -2 and 1/4 at 8; Z=5-4X has masses 1/4 at 1 and
3/4 at 5. Formulas and graphs agree. Enabled/disabled pages 2-4 have identical
normalized extracted text; page 1 has identical characters with extraction
ordering changes around graph labels. Visual review confirmed the same formulas,
values, units, notes and connections in both settings.

## Fixes found through validation
- Multiline extension headings now accept paragraph content.
- Annotated edges attach labels to the intended path operation.
- Padding/corridor multiplication uses correct TeX dimension expressions,
  including two-digit corridor values.
- Shared/case mixtures, unknown stages, duplicate nodes and missing cases fail
  explicitly, preventing silently omitted reasoning.
- Graph plot widths budget separately for axes/tick-label extents.

## Protected files and limits
A baseline hash inventory covered 732 classroom .tex/.pdf files, including the
two deployed practice_procedure_diagrams.tex snapshots. Both deployed support
files and 730 of the protected files match the baseline. The Grade 10 reference
source and PDF changed concurrently outside this task; those edits were
preserved. This task performed no classroom-source edits or classroom-PDF builds.
The pre-existing Grade 11 changes were also preserved.

The library does not automatically avoid obstacles, paginate maps or wrap long
unbroken math. Authors must select meaningful grouping, widths, routes and
necessary continuation boundaries, then inspect the result.
