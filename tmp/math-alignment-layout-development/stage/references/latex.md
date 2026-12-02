# LaTeX mechanics

Use this reference when editing LaTeX. The mathematical decisions in SKILL.md govern environment selection; environment names do not classify the mathematics.

## Local alignment

- Read the preamble and local wrappers, including custom equation commands, lists, columns, minipages, and numbering conventions. Preserve the enclosing display and its labels whenever possible. An `align` environment can number multiple rows; replacing it with an `equation` containing `aligned` can silently remove equation numbers or anchors.
- Use `aligned` for ordinary relation alignment, `alignedat` for intentional local term columns without automatic inter-pair gaps, and `split` for coherent continuations inside one equation. Give each independent procedure its own group.
- A carefully configured math `array` is useful when a collapsed result must span term columns. Load `array` only if needed and not already available. In a display, ordinary array cells are text style: explicitly preserve display style, for example `>{\displaystyle}r`. A `\multicolumn` overrides that column declaration, so repeat `\displaystyle` in its content.
- Keep fractions, powered factors, and delimited groups inside a cell. `\left` and `\right` cannot be paired across cells. Prefer a different alignment boundary to delimiter workarounds that alter size or spacing.
- In `alignedat`, alternating columns are right/left aligned. Select boundaries by the intended anchors, not by individual characters. Use `{}+{}`, `{}\cdot{}`, or `{}={}` when a cell boundary would otherwise lose binary-operator or relation spacing. The empty groups preserve atom spacing; they are not padding columns. Inspect the rendered gaps.
- Preserve existing commands such as `\frac` and the surrounding math style. Do not switch to `\tfrac`, script style, or an array's default text style to reduce width. Keep units attached to the proper result and punctuation outside the mathematical term when appropriate to the source.

The [examples](examples.md) include complete before/after snippets for these choices, including a wrapped array with spanning cells. These are alternatives, not a required global template.

## Measure the complete block in its host

Use the actual local `\linewidth` where the display is placed; nested environments can reduce it. Leave comfortable separation from labels, neighboring content, and enclosing borders. Do not introduce a universal numeric fit threshold.

For difficult cases, temporarily box the **complete proposed block** in an isolated copy with its original font and math style and inspect `\wd` versus the local width. Do not measure cells independently and sum widths from a single row. For example, the wide symbolic component in one row and the wide numerical component in another can jointly enlarge an alignment grid.

Measure piecewise constructions as a whole, including the left-hand name, equality, brace, expressions, and condition column. `cases` ordinarily uses text-style cells; if the source uses display-style fractions, retain that style explicitly or retain its existing display-style cases mechanism. Do not introduce an unrelated package solely for convenience.

Width measurements and overfull-box messages are diagnostics. They do not reveal whether the right mathematical terms align or guarantee freedom from visual overlap. A reported fit with no breathing room is a reason to consider a better wrap, not permission to crowd the equation.

## Build and inspect

Use the project's existing engine, fonts, build command, and output conventions. Run enough passes for stable numbering and references. Keep auxiliary output out of source directories when the project supports that. Render the final PDF with an available PDF renderer, such as Poppler's `pdftoppm`, and open every affected page image. Existing repository render helpers may be used when compatible; no particular helper is a dependency of this skill.

Compare source content and inspect rendered correspondence separately. Check intercell operator spacing, exponent attachment, fraction size, braces, branch conditions, equation numbers, margins, headings, and page transitions. Follow reflow beyond the edited pages until it stabilizes. Rebuild and inspect again after repairs. An explicit source-only request bypasses build and render; disclose that verification limit.
