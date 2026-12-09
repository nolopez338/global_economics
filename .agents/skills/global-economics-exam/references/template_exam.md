# Exam template and build guide

## Sources and dependencies

Copy both [exam scaffold](../assets/template_exam.tex) and [response component](../assets/template_exam_responses.tex) beside the new exam. Rename the response file to match the assessment family if useful and update its `\input` call. The component contains actual response-page content; it is not a standalone document. All helpers are defined once in the exam scaffold so integrated spaces can use them too.

The [authoritative reference](../../../../book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_1_1.tex) supplies the full-width front matter, unbalanced columns, detailed score matrix, compact hierarchy, neutral response frames, top-aligned pairs, tables and writing areas. Preserve the reference. Do not transfer its probability tasks, numerical data, units, teacher/year, six-question count, two-sheet count or assessment policies. The scaffold intentionally uses generic output placeholders and unequal task counts, including nested subparts; neither its three questions nor its single demonstration response sheet is compulsory. Graphs are conditional. PMF/CDF tables are not required.

The scaffold loads [preamble_exams.tex](../../../../book/preamble/preamble_exams.tex) once, which loads [preamble_G10_T1_C2C3.tex](../../../../book/preamble/preamble_G10_T1_C2C3.tex), then [preamble_G10_T1_C1C2C3.tex](../../../../book/preamble/preamble_G10_T1_C1C2C3.tex), then [preamble.tex](../../../../book/preamble/preamble.tex), and adds [preamble_exam_layout.tex](../../../../book/preamble/preamble_exam_layout.tex). Despite historical filenames, this inheritance supports different grades/topics. It supplies 11 pt article typography, TikZ/PGFPlots, tcolorbox, tabularx, multirow, multicol, enumitem, needspace, scoring helpers and the continuous question counter. `varwidth` is loaded locally for wrapping headings. Do not reload a class, document environment or shared preamble in the response component.

The shared exam layer sets side margins to .3 in, top .4 in and bottom .55 in; the scaffold locally specifies Letter portrait and single line spacing, matching the reference's compact presentation. Adjust paper, orientation and margins once near the top for an explicit request; responses inherit the same settings. The general preamble does not explicitly select paper size, so do not rely on the installation default. No shared-preamble change is needed.

Input search paths cover the asset directory and common book locations. For other locations, set the shared preamble directory in `TEXINPUTS` for the build session. Use forward slashes, a trailing slash and an empty component for TeX defaults; PowerShell separates components with semicolons. Restore the previous value after building.

```powershell
$previousTexInputs = $env:TEXINPUTS
$env:TEXINPUTS = 'C:/path/to/repo/book/preamble/;'
# Run builds here; restore in finally when scripting.
$env:TEXINPUTS = $previousTexInputs
```

The local `\graphicspath` and `TEXINPUTS` resolve the [logo](../../../../book/preamble/logo.png). Add exam-specific image folders as braced entries with trailing slashes. Build from the exam source directory so the adjacent response component resolves reliably; an output directory redirects build files, not source lookup.

## Front matter and version

Keep the three-cell institutional header, `\LearningObjective{objective}{criteria}` and `\StudentInfo` outside the columns, spanning the printable width. The local header retains the reference's 2.8 cm side cells and computes the center width after padding/rules. Supply actual grade, designation, title, applicable teacher, term and year; omit inapplicable center-cell lines. Separate criterion descriptions with `\par`; tune the objective share with `\setYColumnWidth`.

Assign versions using the [skill's existing rules](../SKILL.md#version-metadata-and-header), including filename inference and family collision checks. The right cell has exactly three centered bold lines: term, school year, uppercase `V` identifier. The reference's `Ed. 1.1` is legacy and must become the appropriate `V` identifier in a newly authored/adapted exam. Do not alter the reference itself.

```latex
\CellCenter{\textbf{[Term]}\par\textbf{[School year]}\par\textbf{V1.2}}
```

The shared `\ExamHeader` fixes teacher/year and has no version argument. Use the scaffold's local three-cell adaptation; do not insert version into its term argument. Preserve inherited widths and typography when adapting another exam, changing shared definitions only if necessary after inspecting consumers.

## Question-body sequence and flow

Use `multicols*` with two columns and `\raggedcolumns`: the final page flows down the left column then the right without balancing. `\raggedcolumns` alone in unstarred `multicols` does not disable balancing. Add `\columnbreak` only at a useful verified boundary, never as a universal question-count rule.

1. **Criteria assessment:** identify actual criteria and required evidence. Include only supplied policies. Clarify whether any passing threshold uses this exam or cumulative points. No default threshold, penalty, partial-credit policy or submission wording comes from the reference. Answer-location wording follows the selected mode.
2. **Available points:** unified detailed matrix described below.
3. **General tasks**, conditionally: common directions only when they remove repetition. Specify the question range/labels and criterion to which each direction applies. In every question retain explicit task IDs, marks and any precise shared-task reference. Do not hide scenario-specific requirements here; each question still supplies all its data, units and assumptions. Omit this section if it does not help.
4. **Contextual questions:** unstarred `\SubsectionBox{title\score{...}}`, immediately followed by `\QuestionLabel{unique-label}`. Never manually number headings. Starred section headings do not advance numbering. The local label helper captures the counter because the shared heading uses `\stepcounter`, not `\refstepcounter`.

Use `\score{criterion-\sml{points}}` for heading totals and `\sscore{criterion-\sml{points}}` beside every independently scored task. A mixed-criterion heading lists all criterion totals inside one `\score`, separated by `\quad`. Identify scored parts with letters, numbers, descriptive IDs or nested labels as appropriate; no a/b/c requirement. If (a) has separately scored (i)/(ii), show both marks and preserve those identifiers in the matrix and responses without double-counting the parent.

Keep a short question in a `minipage` only when the complete block fits the remaining column or a fresh column. For longer questions remove that wrapper, keep the heading with its opening context, and permit breaks between tasks. Keep a short data table/figure with its prompt. `\Needspace` protects openings, but a long paragraph or tall table needs its actual height considered. Size graphics and tables to local `\linewidth`; never subtract heading padding a second time.

## Detailed score matrix and reconciliation

Start with one matrix, not separate criterion-total tables. The first column uses `\ref*{question-label}`. A grouped header spans each criterion's actual task/subtask columns with `\multicolumn`; a second header names those IDs. Each row gives that question's allocation in the corresponding criterion/task cell and `---` for non-applicable cells. The final row spans each criterion group to show its total. Update the column specification, group spans and `\cline` ranges together when adding/removing tasks or criteria. A criterion with one task needs only one column.

Column IDs are local to their criterion and question: the same (a) may mean different outputs in different questions. Use the union of identifiers needed for each criterion, including a(i), a(ii), d or named tasks when present. Do not collapse independently scored subparts into one cell merely to fit. If a task assesses two criteria, enter only each criterion's share in its group and show both shares beside the task.

Maintain a private ledger `(question label, task ID, criterion, marks, required output, response location)`. Verify:

- Every scored allocation appears in exactly one matrix cell; no allocation is counted again at its parent task.
- Within each question, allocations for a criterion sum to its heading total.
- Within each criterion, all allocations sum to the matrix total; their sum is the exam total.
- Each ledger output has suitable response space in the chosen mode. Unscored reminders stay out of the matrix.

### Readable width and height fallback

Use normal/small readable text, concise task IDs and sensible cell padding first. Do not use `\resizebox`, `\scalebox` or tiny type to force a fit.

- If too wide for a column, close the columns and place the matrix full width at that position, then reopen `multicols*` for General tasks/questions. If needed, put Criteria assessment and matrix together in a full-width opening body segment to avoid a nearly empty column segment. Front matter remains unchanged.
- If still wide, split into labeled criterion/task-column panels such as “Available points (panel 1 of 2: C4, tasks a--d)”. Each panel repeats the question-number column and relevant rows, grouped criterion/task headers and dash cells. Show criterion totals once its final task panel is reached; distinguish any panel subtotal from the full total. Panels jointly represent the same detailed matrix, not independent criterion-summary tables.
- If too tall, split by question ranges with repeated grouped/task headers and question references. Show criterion totals at the final range or clearly identify carried subtotals. A full-width `longtable` outside `multicols*` may use `\endfirsthead`/`\endhead` for repeated headers and `\endfoot`/`\endlastfoot` for continuation/final totals. Do not put `longtable` in a minipage. Recheck the reading order and all ledger sums after splitting.

## Neutral styling, responses and graphs

`\SubsectionBox` is the centered question/section level with compact `black!10` fill, black .2 pt border and 2 mm corners. `\ExamTaskHeading` is left-aligned bold on `black!5`, without a border; `\ExamSubtaskHeading` is short bold underlined black text. Use only necessary levels. Headings wrap within local width; underlined subheadings must remain short.

Keep mathematics plain, with no semantic color coding or highlight legends. Inspect inherited helpers before use; do not bring teaching examples or procedural scaffolding into student exams. Use the [response-sheet guide](response_guides.md) for modes, sizing, frames, blank tables, graph areas and coverage. Its top/header/bottom horizontal rules replace the former vertical-only response-table rule. Given-data and score tables can retain their appropriate rules.

For supplied graphs, consult the [shared graph index](../../../../book/preamble/graphs/README-graphs.md) and read only the definitions/dependencies actually used before importing them. Student graph areas use blank axes and light grids; verify range and ticks privately without special markers at calculated answers. Structural connectors/tree branches/dependency arrows follow the [orthogonal-routing reference](../../math-summary-diagrams-home-practice/references/orthogonal-routing.md); essential mathematical geometry keeps its meaning.

## Build and inspect

Populate a temporary copy of both assets with coherent metadata, verified questions and reconciled numeric marks before testing the workflow. Leave meaningful editable placeholders in the assets themselves. A useful topic-portability check uses a non-probability assessment with a table, algebra/explanation and a blank graph; it must not need PMF/CDF structures.

```powershell
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory="C:/path/to/temp-build" exam.tex
# Repeat the same command at least once to resolve references.
```

Check logs for missing inputs, undefined references, multiply defined labels and overfull boxes. Render every page with Poppler and inspect header/logo/version, matrix numbers/allocations, question flow, page breaks, handwriting space, response coverage, table rules/blank cells, paired alignment and graph labels. Confirm identical paper/orientation/margins, no clipping/overlap, unintended blank pages or answer leakage. Verify scores against the private ledger and remove placeholders from the finished exam. Add/reflow sheets rather than silently dropping assessed outputs; report conflicts with requested page counts.

Keep temporary specimens, PDFs, renders and build artifacts outside maintained skill resources. The reusable sources are the maintained assets; do not leave a stale generated template PDF alongside them. When maintaining this skill, run the skill-creator `quick_validate.py` and check local Markdown links and LaTeX input/asset paths; this validator alone does not verify layout or mathematics.
