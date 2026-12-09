---
name: global-economics-exam
description: Author or adapt student-facing Global Economics exams in LaTeX, including focused learning evidence and cumulative or catch-up assessments across grades, terms, topics, and criteria.
---

# Global Economics Exam

Every structural connector, tree branch and dependency arrow shaft must use only horizontal/vertical segments with crisp 90-degree bends. Read [orthogonal routing](../math-summary-diagrams-home-practice/references/orthogonal-routing.md) when creating or adapting these lines; it covers ports, corridors, crossings and conflicts with essential mathematical geometry. Preserve source and assessment boundaries.

1. Establish the grade, term, assessment designation and title, applicable teacher and school year, visible version ID (using the rules below), learning objective, and assessed criterion IDs and descriptions before authoring. Default new scaffold-based exams to dedicated response sheets; preserve an explicit choice of separate answer paper or integrated answer spaces. Ask for missing grading or submission details only when they affect the instructions.
2. Write self-contained questions with the givens, units, assumptions, and directions students need to calculate, construct, or justify their answers. Place each table or figure beside the task it supports. Solve each question privately to verify that the data are consistent and the requested result is well-defined. Check feasible domains, boundary cases, and ties where relevant. Keep solutions out of the student copy.
3. Assign marks to individually identified scored tasks/subtasks and roll them up by criterion in each question heading. Build one detailed **Available points** matrix with automatically referenced question numbers, grouped criterion columns, task/subtask columns, allocation cells, dashes for non-applicable cells, and criterion totals. Reconcile the matrix, task marks, heading totals and criterion totals. Read the build guide for readable width/height fallbacks that preserve task-level allocations.
4. Adapt the [exam scaffold](assets/template_exam.tex) and [response-sheet component](assets/template_exam_responses.tex) using the [LaTeX and build guide](references/template_exam.md). The default order is full-width three-cell institutional header, learning objective and criteria, student identification, then an unbalanced two-column body: **Criteria assessment**, **Available points**, conditional **General tasks**, and continuously numbered contextual questions. Keep short questions together when they fit; let long ones break between tasks. Include General tasks only when they remove repetition; specify their question/criterion scope and retain unambiguous scored task identifiers in each question. Questions must remain self-contained. Include only supplied assessment policies; for a passing threshold, identify whether it uses this exam's points or cumulative points.
5. Follow the [response-sheet guide](references/response_guides.md) to provide blank tables, handwriting boxes and any required graph areas for every assessed output. Start dedicated sheets after the question body on a new page, using question-label references and matching task identifiers. Preserve paper size, orientation and margins. Size spaces from the actual work and respect an explicitly requested page count; report a conflict if legible coverage cannot fit. The reference's two-sheet count is an example, not a limit.
6. Compile at least twice to resolve references and inspect every rendered page. Verify header/logo/version placement, continuous numbering and matrix references, score reconciliation, column flow, response coverage, table rules and blank cells, handwriting space, paired alignment, graphs without answer leakage, matching geometry, and absence of clipping, overlap, unintended blank pages or unresolved references. Remove placeholders from finished exams; retain editable placeholders in reusable assets.

Use restrained grayscale structural styling and a clear heading hierarchy, adapting only neutral headings and guided response boxes from [global-economics-classroom-activity](../global-economics-classroom-activity/SKILL.md). Response boxes use `fill=black!1`, `draw=black!25`, `line width=.3pt`, and `rounded corners=2mm`; keep prompts outside empty boxes. No semantic color coding, mathematical highlights, or highlight legends. Use the scaffold's local helpers and build guide; do not import activity section counts, worked examples, practice-exercise rules, or teaching scaffolds into an exam.

The [structural reference](../../../book/grade10/term_2/4-learning_evidences/G10_T2_L1_C1C2_exam_1_1.tex) supplies organization and grayscale layout, including its complete response section. Preserve it. Its topic, grade, term, question count, allocations, teacher/year, units, policies and legacy edition label are not defaults. Response tables use vertical dividers plus horizontal rules at the top, below the header and at the bottom, without ruling every writing row. Response areas may name required outputs but must not supply formulas, worked steps, partial solutions, derived classifications, calculated values, completed entries or plotted answers.

## Version metadata and header

Use one uppercase `V` followed by positive integer components separated by periods: `V1`, `V2`, `V1.1`, `V1.2`, `V1.7`. Do not display `VERSION 1.2`, underscores, lowercase `v`, or duplicate prefixes. Treat components as identifiers, not decimal numbers: `V1.10` follows `V1.9`.

Respect an explicitly supplied version ID. Otherwise infer it from the established assessment-family convention and filename when unambiguous: `exam_1.tex` → `V1`, `exam_2.tex` → `V2`, `exam_1_2.tex` → `V1.2`, and `exam_1_7.tex` → `V1.7`. Default a new standalone exam without established numbering to `V1`. Check the family's existing IDs to avoid duplicates; resolve a genuine numbering ambiguity with a focused question. Visible IDs and filename allocation are separate: preserve existing naming conventions and collision checks, and do not rename existing files merely to introduce this display standard.

Place the ID as the third centered, bold line in the right-hand institutional-header cell, immediately below term and school year:

```latex
\CellCenter{\textbf{[Term]}\par\textbf{[School year]}\par\textbf{[Version ID]}}
% Example:
\CellCenter{\textbf{TERM 2}\par\textbf{2026--2027}\par\textbf{V1.2}}
```

Retain the existing header widths, typography, and layout conventions. If an inherited shared header macro cannot accept a version, prefer a local header adaptation as described in the build guide; change a shared definition only when necessary and after checking its consumers.
