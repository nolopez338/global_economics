---
name: math-alignment-layout
description: Improve spacing and mathematical alignment in existing documents by consolidating short calculation chains, aligning corresponding substitution terms, or both. Use for local layout edits that preserve all content and mathematical meaning, with rendered verification by default.
---

# Math alignment layout

Improve the use of horizontal space and the readability of existing mathematics across subjects, levels, and document types. Support consolidation alone, substitution alignment alone, or both, according to the request. This is a local spacing and alignment task; do not author solutions, redesign notation, or redesign the document.

## Decide from mathematical relationships

Inventory recurring structures throughout the requested scope before editing. Classify each candidate by meaning, regardless of source line breaks or environment names:

| Structure | Layout decision |
| --- | --- |
| Successive stages of one calculation | Join short equality or equivalence steps if the complete chain fits comfortably. |
| Separate calculations | Keep procedures distinguishable; use independent alignment groups. |
| An expression followed by its substituted or evaluated form | Consider local term correspondence as well as relation alignment. |
| Algebraic rearrangement or simplification | Usually align the principal relation; do not infer factor correspondence. |
| A multiline expression continued because of width | Retain or revise coherent wrapping; a continuation is not a substitution. |
| Piecewise branches with interval conditions | Treat each expression and its condition as a branch; assess the whole construction. |

Choose the fewest **readable rendered mathematical rows**, not the fewest source lines. Keep deliberate wrapping when it improves comprehension. A chain must retain the original mathematical relations: do not join two-sided equations into a false equality chain or introduce new equivalence signs to make them fit.

Use fine-grained alignment only for vertically adjacent corresponding forms of the same expression during an actual substitution or evaluation. Match components by meaning: coefficients and their values, parameters and replacements, powered factors, additive terms, probability masses and values, or an entire expression and its collapsed result. Align appropriate relation signs and calculation stages, not just the first equality.

Ordinary simplification, rearrangement, differentiation, inequality manipulation, and continuation do not automatically qualify. An actual substitution inside one of these procedures may qualify locally; its surrounding derivation does not thereby become a term grid. When several factors collapse into one result, align that result with the expression group. Do not invent separate factors or empty slots suggesting a false correspondence.

## Preserve content and local typography

- Preserve statements, values, signs, term order, assumptions, domains, inequalities, interval endpoints, units, rounding, every reasoning step, and every explicit sum or product. Retain substitutions, intermediate operations, exact results, approximations, conditions, and explanatory distinctions, including meaningful repetitive stages.
- Preserve prose, headings, numbering, labels, references, navigation, graphs, tables, document styles, unrelated layout, and student/solution or question/answer boundaries. Do not abbreviate notation, introduce shorthand, remove reasoning, insert answers, or change results to fit.
- Keep bases with exponents, fractions intact, delimiters paired, and mathematical operator spacing correct across alignment cells. Preserve the existing font sizes and mathematical style, including display-style fractions and operators.
- Use native alignment and restrained, consistent spacing. Avoid scaling equations, shrinking fonts, changing margins, negative-spacing patches, absolute-position padding, or global spacing changes as shortcuts.
- Keep edits local. Inspect callers and dependencies before changing shared definitions; prefer a document-local solution when appropriate. Do not apply broad regex substitutions to nested mathematical source.

## Coordinate width and correspondence

First identify the logical stages and genuine substitutions, then choose a compact arrangement that makes their mapping visible. Use the actual available width of the page, column, minipage, list, table cell, text box, or slide region, accounting for labels and nearby content.

An alignment block's width includes the maximum width of **every shared column**, plus intercolumn spacing and any enclosing material. Original rows fitting separately does not establish that the aligned block fits. Independent procedures must not share column widths merely because they occur on the same page or in the same document.

If a substitution pair becomes crowded, wrap both forms at corresponding logical stages and retain their reading order. Allow more rows when needed. Let later collapsed results span the corresponding expression group rather than widening a factor column.

For piecewise mathematics, include the function name, relation, brace, widest expression, separation, and conditions in the width assessment. Keep a branch's expression and condition on one row when they fit; use coherent branch-local wrapping for longer branches.

After shortening a block, reassess affected space reservations and forced page or column breaks. Remove avoidable blank space where appropriate, keep headings with their content, and maintain procedural boundaries. Do not target a predetermined page count.

## Workflow and evidence

1. Establish the requested files, regions, and operation: consolidation, substitution alignment, or both. Read relevant source, local definitions, and document conventions. Inspect existing rendered material when available; do not infer intent from code appearance alone.
2. Inventory the mathematical structures across that scope. Identify genuine substitution pairs, excluded structures, and independent procedures. Note local widths and preservation-sensitive labels, numbering, and boundaries.
3. Select consolidation, principal-relation alignment, fine-grained term alignment, or deliberate wrapping for each structure. Apply the decisions consistently without forcing identical layouts on different mathematics.
4. Review the native-source diff for preservation, including every intermediate stage, and reassess affected pagination. Read [LaTeX mechanics](references/latex.md) for LaTeX or [native formats and tool limits](references/native-formats.md) for other editable formats.
5. By default, build or render with the document's appropriate tools. Inspect **every affected rendered page or slide**, expanding inspection through later pages affected by reflow, including headings, references, and navigation. Compilation, extracted text, logs, and bounding-box diagnostics alone do not constitute visual verification or prove absence of collisions.
6. Repair problems, rebuild, and inspect the final affected output. Confirm that intended components align, no false correspondence appears, blocks fit without clipping or collisions, and existing typography remains intact. Compare mathematics and reasoning against the original separately from visual review.
7. Deliver the revised native source and matching rendered artifact when applicable. State what changed, how preservation and rendering were checked, and any remaining limitations. Honor an explicit source-only request: edit the source, do not build or render, and clearly report that rendering was not performed. If tools cannot render or edit the required structure, disclose that limitation; do not silently substitute flattened mathematics or claim completion of unverified visual work.

For examples, tricky decisions, and isolated behavioral checks, read [examples and validation](references/examples.md). Use temporary copies for testing; never experiment on live documents. Reuse suitable existing build and render tools. Automated diagnostics can supplement review but cannot establish semantic correspondence or detect every visual collision.
