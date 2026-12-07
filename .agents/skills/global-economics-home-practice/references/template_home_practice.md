# Home Practice Activities Authoring Guide

## Source and shared inputs

Copy the [LaTeX scaffold](../assets/template_home_practice.tex) into the intended source directory. Replace the bracketed placeholders and remove unused optional blocks.

For diagram work, invoke [math-summary-diagrams-home-practice](../../math-summary-diagrams-home-practice/SKILL.md). Its [canonical asset](../../math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex) is copied beside the source under the unchanged filename `practice_procedure_diagrams.tex`, already input by the scaffold. The companion owns deployment, local-consumer comparison and preserving customized snapshots. Existing deployed snapshots need no migration and load their local copy. When previewing the scaffold directly from its own `assets/` directory, it falls back to the companion's canonical asset if no local copy exists. This scaffold-only fallback does not replace deploying the asset beside a finished activity.

Keep the scaffold's `\input@path` setup and load the [shared preamble](../../../../book/preamble/preamble_exams.tex) once. It initializes the document class and loads the shared layout and navigation commands. The relative search paths cover the scaffold's directory and typical activity directories under `book/`.

When the output source directory is outside that search range, add the absolute `book/preamble/` directory to `TEXINPUTS` for the build session. Include the trailing slash on the directory and an empty path component for TeX's default search paths. This also resolves nested inputs. In PowerShell, use a semicolon as the path separator and replace the placeholder path below. On systems with a POSIX shell, use a colon as the separator.

```powershell
$env:TEXINPUTS = 'C:/path/to/repo/book/preamble/;'
```

## Section layout

Keep the title, linked contents, **Evaluated criteria**, and a brief instruction to try each task before opening its solution in the unnumbered front matter. Use `\section` for the four required stages, even for a short activity.

After `\maketitle`, set `\setcounter{tocdepth}{1}` and `\setcounter{secnumdepth}{2}`, then put `\phantomsection\label{toc}` immediately before `\tableofcontents`. Follow with `\section*{Evaluated criteria}` and a `description` list containing explicit criterion IDs and exact wording, then preserve the activity-specific **How to practise** instructions. **Evaluated criteria** must remain visible and unnumbered, outside the numbered activity sequence, and must never appear in the contents or PDF outline. Never use `\addcontentsline{toc}{section}{Evaluated criteria}` or any equivalent contents or outline insertion. Insert `\clearpage` before `\section{Introduction}\label{sec:introduction}` and begin its instructional content with `\subsection*{Highlight legend}`.

1. **Introduction** — Make the concise highlight legend the first instructional content, with at most a brief heading or one-sentence lead-in before it. Follow it with at least two short, accessible introductory examples that establish the notation, quantities, units, and relationships used later. These are motivating situations, distinct from General Worked Problems. Add a quick check where it helps.
2. **Notation Reference and Practice Procedure** — Present the detailed notation reference with general definitions and separate contextual meanings in concise example-linked bullets. Follow it with reusable steps for choosing an approach, reasoning through the task, and interpreting or checking the result.
3. **General Worked Problems** — Use numbered problem subsections with self-contained prompts and criterion-linked worked solutions. An optional follow-up can change an input, assumption, constraint or representation; ask how that change affects the reasoning and what the available information supports.
4. **Advanced Problems** — Build on the same reasoning at the requested level. Ask students to connect ideas, compare cases or representations, or justify a conclusion under more demanding conditions. Use the linked problem pattern here too.

When distinct concepts, methods, or problem families need separate framing, replace the single General Worked Problems section with two or more consecutive `\section{General Worked Problems --- [Descriptive Focus]}` blocks. Give each block its own section label and linked problem list. This is the only split that adds numbered top-level sections. Keep Advanced Problems last and organize all other material within the four stages using subsections. Put requested independent practice in a distinct subsection within the appropriate stage.

## Complementary tables and introductory examples

The scaffold includes separate three-column concise and four-column detailed tables, with labels `tab:highlight-legend` and `tab:notation-reference`. Reuse them and any existing equivalents on reruns. Preserve a single concept–notation–highlight mapping across both; use shared role macros, not duplicated table bodies. [math-legend-highlight](../../math-legend-highlight/SKILL.md) owns that design and navigation; [math-practice-highlights](../../math-practice-highlights/SKILL.md) owns body markup, renderer integration, semantic highlighting within diagrams, toggles, and semantic validation. Apply the design once, then the markup; do not loop between skills.

Use **Symbol or notation | Concept | Brief meaning** for the concise legend and **Symbol or notation | Concept | Definition | Meaning in the introductory examples** for the detailed reference. Translate these headers and example labels consistently; Spanish equivalents are given in the legend skill's LaTeX reference. The concise legend contains short meanings and essential notation only. Keep derivations and worked calculations out of it. The detailed table separates general definitions from what each symbol represents in actual introductory situations; use concise bullets such as “Example 1: …”, linked to the corresponding example anchor. Include only relevant examples per row.

Replace each introductory-example placeholder with a short motivating situation, enough givens and units to interpret its notation, and an accessible relationship or interpretation. Do not turn these into extra full worked problems. Do not repeat long explanations in table cells. Tables must not expose answers required in later independent tasks. Keep the front matter and numbered top-level stages intact; any introduction index must not displace the first instructional legend.

The scaffold loads the existing renderer once and places the commented disable toggle immediately after it. Define topic-specific role macros as needed, reuse them in tables and body, and preserve any existing toggle setting when adapting an activity. Highlights off must retain all text and notation. Preserve component roles in composite expressions, including substitutions.

## Required diagram integration

Follow the parent's companion invocation trigger. Keep a detailed example-value diagram after each relevant introductory example, a symbolic diagram for each relevant family connected to the written procedure, and every worked task's compact actual-value summary after reasoning and before return navigation, including follow-ups and advanced work. Distinct procedures need separate summaries or a divided composite; independent and assessed tasks remain unsolved. The [diagram companion](../../math-summary-diagrams-home-practice/SKILL.md) owns family analysis, the API, geometry, deployment and diagram validation. Scaffold comments mark integration points rather than prescribing a mathematical model.

The scaffold actively demonstrates the current `PracticeMap` API with one illustrative family declared once: known distance and time → rule and substitution → result and check. A 120 km journey taking 2 h gives an average speed of 60 km/h, checked by multiplying speed by time. The detailed version follows introductory example 1, the symbolic version follows the procedure, and the compact version follows a separately marked illustrative worked calculation before return navigation. The three generic criterion-linked solutions retain insertion guidance for their own diagrams; the sample does not solve those placeholders. Adapt or remove the illustrative material together when authoring the activity. Neither three stages, three cards nor distance divided by time is universal. This usage example does not replace invoking the companion for full diagram authoring or substantive adaptation.

## Navigation

- Keep `\phantomsection\label{toc}` immediately before `\tableofcontents` for the return arrows. Keep **Evaluated criteria** out of both the contents and PDF outline; its starred heading does not need a contents insertion or bookmark command.
- Label each numbered group section and problem subsection just after its heading. At the start of each group, use `\SectionProblemsTableOfContents` with one `\SectionProblemLink{problem-label}{problem title}` per problem. Separate rows with `\\` and omit the final row break.
- Use `\QuestionsTasks[group-label]{entries}` for tasks with linked solutions. Each comma-separated entry takes the form `{criterion suffix}/{solution label}/{task text}`. Brace all three fields to protect commas and slashes in them. Pass the actual criterion suffix, including any subcriterion suffix, with an explicit task index when required. The command adds `C` to the first field; it does not generate task indices. Do not pass `C` in that field.
- When a criterion repeats within a problem, use `C[n]-[i]`, where `n` is its criterion suffix and `i` is its task index within that problem, starting at 1. Use the same identifier in the task label and starred solution heading. Number mixed criteria independently (for example, C9-1, C4-1, C9-2, C4-2); a criterion appearing once may retain its unsuffixed identifier. Apply the same convention in advanced problems. Keep full IDs and exact official wording in **Evaluated criteria**; task indices do not create new criteria.
- Give each linked solution a unique label immediately after its heading. With the shared preamble, a starred solution heading supplies its own hyperlink target. End the solution with `\secInicio[problem-label][group-label]` to provide return links to the contents, the problem, and the group heading above its problem list. For a solution placed elsewhere, use the original problem and group labels for those returns.
- For independent tasks whose solutions are absent from the activity PDF, use a plain criterion-labeled list and point any return navigation to existing anchors. Use the linked task command when solutions appear elsewhere in the same PDF.

The scaffold's explicit fields are:

```tex
\QuestionsTasks[sec:general-worked]{
    {[n]-1}/{sol:example-task}/{[Criterion-linked initial application.]},
    {[n]-2}/{sol:example-task-second}/{[Criterion-linked second application.]},
    {[n]-3}/{sol:example-task-third}/{[Criterion-linked third application.]}
}
```

Replacing `[n]` with `9` produces C9-1, C9-2 and C9-3. Match these to `\subsubsection*{C[n]-1 [Criterion-linked initial application.]}` and its second/third equivalents, with labels `sol:example-task`, `sol:example-task-second` and `sol:example-task-third`. End each solution with `\secInicio[prob:example][sec:general-worked]`. Three tasks demonstrate the pattern, not a required count; add or remove entries and corresponding solutions together. A task that changes an input, assumption, constraint or representation can be a useful follow-up, but every second task need not be one.

## Graphs

Use the [shared graph index](../../../../book/preamble/graphs/README-graphs.md) to discover graph commands. Open the selected macro's definition to confirm its arguments, units or conventions, and dependencies. Add the required `\input{graphs/...}` lines after the shared preamble. Load only the graph files and dependencies used by the activity. Use local TikZ or PGFPlots when no shared command fits.

Place a graph beside its calculation or table when both remain legible. Use two top-aligned `minipage` blocks with `\vspace{0pt}` at the start of each and leave room for the gap between them. Size the graph to its local `\linewidth`. Stack the blocks when the axes, labels, or reasoning need more width. Check that labels, units, scales, domains, and highlighted features agree with the mathematics.

## Build and inspect

Run pdfLaTeX from the activity's source directory so relative inputs resolve from there. Set `$activitySource` to the source filename and `$buildDirectory` to an existing absolute temporary directory to keep build artifacts separate from the source.

```powershell
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$buildDirectory" "$activitySource"
```

Repeat until the contents and cross-references resolve and the log has no undefined references, duplicate destinations, or requests to rerun. Inspect the PDF for legible equations, tables, and graphs, and for clipping or awkward page breaks. Follow the contents entries, problem list links, task links, and return arrows to confirm that each lands at the intended heading or contents.

As a final check, compare the source headings with the numbered entries in the compiled contents. Verify Introduction, Notation Reference and Practice Procedure, General Worked Problems, and Advanced Problems in that order, with Advanced Problems last. If the count exceeds four, verify that every extra heading comes from replacing the single General Worked Problems section with consecutive focused groups and that each group has a linked problem list. Confirm that front matter is unnumbered and that any independent practice sits within its stage.

Confirm **Evaluated criteria** is visible and unnumbered in the rendered front matter but absent from the compiled contents and PDF outline entries. Inspect the source and scaffold for any equivalent contents or outline insertion, not just the literal prohibited command.

Verify concise legend → at least two introductory examples → detailed reference in Section 2 → practice procedure in the source and PDF. Inspect both table schemas, linked contextual bullets, shared semantic treatments, enabled/disabled highlights, grayscale readability, and no duplicate tables or anchors.

Verify detailed introduction → symbolic procedure → every actual-value worked summary for each family, including variants. Review the [companion's diagram validation handoff](../../math-summary-diagrams-home-practice/references/validation.md), then complete document-wide checks with [update-latex-complete](../../update-latex-complete/SKILL.md).

For any structural diagram or line-connected annotation, follow [orthogonal routing](../../math-summary-diagrams-home-practice/references/orthogonal-routing.md), including first/last segments and sharp bends. Use the companion's orthogonal helpers; recheck corridors after card-size or highlight changes. Report essential sloping mathematical content conflicts explicitly while preserving its mathematics.
