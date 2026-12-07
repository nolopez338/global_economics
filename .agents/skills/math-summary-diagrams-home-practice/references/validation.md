# Printable diagram validation

The caller retains document-wide final verification. Use [the design/API guide](procedure_diagrams.md) for the visual authority, teaching sequence, deployment and migration. For document build mechanics consult [update-latex-complete](../../update-latex-complete/SKILL.md) only when needed; reuse its [PDF review renderer](../../update-latex-complete/scripts/render_pdf_review.py) for every-page images and grayscale.

## Mathematical and instructional checks

For each family, verify the detailed actual-data introduction → symbolic reusable procedure → actual-value worked-summary chain and all caller-required placements. Preserve recognizable step identities, case names, actual dependency order, shared inputs, justified branches/joins, checks and extensions. Match quantities, formulas, substitutions, intermediate results, units and interpretation to the source and written reasoning. No solved independent/assessed work.

Check graph values, axes, units, endpoints/open versus closed points and scales against formulas. Comparable scales must support fair comparison. Probability transformations act on random-variable values and retain/combine their probabilities, never transform CDF heights. Explain arrow meanings and any meaningful line-style distinction without implying unsupported causality.

## Visual acceptance

Render and inspect each diagram at normal reading size, not just a contact-sheet thumbnail or source view. Calibrate hierarchy and proportions against the named Grade 10 page 5 map, not another diagram from that document. Confirm:

- Individually framed compact white cards, thin gray outlines, subtle corners and comfortable padding. Heights follow content; wide transformations and narrower comparison cards have distinct useful roles. No enclosing tall stage rectangles, large header compartments or decorative colored stages.
- Primarily downward reading order, horizontal alignment for parallel objects, and consistent rows for comparable representations. Shared inputs appear once; recognizable cases persist. Layout follows reasoning rather than a fixed box/column count.
- Meaningful group separation without large empty interiors. Headings stay close to mathematics. Graphs sit beside/beneath their own formulas with readable labels.
- Complete connector routes, including entry/exit anchors, arrowheads, bends and labels, remain clear of formulas, graphs, unrelated cards and notes. Corridors stay outside intervening cards of every width. Crossings do not masquerade as junctions.
- Title, map, graph labels, explanation and navigation fit comfortably. Improve grouping, widths, wrapping, gaps and routes before splitting. Never accept whole-map scaling, tiny type or negative spacing as a repair.
- Any necessary continuation occurs at a meaningful mathematical boundary, with explicit outgoing/incoming quantities, values, units and case identities. Multiple panels are a last resort.

Successful compilation alone does not establish fidelity to this design.

## Isolated rendering-support fixtures

When changing the asset or scaffold integration, work in a newly created temporary directory. Copy the canonical asset beside fixtures and input it by filename. Use the caller's actual scaffold/preamble in at least one fixture when applicable; resolve only declared dependencies. Keep scaffold content synthetic and independent exercises unsolved. Do not edit or rebuild classroom activities or overwrite deployed support snapshots as part of skill validation.

Exercise these observable behaviors:

| Fixture | Evidence |
| --- | --- |
| Representative mathematical map | Shared inputs, two substantial wide transformations, aligned formula/result columns, relevant real graphs and interpretation on one page; quantities agree across formulas and graphs. |
| Different mathematical topic | Reuse the design with a chain or genuinely different dependency structure; no copied probability template. |
| Detailed, symbolic and compact | Same recognizable family/logic, mode-appropriate exposition/values; normal-size type throughout. |
| Repetition and scope | Repeated maps and repeated input; reused IDs across pictures; local style/dimension overrides do not leak. |
| Comparison and extension | Two cases and three-case extension; branch and legitimate merge; labels preserve case identity. |
| Long content | Long heading, multiline mathematics and table/graph; content grows naturally, comparison rows align, no silent shrinking. |
| Controlled routing | Different card widths, orthogonal midpoint-channel edges and side-corridor routes; complete paths clear all intervening cards. |
| Necessary continuation | A deliberately long procedure split at a real boundary with explicit matching outputs/inputs and units. |
| Compatibility | Existing PracticeProcedure/PPCell/PPShared/PPPanel/PPAnnotation/PPExtension calls compile into content-sized card rows; migration of obsolete dimensions and anchors is understood. |

Compile at least twice, or until references settle. Inspect errors, overfull boxes, missing glyphs and library warnings. Fix any row/card-width warnings; obsolete v1 height warnings are acceptable only in an intentional migration test. Check the local copy is sufficient without an asset search path.

Render all fixture pages with highlights enabled, disabled, and in grayscale. Preserve the actual repository macros/toggle in a representative repository fixture. Compare mathematical content, case labels, values, units, notes and edges across settings; identical geometry is not required because highlight padding can affect wrapping. Inspect each state independently for fit, readability and connector clearance.

For a skill-only update, record before/after hashes or equivalent evidence that classroom sources, PDFs and deployed support files were untouched, including pre-existing local changes. Handoff should name modified skill files, fixtures/builds and images actually inspected, mathematical checks, repairs and remaining limitations. Do not claim automatic routing, page breaking or universal formula wrapping: those remain authoring/visual-review responsibilities.

## Orthogonal route acceptance

Follow [the shared routing contract](orthogonal-routing.md) in every case. Inspect every entry, exit, shaft segment, bend, label and arrowhead: only horizontal/vertical structural segments and crisp right angles, with clearance in enabled, disabled and grayscale output. Include sequential, parallel-fork, genuine-join, unequal-card/cross-group, feedback and annotation cases, and distinguish crossings from real junctions. For slides, inspect these routes in the unchanged full/locator/zoom geometry too. Record genuine sloping mathematical graphs as explicit literal-policy conflicts; never staircase them. Automatic source or PDF path checks complement rendered inspection and do not prove obstacle avoidance.

Run [the printable fixture builder](../scripts/validate_examples.py) against the current [native cases](../assets/diagram_validation_cases.tex):

~~~powershell
python -B .agents/skills/math-summary-diagrams-home-practice/scripts/validate_examples.py --output tmp/printable-diagram-review --audit-connectors
~~~

The optional `--audit-connectors` flag requires `pypdf`; omit it only when unavailable and report the unperformed check. The [PDF path inspector](../scripts/inspect_connector_paths.py) checks the canonical gray!75 shaft strokes after PDF transforms, including entry/exit segments, rejecting diagonals and curves. It ignores filled arrowheads, other palettes and mathematical graph strokes; it is a fixture check, not a universal diagram validator. Review arrowheads, labels, all noncanonical structural lines, clearance and crossing/junction semantics visually. The builder uses only a synthetic highlight toggle; separately compile a local snapshot of the actual home-practice scaffold, helper and declared preamble/highlight dependencies in enabled/disabled modes and render grayscale. Do not use the synthetic toggle to claim repository renderer acceptance.
