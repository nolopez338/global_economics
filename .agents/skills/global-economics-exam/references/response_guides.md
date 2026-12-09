# Student response sheets and answer modes

Use the [exam scaffold](../assets/template_exam.tex) with its includable [response-page component](../assets/template_exam_responses.tex). The component supplies actual tables, boxes and a graph area; helpers alone are insufficient. The [build guide](template_exam.md) explains dependencies and question labels. The [reference exam's complete response section](../../../../book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_1_1.tex) supplies the visual arrangement, not response assistance or a mandatory page count.

## Select the answer mode

| Requested arrangement | Scaffold settings | Content action |
| --- | --- | --- |
| Dedicated response sheets (new scaffold default) | `\ExamDedicatedResponsestrue`, `\ExamIntegratedResponsesfalse` | Adapt the included component to cover the final task ledger. |
| Separate answer paper | Both flags false | Identify that paper in the conditional answer-location text; omit appended sheets. |
| Integrated spaces | `\ExamDedicatedResponsesfalse`, `\ExamIntegratedResponsestrue` | Adapt the demonstrated spaces beside each task, using tables/graphs where needed; omit appended sheets. |

Set the flags at their existing assignments before the mode-conflict check. Do not enable both. Respect an explicitly selected mode when adapting an existing assessment. Switching flags is not a substitute for verifying that actual spaces suit the work. The default response component begins a new page after the question body; integrated spaces remain beside their task prompts.

## Coverage without assistance

Map every required output to a response location using the private scoring ledger, including calculations, explanations, interpretations, tables and graphs. Keep separately scored parts identifiable with the same question number and task/subtask IDs as the questions and matrix. `\ExamResponseQuestion{question-label}{content}` uses the automatic question number; never type response question numbers manually. When a question continues on another sheet, repeat its referenced number and identify the remaining tasks/continuation.

Response headings may name required outputs. Do not supply formulas, worked steps, partially completed solutions, procedural hints, derived classifications, calculated support values, probabilities, completed entries or plotted answers. Table body cells remain empty, including row labels. Determine sufficient row counts privately, without naming the derived classes/results. If a fixed row count would reveal an assessed result, provide spare rows or a generic workspace. Keep prompts outside empty boxes; do not repeat General tasks on response sheets.

Required-output names such as “Calculation and interpretation” are suitable; a normalization formula or an instruction explaining how to obtain the answer is not. Do not copy the reference's procedural text or topic-specific normalization/count/bonus/cap column breakdown merely because its frames are reused.

## Tables, writing spaces and graph areas

All helper definitions live once in the exam scaffold; the response component contains body content only. No repeated preamble, document environment or conflicting macro definitions.

- `\ExamResponseBox[height]{width}` supplies an empty area with `fill=black!1`, `draw=black!25`, `line width=.3pt`, `rounded corners=2mm`. Width/height are minimum dimensions. Use `\dimexpr\linewidth-1pt\relax` for border clearance; label the output before the box. Size from the real handwritten work, including fractions, diagrams, algebra and prose.
- `\ExamResponseTable{columns}{headers}{blank rows}` uses local-width `tabularx`, pale vertical dividers and exactly three horizontal rules: top, beneath the header and bottom. Use a specification such as `|X|X|` (wrapping ragged columns are often better). Do not add dense horizontal lines between writing rows. The helper supplies the three rules; do not duplicate them in the arguments.
- `\ExamBlankRows{row count}{writing height}{empty cell separators}` repeats blank rows. For two columns use `&`, for three use `&&`. The positive strut preserves space without ruling every row. Adjust count, headings, column widths and height to the task rather than inheriting the demonstration values.

```latex
\ExamTaskHeading{(a) Comparison table}
\ExamResponseTable{|>{\raggedright\arraybackslash}X|>{\raggedright\arraybackslash}X|}
  {\textbf{[Required output]} & \textbf{[Required explanation]}}
  {\ExamBlankRows{4}{12mm}{&}}
\ExamTaskHeading{(b) Interpretation}
\ExamResponseBox[35mm]{\dimexpr\linewidth-1pt\relax}
```

This example defines no compulsory topic or row count. Optional topic-specific outcome-mapping, PMF or CDF tables can use the same helper with output headers such as “Outcome”, “Probability”, “Value”, or “Interval” and “Cumulative probability” only when those outputs are assessed. Keep all entries blank; no derived values, classifications, formulas or completed tails. Other topics replace those headers entirely.

`\ExamBlankGraph` demonstrates blank axes and a light grid, not a probability-specific plot. Adapt numerical ranges, regular tick spacing, axis names/units and physical size to the actual assessment, or omit it if no graph is assessed. Keep equal numerical increments equally spaced. No `\addplot`, data coordinates, special ticks at derived values, answer nodes, marked solutions or drawn curves. The plotting rectangle must be large enough for handwriting and its labels readable at print size; use a full-width block when paired space is insufficient. Structural connectors obey the skill's orthogonal-routing requirement; mathematical graphs retain their essential geometry.

## Page layout and paired blocks

`\ExamResponseSheet` clears the page, advances a separate response-sheet counter and prints a centered neutral title “Response sheet n of N”. `\label{responses:lastsheet}` after the final sheet supplies N after two compilations. Add as many sheet calls as the work requires; do not replace the final label with a hard-coded total. Printed document page numbers continue normally and are distinct from response-sheet numbers.

`\ExamResponseQuestion{label}{content}` is a pale neutral question frame. `\ExamTaskHeading` and `\ExamSubtaskHeading` preserve task/subtask hierarchy. Use `\ExamResponsePair{left content}{right content}` for top-aligned blocks: its minipages begin with `\vspace{0pt}` and have a positive central gap. Start later corresponding blocks in a new paired row so unequal content does not stagger them. A full-width question frame is equally valid.

Frames and paired minipages are indivisible. Measure whether a complete pair fits before using it. For long work, split into separately identified task blocks, add sheet calls or use full-width blocks instead of packing an oversized question into one frame. Keep each heading with its table/box/graph; reserve the actual opening height with `\Needspace` when flowing blocks rather than pairing them.

Inherit the question pages' paper size, orientation and margins; do not introduce response-only geometry to gain space. Respect any explicit response-page count. Compact through concise labels, sensible widths and shared instructions while retaining adequate handwriting space, legible type and useful graph dimensions. Avoid excessive shrinking, scaled tables, negative spacing and tiny graphs. If the requested count cannot fit all assessed outputs legibly, report that conflict with the specific space needs rather than omitting outputs. The reference's two sheets and the scaffold's one demonstration sheet are representative layouts, not limits.

## Verify before delivery

Compare every output and scored subpart in the final ledger against its space; inspect every rendered response page. Check automatic question numbers, task/subtask IDs, sheet totals, empty cells/boxes, top/header/bottom rules and vertical dividers, writing heights, graph ranges/ticks/labels, paired alignment and sensible page breaks. Confirm matching geometry, requested sheet count, no unintended blank pages, clipping, overlap or answer leakage. Reconcile matrix/task/heading/criterion marks and complete the build guide's mathematical and compilation checks.
