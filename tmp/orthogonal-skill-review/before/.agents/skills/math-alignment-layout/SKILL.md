---
name: math-alignment-layout
description: Improve existing mathematical layouts through short-chain consolidation, structural alignment of primary relation signs, and term-by-term alignment of genuine substitutions, separately or in combination. Use for local edits across subjects and native document formats that preserve content and mathematical meaning, with rendered verification by default.
---

# Math alignment layout

Improve the use of horizontal space and the readability of existing mathematics across subjects, levels, document types, and native formats. Select any of three operations, alone or in combination:

1. **Consolidation:** combine short successive stages of one calculation into a readable chain.
2. **Structural alignment:** align primary mathematical relation signs vertically within a coherent listing, family of related calculations, or worked derivation. These may be `=`, `\iff`, inequalities, or other appropriate relations.
3. **Substitution alignment:** align corresponding terms and stages of genuine substitutions or evaluations by mathematical meaning.

This is a local spacing and alignment task; do not author solutions, redesign notation, or redesign the document. Preserve previously established alignment unless the requested change requires a justified adjustment. Consolidation must not discard useful structural or substitution correspondence.

## Decide from mathematical relationships

Inventory recurring structures throughout the requested scope before editing. Classify each candidate by meaning, regardless of source line breaks or environment names:

| Structure | Layout decision |
| --- | --- |
| Successive stages of one calculation | When consolidation is selected, join short equality or equivalence steps if the complete chain fits comfortably. |
| Related calculations in a coherent listing or family, including separate displays | Share a primary relation anchor where useful, retaining separate calculation boundaries and local substitution grids. |
| Unrelated procedures, even on the same page | Keep independent alignment groups; physical proximity does not justify a shared grid. |
| An expression followed by its substituted or evaluated form | Align genuine term correspondence and stages; coordinate the primary relation anchor when structural alignment is selected. |
| Ordinary simplification, rearrangement, multiplication, linearity of expectation, or inequality manipulation | Structural relation alignment may help; these operations alone do not establish substitution columns. |
| A multiline expression continued because of width | Retain or revise coherent wrapping and meaningful structural anchors; a continuation is not a substitution. |
| Piecewise branches with interval conditions | Treat each expression and its condition as a branch; assess the whole construction. |

When consolidating, choose the fewest **readable rendered mathematical rows**, not the fewest source lines. For alignment alone, retain useful existing row boundaries. Keep deliberate wrapping when it improves comprehension. A chain must retain the original mathematical relations: do not join two-sided equations into a false equality chain or introduce new equivalence signs to make them fit.

### Coordinate structural and substitution alignment

Semantic grouping governs the scope of structural alignment. A listing of `q_0(p)`, `q_1(p)`, and their numerical evaluations can share a first-equality anchor across neighboring, separately typeset displays. Preserve the detailed substitution alignment within each pair. Sharing that primary anchor does not require sharing every coefficient, factor, or later-stage column across the listing.

Independent centering of blocks of different total widths can move their first relation signs even when each block is internally aligned. Coordinate the blocks' local geometry as well as their internal anchors, and verify actual rendered relation-sign positions. Matching alignment syntax or left-hand-side widths alone is insufficient.

Use fine-grained alignment only for vertically adjacent corresponding forms of the same expression during an actual substitution or evaluation. Match components by meaning: coefficients and their values, parameters and replacements, powered factors (including probability powers), additive terms, probability masses and values, or an entire expression and its collapsed result. Align appropriate relation signs and calculation stages, not just the first equality. Structural alignment complements this correspondence; it must not replace or weaken it.

Ordinary simplification, rearrangement, multiplication, linearity of expectation, differentiation, inequality manipulation, and continuation do not automatically qualify. An actual substitution inside one of these procedures may qualify locally; its surrounding derivation does not thereby become a term grid. When several factors collapse into one result, align that result with the expression group. Do not invent factor correspondence or empty slots suggesting it, add symbolic rows, duplicate expressions, or rewrite procedures to manufacture alignment opportunities.

## Preserve content and local typography

- Preserve statements, values, signs, term order, assumptions, domains, inequalities, interval endpoints, units, rounding, every reasoning step, and every explicit sum or product. Retain substitutions, intermediate operations, exact results, approximations, conditions, and explanatory distinctions, including meaningful repetitive stages.
- Preserve prose, headings, numbering, labels, references, navigation, graphs, tables, document styles, unrelated layout, and student/solution or question/answer boundaries. Do not abbreviate notation, introduce shorthand, remove reasoning, insert answers, or change results to fit.
- Keep bases with exponents, fractions intact, delimiters paired, and mathematical operator spacing correct across alignment cells. Preserve the existing font sizes and mathematical style, including display-style fractions and operators.
- Use native alignment and restrained, consistent spacing. Avoid document-wide grids, manual padding, negative spacing, font shrinking, equation scaling, margin changes, or global spacing changes as shortcuts.
- Keep edits local, including suitable measured geometry for a coherent group. Inspect callers and dependencies; do not change shared preambles as an alignment shortcut. Do not apply broad regex substitutions to nested mathematical source.

## Coordinate width and correspondence

First identify the coherent structural group, logical stages, and genuine substitutions, then choose a compact arrangement that makes their relationships visible. Use the actual available width of the page, column, minipage, list, table cell, text box, or slide region, accounting for highlights, labels, enclosing structures, and nearby content.

An alignment block's width includes the maximum width of **every shared column**, plus intercolumn spacing and any enclosing material. Assess combined structural and substitution columns, including a shared left-hand region and the widest local substitution block when those are nested. Original rows fitting separately does not establish that the aligned block fits. Related calculations may share only the primary anchor; unrelated procedures must not share column widths merely because they occur on the same page or in the same document.

If a block becomes crowded, wrap at logical boundaries, preserving reading order, structural anchors where meaningful, and corresponding substitution stages. Wrap both forms of a substitution at corresponding stages. Allow more rows when needed. Let later collapsed results span the corresponding expression group rather than widening a factor column. Preserve page-break flexibility between calculations; do not enclose an entire listing in an unbreakable box merely to share an anchor.

For piecewise mathematics, include the function name, relation, brace, widest expression, separation, and conditions in the width assessment. Keep a branch's expression and condition on one row when they fit; use coherent branch-local wrapping for longer branches.

After shortening a block, reassess affected space reservations and forced page or column breaks. Remove avoidable blank space where appropriate, keep headings with their content, and maintain procedural boundaries. Do not target a predetermined page count.

## Workflow and evidence

1. Establish the requested files, regions, and operations: consolidation, structural alignment, substitution alignment, or any combination. Read relevant source, local definitions, and document conventions. Inspect existing rendered material when available; do not infer intent from code appearance alone.
2. Inventory the mathematical structures across that scope. Identify coherent listings, primary relation anchors across displays, genuine substitution pairs, excluded structures, and unrelated procedures. Note existing alignment, actual local widths, highlights, and preservation-sensitive labels, numbering, and boundaries.
3. Select the operations independently for each structure, coordinating them with deliberate wrapping when needed. Choose a shared primary anchor only for semantically related calculations, and retain local substitution columns without forcing them across the family. Preserve existing alignment; justify any required adjustment against readability and width.
4. Review the native-source diff for preservation, including every intermediate stage, and reassess affected pagination. Read [LaTeX mechanics](references/latex.md) for LaTeX or [native formats and tool limits](references/native-formats.md) for other editable formats.
5. By default, build or render with the document's appropriate tools. Inspect **every affected rendered page or slide**, expanding inspection through later pages affected by reflow, including headings, references, and navigation. Compilation, extracted text, logs, and bounding-box diagnostics alone do not constitute visual verification or prove absence of collisions.
6. Repair problems, rebuild, and inspect the final affected output. Check actual rendered positions of primary relation signs across the entire intended group, including separate displays; use position measurements as a supplement when helpful. Confirm that corresponding substitution terms, complete expression groups, and evaluated results still align, no false correspondence appears, combined blocks fit without clipping or collisions, and typography and calculation boundaries remain intact. Compare mathematics and reasoning against the original separately from visual review.
7. Deliver the revised native source and matching rendered artifact when applicable. State what changed, how preservation and rendering were checked, and any remaining limitations. Honor an explicit source-only request: edit the source, do not build or render, and clearly report that rendering was not performed. If tools cannot render or edit the required structure, disclose that limitation; do not silently substitute flattened mathematics or claim completion of unverified visual work.

For examples, tricky decisions, and isolated behavioral checks, read [examples and validation](references/examples.md). Use temporary copies for testing; never experiment on live documents. Reuse suitable existing build and render tools. Automated diagnostics can supplement review but cannot establish semantic correspondence or detect every visual collision.
