# C3 compact mathematical maps: verification record

Updated 2026-11-30. This record supersedes the earlier 53-page diagram record.

## Deliverables and scope

- [Revised source](G11_T2_L1_C3_practice.tex).
- [Matching inspected PDF](G11_T2_L1_C3_practice.pdf): 48 pages, instructional highlights enabled as before.
- [Document-specific support snapshot](G11_T2_L1_C3_practice_maps.tex): unchanged version 2.0 of the diagram skill's canonical asset.
- This verification record.

The source now uses 29 coherent `PracticeMap` renderings in place of 57 version-1 panels. Individual white cards have content-driven heights, thin neutral outlines, nearby headings and restrained connectors. Case columns align uncertainty, margins and interval geometry. Graph maps place shared controls above the equation, then the coordinate table beside the actual graph. The equation supplies the curve; table rows supply the markers. No mathematical type was reduced and no complete diagram was scaled.

The visual reference inspected was Grade 10 C3 page 5, **Task 1 summary: shared states and induced distributions**, selected by `CThreeModelIntroOne[CThreeIntroOneSpacedDiagram]`.

At initial consumer inspection, both C3 and neighboring C4 used `practice_procedure_diagrams.tex`, a version-1 deployment. Its customizations and API were inspected before migration. That shared file was left unchanged; its before/after SHA-256 is `3C43F34AC658D36D49AF64931FB3E9ECE1F39ABB1F0AA09F3906F05D67E2D172`. C3 alone inputs the new filename. Shared preambles, highlights, registries and navigation definitions were read but not edited. Neighboring sources and PDFs were not written or rebuilt by this task; unrelated concurrent working-tree changes were left in place.

## Families, cases and dependencies

| Family | Meaningful stages and dependencies | Cases and controls |
| --- | --- | --- |
| Interval | Inputs and controls → SE and cutoff → Margin → Endpoints and width → Checks and context | Parallel cases retain their own n, C, z*, SE, margin, L, U and W. The shared centre is carried unchanged to each endpoint calculation. |
| Competing designs | Interval family, followed by Compare designs → Checks and context | A: n=100, 95%; B: n=400, 99%; common SD=100 and centre=120 thousand COP. The ratio combines the cutoff and SE effects; coverage is compared separately. |
| Graphing | Calculations → Supporting coordinates → Numerical axes and plots → Checks and context | Sample-size and confidence investigations preserve axes, units, fixed quantities and the distinction between nominal listed confidence and rounded-cutoff normal coverage. |
| Graph construction | What stays fixed → What varies and the equation; equation → table and curve, table → markers in the resulting graph | Twelve maps: grocery/freight × six specified graph relationships. All 102 ordered pairs and every existing plot are retained. |
| Budget | Budget cap → SE and cutoff → Feasibility inequality → Highest listed choice → Endpoints and width → Checks and context | COP budget/cost give an integer cap; monetary uncertainty remains in thousand COP; choose only among supplied confidence levels. |

Step identities remain defined in the preamble independently of values and placement. Compactness removes repeated panel headings and continuation boilerplate, not explanatory or mathematical content. Distinct procedures remain distinct maps. All maps fit whole on their intended pages, so none requires an inter-page continuation. The symbolic comparison and budget maps share page 15; each advanced interval/decision map and its graphing summary share a page before return navigation.

## Exact integration anchors and coverage

| Placement / existing stable anchor | Final PDF page(s), both highlight states |
| --- | --- |
| After introductory Example 1 (`subsec:c3-transport-example`): `diag:c3-size-detail` | 3 |
| After introductory Example 2 (`subsec:c3-quick-check`): `diag:c3-confidence-detail` | 4 |
| Detailed graphing explanation: `diag:c3-graph-detail` | 6 |
| Competing-design extension: `diag:c3-design-detail` | 7 |
| Budget introduction: `diag:c3-budget-detail` | 8 |
| After the written reusable procedure (`sec:notation-and-procedure`): symbolic interval at `diag:c3-symbolic`, symbolic graphing, symbolic comparison and symbolic budget | 13, 14, 15 |
| Grocery Task 1 graph maps: `graph:c3-1-1` through `graph:c3-1-3` | 18–20 |
| Grocery Task 1 actual-value interval summary: `diag:c3-1-a` | 21 |
| Grocery Task 2 graph maps: `graph:c3-1-4` through `graph:c3-1-6` | 23–25 |
| Grocery Task 2 actual-value interval summary: `diag:c3-1-b` | 28 |
| Freight Task 1 graph maps: `graph:c3-2-1` through `graph:c3-2-3` | 31–33 |
| Freight Task 1 actual-value interval summary: `diag:c3-2-a` | 34 |
| Freight Task 2 graph maps: `graph:c3-2-4` through `graph:c3-2-6` | 36–38 |
| Freight Task 2 actual-value interval summary: `diag:c3-2-b` | 41 |
| Advanced competing designs, after worked reasoning and common graph: `diag:c3-3` | 44 |
| Advanced budget, after worked reasoning and decision graph: `diag:c3-5` | 48 |

The existing `BEGIN/END C3 DIAGRAMS` source anchors remain. Introductory explanations still precede their detailed maps. The notation reference, written procedure and symbolic maps retain their links to the detailed introductions. Every worked summary remains after its worked reasoning and before its original `secInicio` navigation. The twelve graph labels and the summary links to those graph procedures are unchanged. No task questions, criterion wording or answer-visibility boundaries changed.

## Mathematical and source validation

- Compared all 156 original diagram-cell contents with the migrated contents, ignoring framing, bold case labels and line-break/spacing changes: all mathematics, case identities, explanations, substitutions, units and graph content match.
- Preserved all 44 source labels and all 15 axis source blocks (one nonbreaking space was added to a graph label). No plotted formula, coordinate, tick, domain, scale, marker or line-style meaning changed. The three reusable normal-panel invocations also remain.
- Independently recomputed all 102 marker pairs and checked all 102 printed coordinate-table pairs. Stored marker values agree within 1e-11; displayed coordinates agree within three-decimal rounding tolerance.
- Independently rechecked introductory intervals, advanced design endpoints and widths, ratio `(2.576/1.960)*sqrt(100/400)=0.657142857…`, integer budget cap `6,000,000/15,000=400`, cutoff threshold `4.500/2=2.250`, and decision `4.340 ≤ 4.500 < 4.652`.
- Semantic role macros and the shared palette/toggle remain unchanged. One redundant SE highlight in a removed symbolic inter-panel continuation is no longer repeated; the threshold and its full notation remain in the map.
- The isolated highlights-disabled source differs from the delivered source only at the existing highlight switch/comment. No extra confidence choices or new solved tasks were introduced.
- Scoped `git diff --check` passes. Unrelated files were not cleaned up or reset.

## Builds, navigation and rendered review

Built from the activity directory with pdfLaTeX through latexmk, using separate isolated output directories under `tmp/c3-compact-maps-20261130/`. References and contents settled. Both final editions have 48 pages. Both final logs contain no errors, warnings, undefined references, duplicate destinations, missing characters, overfull/underfull boxes or procedure-library width/height warnings.

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=<isolated-output-directory> G11_T2_L1_C3_practice.tex
```

In each edition, PDF navigation inspection resolves all 113 named destinations, all 151 internal link annotations and the PDF page binding of all 44 source labels. Each graph/diagram destination was matched to intended page content during visual inspection. Existing task, section, contents, introduction and return-navigation patterns remain intact.

The existing complete-update renderer produced every page at 100 dpi in color, highlights-disabled output, and enabled-output grayscale. All 48 final enabled pages were inspected individually at normal reading size. Every one of the 26 pages containing updated maps was also inspected individually with highlights disabled and in grayscale:

`3, 4, 6, 7, 8, 13, 14, 15, 18, 19, 20, 21, 23, 24, 25, 28, 31, 32, 33, 34, 36, 37, 38, 41, 44, 48`.

The unchanged normal-comparison pages 26/39 and advanced graph pages 43/46 were additionally inspected in grayscale. Review covered normal-size text, highlights, case and representation alignment, complete connectors and arrowheads, table headings/rows, graph labels/ticks/units, marker positions, page margins, footers and navigation.

The first visual pass found crowded graph-heading navigation and an advanced return-arrow spill page. Moving navigation to its own line and using a local 4 mm row gap in the advanced comparison repaired these issues without reducing type or using negative spacing. Final images show no remaining clipping, overlap, ambiguous crossings or page-fit failures. No map was split solely to accommodate a header band.

The delivered PDF was copied only after final inspection. It is byte-identical to the inspected enabled build, SHA-256 `F380EA21E4F957E36EACC8387DBD367CC4BE5C60F64D184EAF86CA37D308A6CF`.

## Validation asset maintenance and limits

Added the reusable [PDF navigation inspector](../../../../.agents/skills/update-latex-complete/scripts/inspect_pdf_links.py) and linked it from the complete-update skill's Validation asset index. Its CLI help documents pypdf dependency, inputs, reports, exit statuses and limitations. Tested an isolated passing PDF with a valid direct link/named target/nested aux heading, and a deliberately broken named link; the failing CLI returns status 1. Both actual document variants pass. Content-specific cell, arithmetic and coordinate expectations remain in the task's temporary audit, outside the reusable library.

There are no unresolved issues in the requested document checks. Validation covers this document and its highlight variants; neighboring documents were not rebuilt because this task did not alter their inputs. Automated navigation checks establish target resolution and page bindings; mathematical appropriateness and visual clearance were checked separately by source/arithmetic review and rendered-page inspection. The map library provides anchors and spacing, not automatic obstacle avoidance or pagination.
