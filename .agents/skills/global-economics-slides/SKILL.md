---
name: global-economics-slides
description: Create standalone student-facing LaTeX Beamer lessons with a live consolidated highlight legend, step-by-step classroom worked examples, and a brief synthesis.
---

# Global Economics Slides

Every structural connector, tree branch and dependency arrow shaft must use only horizontal/vertical segments with crisp 90-degree bends. Read [orthogonal routing](../math-summary-diagrams-home-practice/references/orthogonal-routing.md) when creating or adapting these lines; it covers ports, corridors, crossings and conflicts with essential mathematical geometry. Preserve source and assessment boundaries.

## Sources and scope

Identify the corresponding practice and classroom activity from the requested book year, grade, term, lesson, and criterion. Follow applicable repository instructions; infer routine metadata, language, and destination from the request and sources. Ask only about essential unresolved source identity or boundaries. A topic-only brief does not authorize an invented lesson.

Use the practice to identify the applicable consolidated highlight legend and semantic mapping. Use **all examples explicitly designated as worked examples in the classroom activity** as the main instructional content, unless the user selects a narrower set. Keep each example's context and identifiers distinct. Exclude guided examples, independent exercises, and their solutions unless explicitly requested. Read prerequisite definitions, instructions, and assumptions only as needed to explain the selected examples faithfully. The practice introduction is not a required teaching sequence or an additional content allowance.

Preserve context, assumptions, tasks, data, notation, formulas, calculations, precision, units, graphs, explanatory diagrams, comparisons, interpretations, and conclusions. Reorganize or condense faithfully; add no unrelated situations, exercises, or substantive extensions. Report missing solutions or prerequisites and substantive source inconsistencies instead of silently inventing replacements. Do not modify source activities without authorization. Official criterion wording does not expand instructional scope.

Keep a source map in deck comments or temporary notes: both activity paths, example boundaries and identifiers, solution and prerequisite locations, registry identifier and renderer, metadata, and frame-to-source locations. Audit instructional fragments against it.

## Sequence and classroom development

Default presentation sequence: **title → step-by-step opening legend frames → consolidated legend recap (only for a multi-frame opening legend) → step-by-step classroom worked example(s), with mathematical diagram sequences → brief synthesis**.

The title is the first frame and includes the topic, available lesson metadata, and verbatim official criterion wording with its identifier. Preserve each criterion when multiple apply. Disclose missing metadata or official text. If criterion continuation is necessary, place it after the consecutive opening legend frames and their conditional recap.

Immediately after the title, show the applicable live consolidated legend using **Symbol or notation | Concept | Brief meaning**. Resolve the source identifier through the shared registry and renderer definitions, including source-local overrides, inherited fields, palette aliases, and intentional renderer filtering. Preserve every rendered row, registered concept, notation, meaning, and semantic color. Do not replace it with a manually chosen subset or a new palette. Split the complete legend across consecutive readable frames with repeated headers; never omit rows or use unreadable text to force fit. If selection is missing or ambiguous, report the specific gap instead of inventing a legend. Inline a faithful resolved snapshot for portability, recording its origin in comments.

Introduce and connect concepts when needed in each classroom example. Develop **context and question → relevant concept and notation → formula → substitution → calculation → graphical representation → contextual interpretation**. Use as many readable frames as necessary; preserve source comparisons and explanatory diagrams. Present tasks before revealing answers; use stable overlays for progressive reasoning and results. End with a short synthesis derived from the selected examples. A separate detailed notation reference or end-of-deck legend remains optional when it serves a teaching purpose; it does not replace or relocate the conditional opening recap.

### Final assembly of the opening legend

First complete the deck's basic instructional structure and content, including the three-column opening teaching sequence. Then inspect that completed sequence during final assembly, before final compilation and visual review. Count **logical Beamer frames**, not PDF pages: several overlays within one frame still count as one.

If the opening legend spans **two or more logical frames**, generate exactly one consolidated recap frame and insert it **immediately after the last opening legend frame**, before any criterion continuation or remaining lesson content. Authoring it during final assembly does not place it at the end of the presentation. If the opening legend uses only one logical frame, do not add a recap automatically.

The recap uses only **Symbol or notation | Concept**, translated consistently. Derive it from the same resolved legend data or faithful inline snapshot as the teaching frames: retain every presented row in its original order, exact notation, concept names, and component-level semantic treatments. Omit the entire Brief meaning column and its contents from this view only; preserve them in the teaching frames and underlying definitions. This is a compact view of the existing legend, not a new mapping, independently selected subset, or detailed notation reference.

Show the complete recap together on one fully visible frame, without progressive reveals. Retain the established typography, renderer, toggle behavior, and standalone definitions. Use suitable column widths, wrapping and spacing; repeated side-by-side two-column blocks may divide the ordered inventory into contiguous groups on that same frame. Do not omit rows, split the recap across frames, use tiny text, or scale the entire table. If all rows cannot fit legibly under the established layout rules, report that specific limitation instead of silently weakening these requirements.

On reruns, update or relocate the existing recap rather than adding another; remove an automatically generated recap if the revised opening legend has only one logical frame. Preserve compatible anchors and refresh affected navigation, source-map frame IDs and logical frame totals after insertion, relocation or removal. This skill owns the trigger, assembly and placement, and deck validation; the legend companion specifies the derived view and the highlighting companion applies the existing mapping. This recap requirement applies only to slide decks, never printable practices or other formats.

### Mathematical procedure overview and summary sequences

This skill identifies the source-grounded procedures that require diagrams and owns their coverage and instructional placement. Identify every coherent process or subtask spanning two or more logical instructional frames; overlay pages are not separate frames and unrelated adjacent frames do not form a process. Record source boundaries and frame membership in the source map.

When qualifying processes or task maps are present, invoke [math-summary-diagrams-slides](../math-summary-diagrams-slides/SKILL.md): read its SKILL.md and follow its workflow within this task. Load it only for map authoring or substantive adaptation; a metadata-only or unrelated text edit does not regenerate maps. Full authoring and substantive adaptation must include all required maps.

Place an opening overview **sequence** immediately before each qualifying process and its matching closing summary **sequence** immediately after the last instructional frame. Avoid equivalent duplicate sequences when process and subtask cover the same explanation. After the final subtask summary of a task with several subtasks, include a complete combined task diagram sequence, including relevant single-frame subtasks. Equivalent coverage may serve both closing and combined roles without duplication when geometry and placement agree.

A legible complete diagram uses one frame per state. Otherwise each sequence alternates full-diagram locator → readable zoom, covering all mathematics, connectors, graphs and interpretation with meaningful overlap. The initial full view may locate the first zoom; every zoom has its full locator immediately before it. Opening views conceal unrevealed mathematics with neutral placeholders in the same geometry used by completed closing views. Tiny orientation text never authorizes an early answer.

Diagram stages represent mathematical objects/operations and need not correspond one-to-one with instructional frames. Preserve traceability to every relevant instructional frame and substantive representation. Generated full/locator/zoom frames are excluded from instructional inputs and qualifying-process detection, preventing recursive diagrams. Count these views normally as logical frames; refresh source maps, anchors, navigation and totals when inserting/updating sequences.

Pass source boundaries, process structure, logical frame IDs, relevant completed content and known/unrevealed values, semantic mapping and destination constraints. Receive integrated diagrams/sequences, insertion points, frame-to-stage coverage and diagram-validation results. Verify required placements during final deck review; the companion owns construction, shared geometry, dependencies/routing, viewport planning/coverage and diagram-specific reveal/visual validation.

Reuse the established mapping. Consult [math-legend-highlight](../math-legend-highlight/SKILL.md) only for unresolved table/mapping design and [math-practice-highlights](../math-practice-highlights/SKILL.md) only for unresolved application mechanics. These companions do not expand source scope or override this sequence.

## Visual system

Copy [assets/beamer_starter.tex](assets/beamer_starter.tex), retaining its inline preamble. Replace neutral metadata and the empty criterion before delivery, then author source-derived frames. Read [references/layout-and-build.md](references/layout-and-build.md) for optional mechanical patterns and build checks.

| Element | Default |
| --- | --- |
| Canvas | `beamer`, `12pt`, `aspectratio=169`, white background |
| Colors | Ink `132A3E`; teal structure/accent `17675E`; pale teal footer `EAF2F1` |
| Typography | T1 Latin Modern sans serif text; standard Beamer math; body `\normalsize`; frame titles `\Large\bfseries` |
| Opening | Left aligned, vertically balanced with `\vfill`; teal bold metadata, `\medskip`, ink `\huge\bfseries` topic, `\bigskip`, normal-size official criterion; omit author/date unless supplied |
| Content | Top-aligned `[t]` frames, ragged-right prose, 9 mm side margins; title top skip `.5em`, bottom skip `.25em`; paragraph skip `.35em`, no indent; `\medskip` between conceptual blocks |
| Tables/comparisons | Top-aligned paired columns `.485\textwidth` each; tables at local `\linewidth`; ragged-right prose cells, aligned numeric cells; `booktabs` horizontal rules, no vertical rules; `\arraystretch=1.22`, `\tabcolsep=4pt` |
| Equations | Centered displays; `aligned` at relation signs; above/below display skips `6pt plus 2pt minus 2pt`; operators outside highlights |
| Footer | Full width, height `3ex`, depth `1.3ex`, 9 mm side insets; teal `\footnotesize`; short current section left, logical `frame/total` right; title included in total; hidden navigation icons; no automatic section-divider frames |
| Highlights | Baseline-aligned rounded marker, 1 mm corners; role-color fill at `.32` opacity; opaque ink text; `.6mm` horizontal padding; `\GEHighlightVerticalPadding=.5mm` above and below content, no outline |

Use readable text and restrained emphasis. Use `\small` only for compact legends, table labels or readable map navigation when needed. Split crowded frames before reducing type size; avoid `shrink`, whole-frame scaling, and decoration unrelated to instruction. Only the diagram content in full orientation/locator views has the uniform whole-diagram scaling exception defined by the diagram companion, even to extremely small type. Readable zooms then cover that same diagram. Frame titles, footers/navigation, ordinary teaching content, opening legends and the conditional legend recap retain their existing readability rules; this exception never applies to printable practices.

## Semantic meaning and stable overlays

Apply the consolidated mapping throughout prose, equations, substituted values, results, tables, and diagrams. Use the corresponding practice's graph treatments where they implement that mapping: curves, markers, shading, axis notation, and coordinate components must follow their mathematical roles. Preserve axis orientation, data, units, and precision. Distinguish nominal confidence from model coverage when rounded cutoffs differ. Copy required definitions inline; never invent a palette. Labels and notation must remain understandable in grayscale and with highlights disabled. Keep all content when the inline switch is off and preserve the source's delivered toggle setting.

Use the single slide-only length `\GEHighlightVerticalPadding` (default `.5mm` per side) through `ge marker` for every highlight wrapper in prose, equations, tables, substitutions, results, and diagram labels. Keep the parameter and renderer inline. Preserve baseline alignment and all mathematical styles, including subscripts/superscripts. Keep registry semantics, printable practice/classroom padding, colors, opacity, horizontal padding, corners, and disabled behavior unchanged. See [renderer mechanics](references/layout-and-build.md#slide-highlight-renderer).

Use short baseline-aligned highlights; do not nest markers or highlight entire derivations. Keep relation signs, alignment separators, and line breaks outside markers. Present questions before answers, checking captions, diagrams, and earlier tables for premature exposure. Use explicit indices and space-reserving `\visible` or equivalent; `\GERevealCell` handles paragraph cells. Reserve final equation/table geometry and fixed diagram bounds on every overlay. The final overlay must form a complete coherent frame. Hand completed content and known/unrevealed boundaries to the diagram companion for reuse in maps. Use logical Beamer frame counters, never physical PDF page numbers.

## Destination and portability

Honor an explicit destination. Otherwise inspect neighboring directories and filenames, derive the corresponding slides folder in the same book/grade/term, and retain lesson, criterion ordering, and meaningful variant suffixes. The usual pattern is `book<year>/grade<grade>/term_<term>/3-slides/G<grade>_T<term>_L<lesson>_<criteria>_slides.tex`; follow actual local conventions when they differ. Do not invent metadata merely to satisfy this pattern.

Keep theme, macros, highlight definitions, role colors, and styling inline in every delivered `.tex`. Use standard packages and local drawings where practical. Inline or reproduce required representations; if an external asset is essential, supply a portable copy beside the deck with relative references. Compiling must not require the practice source, repository preambles, another skill, absolute resource paths, deck screenshots or an existing compiled PDF. Render mathematical diagrams and every full/locator/zoom view natively from one inline definition, with shared coordinate bounds and no compilation-time practice/PDF dependency.

Deliver `.tex` and, when LaTeX is available, a matching PDF beside it. Keep auxiliaries and inspection images in an isolated build directory. Report the selected example, any coverage limitation, validation results, and unperformed checks.

## Validation checklist

- [ ] Verify paired sources and the selected classroom worked-example boundaries; include all designated examples unless narrowed by the user. Exclude guided/independent work and unrelated practice material. Record prerequisites and the frame source map.
- [ ] Resolve the exact legend identifier, renderer, overrides, inherited meanings, palette, and intentional filtering. Compare all rendered rows against the complete consecutive opening legend; disclose missing/ambiguous definitions.
- [ ] Verify title and verbatim official criteria, readable three-column opening teaching frames, and title → opening legend → conditional recap → remaining lesson order. Preserve any separate end-of-deck reference's optional status and teaching purpose.
- [ ] After completing basic content, count logical opening legend frames, ignoring overlays. For two or more, verify exactly one immediately following recap, with only Symbol or notation | Concept, all ordered rows and component treatments from the same resolved data, no meanings or reveals, and a legible single-frame layout. For one, verify no automatically generated recap. Check rerun reuse/relocation/removal, anchors and affected navigation/totals; disclose any one-frame fit limitation.
- [ ] Check all tasks, calculations, assumptions, precision, units, graphs, explanatory comparisons, interpretations, and conclusions against sources. Surface substantive source inconsistencies.
- [ ] Check semantic roles in text, substitutions, results, axes, markers, shading, curves, and coordinate components. Preserve source orientation and identifiers; distinguish nominal and theoretical quantities.
- [ ] Verify the single inline `\GEHighlightVerticalPadding` length (`.5mm` per side by default) reaches every highlight wrapper, with no conflicting slide defaults. Preserve registry semantics, printable renderers, other marker properties, baseline alignment, math styles, and disabled behavior.
- [ ] Verify qualifying process/subtask coverage, immediate opening/closing sequence placement, no equivalent duplicate sequences and complete combined-task coverage after the final subtask summary, including relevant single-frame subtasks. Exclude generated views from inputs/triggers but include them in logical numbering. Review the companion's source-to-stage fidelity, shared geometry, locator/viewport correspondence, meaningful overlap, complete zoom coverage, dependencies, answer concealment and rendered validation before final deck approval.
- [ ] Compile isolated portable sources at least twice and until references and frame totals settle. Resolve errors, relevant warnings, missing glyphs, and overfull boxes.
- [ ] Render and inspect all final logical frames plus representative early/intermediate overlays, covering the title, entire teaching legend and conditional recap, tasks, dense tables/equations, graphs, comparisons, and synthesis. Expand inspection for layout/timing risks.
- [ ] Check clipping, highlight clearance above/below content, baseline alignment (including subscripts/superscripts), readability, stable placement, task-before-answer timing, section labels, and logical frame totals.
- [ ] Compile and inspect temporary highlights-disabled and grayscale versions for retained content and understandable roles; preserve the delivered toggle setting.
- [ ] Fix and recheck affected frames. Report actual validation, coverage limitations, and any checks that could not run.
