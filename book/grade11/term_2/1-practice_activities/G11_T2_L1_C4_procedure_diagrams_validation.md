# C4 compact mathematical maps: verification record

Updated 2026-11-30 for `G11_T2_L1_C4_practice.tex`.

## Changed files and deployment boundary

- `G11_T2_L1_C4_practice.tex`: 48 fixed-height panels replaced by 24 complete compact-card maps, covering the introductory, symbolic and existing worked-solution summaries. Added 13 interval plots and local navigation clearance.
- `G11_T2_L1_C4_practice.pdf`: matching, inspected 53-page PDF with the original highlights-enabled setting.
- `G11_T2_L1_C4_procedure_diagrams.tex`: document-specific, byte-identical snapshot of the current canonical version 2.0 library.
- This verification record.

Before migration, the deployed version 1 library, `practice_procedure_diagrams.tex`, was inspected together with its C3 and C4 consumers. Its positive navigation clearance was also inspected. It was left unchanged so this task could not migrate the neighboring C3 document implicitly. Its SHA-256 remains `3c43f34ac658d36d49af64931fb3e9ece1f39abb1f0aa09f3906f05d67e2d172`.

The C4-only snapshot has SHA-256 `aee876cdfdeb6109bde5e3f1abde5b9eca99338642ad9e8a7458fc65136d59e6`. It retains the canonical namespaced commands, guard, neutral card/connector styles and positive map clearance. An additional 5 mm before C4's symbolic-section return navigation prevents the existing upward-offset arrow box from masking a card border. No shared preamble, highlight registry, renderer, skill asset, or neighboring classroom document was edited by this task. Concurrent unrelated workspace changes were left alone.

## Design and reasoning inventory

The visual calibration was the named Grade 10 reference PDF, page 5, “Task 1 summary: shared states and induced distributions.” Every C4 map now uses white, individually framed, naturally sized cards, thin gray outlines, nearby headings and normal 11-point document mathematics. There are no fixed-height stage panels, oversized header bands, whole-map scaling, tiny-font repairs or negative-spacing patches.

| Family | Preserved identities and dependencies | Renderings |
| --- | --- | --- |
| Forward construction | Knowns/confidence; confidence selects cutoff while population SD and count determine SE; cutoff and SE join at margin; endpoints/width; interpretation/check. Two-confidence comparisons share response data once and route those inputs around the cutoff cards into the uncertainty calculations. | 9 |
| Recover sample size | This report's knowns → midpoint/half-width → recover sample size → reconstruct endpoints → interpretation/check. Independent reports occupy separate columns. | 6 |
| Recover population SD | This report's knowns → midpoint/half-width → recover population SD → reconstruct endpoints → interpretation/check. This remains the stated known-population-SD construction, not a sample-SD estimate. | 6 |
| Rounded-report extension | Shared reporting precision branches into a provisional exact assumption and candidate forward tests; candidates produce rounded endpoints and compatibility conclusions. The alternative-center check has its own input route. No arrow claims that provisional inversion uniquely recovers a historical record. | 3 |

The introductory courier interval plot and twelve forward-comparison plots show actual response values, filled endpoints and a center tick, with labeled units. Each pair of sample-size budgets uses common axes within its context, making confidence and sample-size effects comparable. Graphs complement the written calculations; they do not replace them.

## Exact integration anchors

All original labels remain. New `diag:c4-map-01` through `diag:c4-map-24` label the complete maps. Introductory explanations remain before the diagrams; symbolic maps follow the written relationships and practice procedure. All eleven original worked-solution blocks retain actual-value summaries after their reasoning and before their return navigation.

| Map anchor | Location / procedure | PDF page |
| --- | --- | --- |
| `diag:c4-map-01` | Introductory courier forward construction | 3 |
| `diag:c4-map-02` | Introductory warehouse population SD recovery | 4 |
| `diag:c4-map-03` | Introductory warehouse reverse count check | 5 |
| `diag:c4-map-04` | Introductory rounded warehouse extension | 6 |
| `diag:c4-map-05` | Symbolic forward construction | 9 |
| `diag:c4-map-06` | Symbolic sample-size recovery | 9 |
| `diag:c4-map-07` | Symbolic population SD recovery | 10 |
| `diag:c4-map-08` | Symbolic rounded-report checks | 10 |
| `diag:c4-map-09` | `sol:c4-1-a`, courier n = 64, two confidence cases | 15 |
| `diag:c4-map-10` | `sol:c4-1-a`, courier n = 256, two confidence cases | 16 |
| `diag:c4-map-11` | `sol:c4-1-b`, two independent count recoveries | 19 |
| `diag:c4-map-12` | `sol:c4-1-c`, two independent SD recoveries | 22 |
| `diag:c4-map-13` | `sol:c4-2-a`, warehouse n = 36, two confidence cases | 27 |
| `diag:c4-map-14` | `sol:c4-2-a`, warehouse n = 144, two confidence cases | 28 |
| `diag:c4-map-15` | `sol:c4-2-b`, two independent count recoveries | 31 |
| `diag:c4-map-16` | `sol:c4-2-c`, two independent SD recoveries | 34 |
| `diag:c4-map-17` | `sol:c4-3-a`, freight n = 81, two confidence cases | 39 |
| `diag:c4-map-18` | `sol:c4-3-a`, freight n = 324, two confidence cases | 40 |
| `diag:c4-map-19` | `sol:c4-3-b`, two independent count recoveries | 43 |
| `diag:c4-map-20` | `sol:c4-3-c`, two independent SD recoveries | 46 |
| `diag:c4-map-21` | `sol:c4-advanced-1`, audit A count recovery | 49 |
| `diag:c4-map-22` | `sol:c4-advanced-1`, audit B SD recovery | 49 |
| `diag:c4-map-23` | `sol:c4-advanced-1`, audit B at 99%, width comparison | 50 |
| `diag:c4-map-24` | `sol:c4-advanced-2`, rounded courier candidates | 53 |

Relevant retained explanation anchors are `diag:intro-forward`, `diag:intro-n`, `diag:intro-sd` and `diag:intro-rounded`. The written procedure remains at `sec:notation-and-procedure`; `diag:symbolic-families` and `diag:symbolic-rounded` retain their explanatory roles. Symbolic map headings link back to the detailed introduction. Worked-summary blocks link to their detailed method and symbolic procedure.

## Mathematical and source checks

- Compared every original diagram mathematical statement and every original highlight macro/role/value against its replacement map. All remain; repeated genuinely shared inputs may appear once. Existing substitutions, intermediate results, units, interpretations and checks remain.
- Verified unchanged task bodies and point allocations in all eight `QuestionsTasks` blocks, unchanged return-navigation calls and all 32 original labels. There are 56 unique source labels after adding the 24 map anchors.
- Independently recalculated all 12 general forward cases, 16 inverse/reverse endpoint checks, six rounded candidate records and the advanced width comparison. The source audit also verifies all 13 plot endpoint coordinates against the independently calculated bounds and response scales.
- Rechecked the provisional rounded inversions 67.650625 and 61.4656, both nonunique-count examples, the alternative-center examples, the distinction between historical recovery and planned minimum sample size, and the advanced width 7.728 USD per pallet.
- Preserved the original criterion wording, model assumptions, language, metadata, semantic palette and enabled highlight switch. No new solutions were added to question bodies or independent/assessed exercises.
- `git diff --check` passes for the revised source.

Task-specific migration, arithmetic and source-audit material is under `tmp/c4-card-migration/`. It is not a new general-purpose validator or a student deliverable.

## Builds, variants and navigation

Built from the activity directory using pdfLaTeX through latexmk, with isolated output directories:

```powershell
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=<isolated-build-directory> G11_T2_L1_C4_practice.tex
```

Both complete editions converged with settled references and contain 53 US Letter pages. Final logs contain no warnings, errors, undefined references, duplicate destinations, missing characters, overfull/underfull boxes, or obsolete procedure-height diagnostics. The isolated disabled source differs only by activating the existing `GTenHighlightsfalse` switch.

In each edition, inspected all 120 named destinations and 258 internal link annotations. All 56 source labels resolve to their recorded pages, including all 24 diagram anchors. Contents, problem lists, question-to-solution links, introductory/notation links, new method links and return navigation remain valid.

## Visual review and repairs

Used the complete-update skill's existing PDF review renderer at 105 dpi to render every page of the enabled and disabled editions and an enabled grayscale rendering. Visually inspected all 53 enabled pages, and every diagram-bearing page at normal reading size in all three settings: pages 3, 4, 5, 6, 9, 10, 15, 16, 19, 22, 27, 28, 31, 34, 39, 40, 43, 46, 49, 50 and 53.

Review covered card padding, mathematical wrapping, highlight extent, comparable-column alignment, complete connector paths and arrowheads, side-corridor clearance, graph scales/ticks/units, page boundaries, headings and navigation. Repaired equation wraps, graph-slot overflows, orphaned symbolic/advanced headings and the symbolic return-arrow border overlap.

After the heading repairs, the existing rendering-comparison helper confirmed that only pages 9, 10, 49 and 50 changed in either edition; those pages were inspected again in all three modes. After the final navigation-clearance repair, comparison confirmed that only page 10 changed; its final enabled, disabled and grayscale renders were inspected again. All other final pages retain the previously inspected pixels at the same resolution. No clipping, overlap, obstructed connector, missing text or unreadable affected element remained in the inspected output.

The existing reusable render/comparison helpers were reused without modification. No general-purpose validation asset was created or changed.

## Delivery and limits

The delivered PDF's SHA-256 is `8ca429e6b8e107e9628167475db04549adef98315d46caff351fc6ae973e7518`; it matches the final inspected enabled build. Review images, isolated variants, final logs and task-specific audit JSON remain under `tmp/c4-card-migration/`.

No unresolved mathematical, navigation or layout issue was identified within this update. Physical printer output was not tested. Connector routing remains explicitly authored and visually checked; the library does not promise automatic obstacle avoidance or page breaking.
