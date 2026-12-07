# Slide diagram validation

The caller owns source selection, triggers, placement and deck-wide approval. Use the [construction guide](process-maps.md), [portable build guidance](../../global-economics-slides/references/layout-and-build.md#portable-build-and-inspection) and [PDF review renderer](../../update-latex-complete/scripts/render_pdf_review.py) when useful.

## Source, placement and reveal checks

- Audit source/process/logical-frame → stage/representation coverage. Preserve reasoning, formulas, intermediate values, units, graphs, explanations and conclusions without requiring miniatures. Verify real dependencies and relevant single-frame subtasks in combined diagrams.
- Verify immediate opening/closing **sequences**, combined-task placement, no equivalent duplicates and no generated view as an input/trigger. Count views normally; overlays do not multiply instructional frames. Refresh source maps, anchors, navigation and settled totals.
- Inspect every opening full view, locator and zoom for leaks through formulas, graph shapes/labels, captions or conclusions. Placeholders reserve completed geometry. Compare node coordinates/bounds, edges and viewport definitions across states. Check state switches cannot leak to later instruction.

## View and visual acceptance

- Check neutral white cards, thin gray outlines, modest corners/padding and content/role-based dimensions against the page-11 macro/title/Y1/Y2 reference. Preserve semantic roles in equations/graphs; no mandatory colored subtask containers.
- Verify full-view fit in **both** dimensions, including arrowheads, axes/labels, notes and highlight padding. Small diagrams remain complete on one readable frame. Large orientation/locator text may be extremely small; normal titles, footers/navigation, zooms and ordinary instructional/legend content cannot use that exception.
- Confirm one native diagram definition and one set of coordinate bounds per viewport. Compare locator corners with actual zoom regions. Unfilled outlines remain visible after scaling and in grayscale. Views preserve layout, relative positions, content and semantic treatments.
- Every zoom immediately follows its full locator. Consecutive zooms overlap at complete meaningful stages. Keep parallel cases together when readable; inspect extra horizontal regions for unusually wide diagrams.
- Maintain a coverage table: bounds → complete nodes/formulas/graphs/notes → connector segments → overlap stage. The **union** covers all content/routes, including axes/labels, arrowheads, graph explanations and interpretation. Rectangle coverage alone cannot prove readable mathematical coverage.
- Inspect all zooms at normal presentation size. Check clip boundaries and every route entry/exit/bend/label/arrowhead. No cut cards, formulas, axes or highlight padding; connector continuation only in empty corridors covered across adjacent views.

## Isolated helper and starter acceptance

When helpers/starter integration change, use [the runner](../scripts/validate_examples.py). It inlines the actual starter preamble, helper and [case definitions](../assets/diagram_validation_cases.tex) into standalone sources with no skill/repository inputs. It compiles twice, checks logs/totals and renders color, disabled and grayscale pages. Requires Python, pdflatex, pdftoppm and pdftotext; no third-party Python dependency.

~~~powershell
python .agents/skills/math-summary-diagrams-slides/scripts/validate_examples.py --output tmp/slide-diagram-review
~~~

Use a fresh output directory or rerun only inside its isolated fixture directory. Do not rebuild existing lessons/practices or overwrite delivered PDFs/support files. Cases demonstrate:

1. A small rate diagram, readable complete on one frame per state, bracketing a two-logical-frame instructional process with overlays.
2. The page-11 expectation example with concealed/completed full/locator/overlapping zoom sequences. Preserve actual data, roots, graphs and interpretation; adapt windows only when rendered readability requires.
3. A different procedure with shared input, parallel area calculations and a genuine sum join, plus a single-frame check subtask and combined task sequence. No probability template.
4. Unequal cards, shared fork/join channels, exterior cross-group and conditional feedback routes, a line-connected annotation, and matching opening/completed full/locator/zoom views. The printable fixtures additionally distinguish unrelated crossings from marked genuine junctions.

Inspect **all** full/locator/zoom frames and representative instructional overlays in color, disabled and grayscale at normal presentation size. Contact sheets alone cannot establish zoom readability. Check paired geometry, locator correspondence, meaningful overlap/content union, routes/highlight padding, concealment, numbering and portability. Runner manifests/text/log assertions support these checks, not automatic visual judgement or later-lesson fidelity.

Run skill-creator's quick_validate.py on both changed skills using a Python environment with PyYAML. On Windows enable UTF-8 when reading these guides:

~~~powershell
$skillValidator = Join-Path $env:USERPROFILE '.codex/skills/.system/skill-creator/scripts/quick_validate.py'
python -X utf8 $skillValidator .agents/skills/math-summary-diagrams-slides
python -X utf8 $skillValidator .agents/skills/global-economics-slides
~~~

Check relative Markdown links, starter comments and callers for obsolete miniature-only, one-frame or colored-container rules. Record actual compiles/pages inspected, repairs and unperformed checks. Compare protected-file hashes or equivalent evidence that lessons/practices/PDFs retain pre-existing bytes; home-practice skill resources may change only within the authorized skill-maintenance scope.

## Orthogonal route acceptance

Follow [the shared routing contract](../../math-summary-diagrams-home-practice/references/orthogonal-routing.md) in every case. Inspect every entry, exit, shaft segment, bend, label and arrowhead: only horizontal/vertical structural segments and crisp right angles, with clearance in enabled, disabled and grayscale output. Include sequential, parallel-fork, genuine-join, unequal-card/cross-group, feedback and annotation cases, and distinguish crossings from real junctions. For slides, inspect these routes in the unchanged full/locator/zoom geometry too. Record genuine sloping mathematical graphs as explicit literal-policy conflicts; never staircase them. Automatic source or PDF path checks complement rendered inspection and do not prove obstacle avoidance.

Add `--audit-connectors` to the runner when `pypdf` is available. It uses the [shared PDF path inspector](../../math-summary-diagrams-home-practice/scripts/inspect_connector_paths.py) to check transformed canonical gray!75 shaft strokes, including port stubs, for diagonal lines or curves. It deliberately excludes filled arrowheads, graph strokes and other palettes. Inspect those and all routes visually; this color-filtered fixture check does not prove clearance or universal routing. Report an omitted audit explicitly. The expectation graphs and their shaded boundaries genuinely slope: retain them and record the literal-policy conflict in the manifest and handoff.
