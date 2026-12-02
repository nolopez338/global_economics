# LaTeX mechanics

Use this reference when editing LaTeX. The mathematical decisions in SKILL.md govern environment selection; environment names do not classify the mathematics.

## Local alignment

- Read the preamble and local wrappers, including custom equation commands, lists, columns, minipages, and numbering conventions. Preserve the enclosing display and its labels whenever possible. An `align` environment can number multiple rows; replacing it with an `equation` containing `aligned` can silently remove equation numbers or anchors.
- Use `aligned` for structural relation alignment, `alignedat` for intentional local substitution columns without automatic inter-pair gaps, and `split` for coherent continuations inside one equation. Give each calculation its own boundaries. Related calculations may share a primary anchor without sharing their internal term columns; unrelated procedures keep independent groups.
- A carefully configured math `array` is useful when a collapsed result must span term columns. Load `array` only if needed and not already available. In a display, ordinary array cells are text style: explicitly preserve display style, for example `>{\displaystyle}r`. A `\multicolumn` overrides that column declaration, so repeat `\displaystyle` in its content.
- Keep fractions, powered factors, and delimited groups inside a cell. `\left` and `\right` cannot be paired across cells. Prefer a different alignment boundary to delimiter workarounds that alter size or spacing.
- In `alignedat`, alternating columns are right/left aligned. Select boundaries by the intended anchors, not by individual characters. Use `{}+{}`, `{}\cdot{}`, or `{}={}` when a cell boundary would otherwise lose binary-operator or relation spacing. The empty groups preserve atom spacing; they are not padding columns. Inspect the rendered gaps.
- Preserve existing commands such as `\frac` and the surrounding math style. Do not switch to `\tfrac`, script style, or an array's default text style to reduce width. Keep units attached to the proper result and punctuation outside the mathematical term when appropriate to the source.

The [examples](examples.md) include complete before/after snippets for these choices, including a wrapped array with spanning cells. These are alternatives, not a required global template.

## Coherent listings spanning separate displays

Treat the primary relation anchor and the substitution columns as two levels. For a listing such as `q_0(p)`, `q_1(p)`, and their evaluations, align the first equality across the listing and keep each pair's coefficients, powers, terms, and later results aligned within that pair. Do not stretch every pair to one factor grid.

Separate centered `aligned` or `alignedat` blocks do not coordinate their first relation positions. Even equal-width left-hand sides can drift when total block widths differ. Choose a native local arrangement with a common origin and a controlled left-hand region:

- If one display is appropriate, use a shared outer relation column and independent nested right-hand structures. Preserve labels, row numbering, and calculation boundaries. A single `aligned` or `array` is unbreakable: do not absorb a long listing into it merely for alignment. A top-level `align` can permit breaks between rows with suitable local break controls, subject to the host's conventions.
- When displays should remain separate, use the same local horizontal origin for each complete block and a common measured left-hand width, right-aligned before the primary relation. For example, a full-`\linewidth`, left-aligned `\makebox` around each natural-width math block provides a common origin; a measured `\makebox` for each left-hand side provides the relation offset. Each block retains its own native substitution columns. Case 8 in [examples](examples.md) is a complete scoped example.
- Measure the widest left-hand side in the intended math style, including its highlights or other wrappers, across the coherent listing. `\settowidth`/`\sbox` can measure without adding visible content. Use a local helper and measured lengths, not literal spaces, phantom factors, duplicated visible expressions, or guessed horizontal offsets. Do not change the shared preamble. End the local geometry at the listing boundary; reassess it if the host width changes.

The full-width outer box supplies geometry, not fit: its natural-width contents can still protrude. Measure each complete inner block after imposing the shared left-hand width, including every local term column, relation gap, highlight, and enclosure, against the actual available width. Keep numbering outside that budget where the native display requires it. The unnumbered example must be adapted to an existing numbered host without losing or colliding with its labels.

Keep separate display boundaries and page-break opportunities between calculations. Do not box the entire listing. A single short pair may remain unbreakable when it fits the host; if a pair itself is too tall or wide, choose a breakable native arrangement or coherent wrapping. When different relation glyphs occur, align the native relation-cell anchor and inspect the result; glyph widths need not match. Do not adjust mathematical signs to make them look alike.

Verify the **rendered** primary relation positions across displays and the local substitution positions separately. A common left-hand width, identical `&` placement, or a successful build proves neither. Compare relation glyph positions or their intended cell anchor in the PDF/browser output, then inspect the pages for readable spacing and correspondence.

## Measure the complete block in its host

Use the actual local `\linewidth` where the display is placed; nested environments can reduce it. Include highlights and enclosing structures. Leave comfortable separation from labels, neighboring content, and enclosing borders. Do not introduce a universal numeric fit threshold.

For difficult cases, temporarily box the **complete proposed block** in an isolated copy with its original font and math style and inspect `\wd` versus the local width. For full-width placement wrappers, measure the inner mathematics as well; a wrapper's declared width can conceal overflow. Do not measure cells independently and sum widths from a single row. For example, the wide symbolic component in one row and the wide numerical component in another can jointly enlarge an alignment grid. Include shared structural widths even when factor columns stay local to each calculation.

Measure piecewise constructions as a whole, including the left-hand name, equality, brace, expressions, and condition column. `cases` ordinarily uses text-style cells; if the source uses display-style fractions, retain that style explicitly or retain its existing display-style cases mechanism. Do not introduce an unrelated package solely for convenience.

Width measurements and overfull-box messages are diagnostics. They do not reveal whether the right mathematical terms align or guarantee freedom from visual overlap. A reported fit with no breathing room is a reason to consider a better wrap, not permission to crowd the equation.

## Build and inspect

Use the project's existing engine, fonts, build command, and output conventions. Run enough passes for stable numbering and references. Keep auxiliary output out of source directories when the project supports that. Render the final PDF with an available PDF renderer, such as Poppler's `pdftoppm`, and open every affected page image. Existing repository render helpers may be used when compatible; no particular helper is a dependency of this skill.

Compare source content and inspect rendered correspondence separately. Check actual primary relation anchors across the intended listing, local substitution anchors, collapsed-result groups, intercell operator spacing, exponent attachment, fraction size, braces, branch conditions, equation numbers, margins, headings, and page transitions. Ordinary derivations may align `=`, `\iff`, or inequalities without term columns. Follow reflow beyond the edited pages until it stabilizes. Rebuild and inspect again after repairs. An explicit source-only request bypasses build and render; disclose that verification limit.
