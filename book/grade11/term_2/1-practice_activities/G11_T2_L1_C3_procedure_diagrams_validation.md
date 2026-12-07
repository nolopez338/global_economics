# C3 procedure diagrams: orthogonal-routing verification

Updated 2026-12-07. This record replaces the earlier 2026-11-30 routing/validation record.

## Changed files and isolation

- [Practice source](G11_T2_L1_C3_practice.tex): existing maps updated in place; explicit fork/join routes and orthogonal graph annotation leaders.
- [Private diagram helper](G11_T2_L1_C3_practice_maps.tex): deliberately merged the canonical version 2.1 routing update after comparison with the version 2.0 snapshot. The only differences were its version comment, sharp connector styling and midpoint-channel routing/port checks. It now exactly matches the current canonical asset.
- [Matching PDF](G11_T2_L1_C3_practice.pdf): regenerated with the existing highlights-enabled setting.
- This verification record.

Only C3 inputs the private helper. The neighboring shared `practice_procedure_diagrams.tex`, preambles, highlight palette/roles/registry, navigation definitions, and neighboring activities were not edited or rebuilt. Pre-existing working-tree changes were preserved. Baseline copies and neighboring-file hashes are under `tmp/c3-orthogonal-review-20261207/`. Nine neighboring files changed concurrently (C1/C2 sources, C4 source/PDF/support/record files, and C5 source/PDF); these were not written by this task and were left alone. The shared diagram helper was not among those changes.

## Inventory and required placements

The starting document already contained **29 PracticeMap renderings**: five detailed introductory maps, four symbolic maps, twelve graph-construction maps, four general worked interval summaries, and four advanced interval/decision/graphing summaries. No required map was missing; none was duplicated. Existing unused family declarations were retained to avoid unrelated structural changes.

| Family | Stages, cases and genuine dependencies |
| --- | --- |
| Interval | Common controls fork into two SE/cutoff cases; each feeds its own margin and endpoints/width; the two results join at a controlled comparison. The symbolic case is a single chain. The centre remains unchanged. |
| Competing designs | Common SD/centre fork into A and B, each with its own n and confidence. SE/cutoff → margin → endpoints/width; both results join at the ratio comparison, then the contextual check. |
| Graphing | Calculations → supporting coordinates → numerical plots → checks/context. Used in the introduction, symbolic procedure, and both advanced solutions. |
| Graph construction | Shared fixed quantities → equation; the equation forks to coordinate table and model graph. Table → graph supplies markers, not a new dependence of the model on rounded table values. Twelve maps retain the two contexts and six relationships per context. |
| Budget | Integer sample-size cap → minimum SE/cutoff → feasibility bound → highest supplied feasible confidence → interval geometry → check next supplied level/context. A separate graphing summary records the decision plot. |

| Exact existing insertion/navigation anchor | Coverage |
| --- | --- |
| `subsec:c3-transport-example` → `diag:c3-size-detail` | Detailed sample-size comparison, after its introductory worked reasoning. |
| `subsec:c3-quick-check` → `diag:c3-confidence-detail` | Detailed confidence comparison, after its introductory worked reasoning. |
| `diag:c3-graph-detail`, `diag:c3-design-detail`, `diag:c3-budget-detail` | Detailed explanations/maps of graphing, competing designs and budget decisions. |
| `sec:notation-and-procedure` → `diag:c3-symbolic` | Four symbolic maps after the reusable written steps, with links back to the relevant detailed introductions. |
| `graph:c3-1-1`–`graph:c3-1-6` | Six actual-value grocery graph-construction maps. |
| `diag:c3-1-a`, `diag:c3-1-b` | Grocery summaries after the relevant worked reasoning, before the original return navigation. |
| `graph:c3-2-1`–`graph:c3-2-6` | Six actual-value freight graph-construction maps. |
| `diag:c3-2-a`, `diag:c3-2-b` | Freight summaries after the relevant worked reasoning, before the original return navigation. |
| `diag:c3-3` | Advanced competing-design summary and graphing summary, after calculations/common graph and before return navigation. |
| `diag:c3-5` | Advanced budget-decision summary and graphing summary, after calculations/decision graph and before return navigation. |

Introductory exposition still explains quantities, units, symbols and arrow meanings before compact use. The four-section structure, four-column notation reference, official C3 criterion, tasks, solution boundaries, links and semantic mappings remain intact. No independent or assessed work was solved.

## Routing changes and mathematical conflicts

- All structural shafts use cardinal ports and horizontal/vertical waypoints with sharp corners. Sequential edges use the helper's opposing-port midpoint channels; the table/graph edges use east/west ports and the reserved column gap.
- Shared forks and genuine joins use a single trunk and small neutral junction dot. Join channels are below the lower of the two source-card boundaries. No structural crossing or false junction is required in the actual maps.
- All twelve graph annotation leaders leave the selected east/west label side horizontally, then approach the data marker vertically, stopping clear of its glyph. Three label positions were adjusted to leave the selected side normally and maintain clearance. No coordinates or label text changed.
- True mathematical lines and curves remain authentic: SE and margin inverse-square-root curves; the sloping MoE-versus-SE and cutoff-versus-MoE lines; normal-coverage curves; standard-normal density panels; competing-design curves; and the budget confidence curve. A blanket ban on every diagonal/curve would conflict with these mathematical representations. The user's structural-only routing contract is satisfied without staircasing them. The dashed budget target and solid annotation leaders remain visually distinct where a leader crosses the reference line; there is no junction dot.
- Card corners and semantic highlight shapes retain their established styling; these are not structural connector bends.

## Mathematical and source checks

The task baseline comparison confirms all non-routing content is identical, after excluding only route definitions/calls and the three annotation positions. All 29 maps, 45 labels, task/criterion text, semantic macros, curve formulas, axes, domains, ticks, graph styles and marker coordinates are preserved.

Independently recomputed all **114 marker pairs** across the 15 marker source blocks (including advanced plots); maximum absolute discrepancy is `4.09e-14`. Recomputed 15 interval cases, including margins, endpoints and full widths. Rechecked the design ratio `0.657142857...`, budget cap `400`, minimum SE `2`, cutoff bound `2.250`, and `4.340 ≤ 4.500 < 4.652`. Source/arithmetic audit JSON is retained in the task review directory.

## Build and navigation validation

Both final editions have **48 pages**. Fresh latexmk/pdfLaTeX builds ran until references and contents settled. After the label-clearance repair, each edition rebuilt in one further pass with no rerun requests. Build working directory: the activity folder; all auxiliaries stayed in isolated enabled/disabled directories under `tmp/c3-orthogonal-review-20261207/`.

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=<isolated-output-directory> G11_T2_L1_C3_practice.tex
```

The final enabled and disabled logs contain no errors, undefined references, duplicate destinations, missing glyphs, overfull/underfull boxes or diagram-library warnings. In both final editions the existing PDF-navigation inspector resolves 113 named destinations, 151 internal links and all 45 aux label/page bindings. The actual repository highlight renderer is used; the disabled snapshot changes only the existing toggle.

## Rendered connector validation

The existing PDF path inspector checks transformed shafts, including entry/exit segments. Each edition has **175 canonical-gray structural strokes / 413 segments**, and **12 black!70 annotation strokes / 24 segments**, with **zero diagonal or curved segments**. Filled arrowheads, card outlines and authentic mathematical graph strokes are excluded from that mechanical test and reviewed visually.

The current canonical helper was additionally exercised through the skill's isolated fixtures: detailed, symbolic and compact maps, unequal card heights, forks/joins, exterior feedback/annotation, opposing horizontal ports and crossings versus junctions. Enabled and disabled fixtures each compile twice with stable aux files, pass log/portability checks and audit all 64 connector segments. Every fixture page was inspected in enabled, disabled and grayscale output. No fixture or deployed neighboring document was modified.

All 48 enabled pages were inspected individually at 110 dpi. All affected diagram/annotation pages were also inspected individually with highlights disabled and in enabled-output grayscale: `3, 4, 5, 6, 7, 13, 14, 15, 18, 19, 20, 21, 23, 24, 25, 28, 31, 32, 33, 34, 36, 37, 38, 41, 43, 44, 46, 48`. The unchanged normal panels on pages 26 and 39 were additionally inspected in grayscale. Review follows each exit, waypoint and entry, and covers bends, arrowheads, junction dots, labels, equations/highlights, tables/graphs, margins and return navigation.

The full-page review found a clipped A label at the left boundary of the electricity graph with highlights enabled. Moving its east port from 0.20 to 0.22 of the axis width restored the full label without a diagonal departure or changed data. An isolated actual-preamble graph render confirmed the repair before the final rebuild. Every final page was rerendered and compared at zero pixel tolerance against the inspected pre-repair build: only page 43 changes in each edition; the other 47 pages are pixel-identical. Page 43 was reinspected in disabled output, enabled output (also independently with Poppler at 140 dpi), and grayscale. The final routes have no clipping, label/card/highlight collisions, rounded bends or unresolved structural conflicts.

## Validation assets and limits

Reused the existing complete-update renderer/navigation inspector and diagram-skill fixture builder/PDF path inspector. No new reusable validator was created, so no validation-library maintenance was needed. Content-specific expectations remain in this task's temporary review directory. Automatic path checks do not establish obstacle avoidance, mathematical fidelity or readability; rendered inspection and source/arithmetic checks supply that evidence.

The delivered highlights-enabled PDF is byte-identical to the inspected final build. SHA-256: 3B1E5688DC689999F21F8F1FFAB500F03008635A21B9D5B77816AD43AA59E7A6. All requested checks were completed; authentic mathematical slopes/curves are retained as described above, and no structural-routing conflict remains.
