---
name: global-economics-exam
description: Author or adapt student-facing Global Economics exams in LaTeX, including focused learning evidence and cumulative or catch-up assessments across grades, terms, topics, and criteria.
---

# Global Economics Exam

Every structural connector, tree branch and dependency arrow shaft must use only horizontal/vertical segments with crisp 90-degree bends. Read [orthogonal routing](../math-summary-diagrams-home-practice/references/orthogonal-routing.md) when creating or adapting these lines; it covers ports, corridors, crossings and conflicts with essential mathematical geometry. Preserve source and assessment boundaries.

1. Establish the grade, term, assessment designation and title, applicable teacher and school year, visible version ID (using the rules below), learning objective, and assessed criterion IDs and descriptions before authoring. Determine whether students answer on the sheet or on separate paper. Ask for missing grading or submission details when they affect the instructions.
2. Write self-contained questions with the givens, units, assumptions, and directions students need to calculate, construct, or justify their answers. Place each table or figure beside the task it supports. Solve each question privately to verify that the data are consistent and the requested result is well-defined. Check feasible domains, boundary cases, and ties where relevant. Keep solutions out of the student copy.
3. Assign points to each question by criterion. Mark separately scored tasks individually and roll their points up into the question heading. Build the score matrix from the final question list, including only assessed criteria. Reconcile every matrix entry and criterion total with the headings and scored tasks.
4. Adapt the [LaTeX scaffold](assets/template_exam.tex) using the [LaTeX and build guide](references/template_exam.md). Begin with the full-width institutional header, including the version ID in the required position below, and learning objective with the actual criteria. Apply the same header requirement when adapting an existing exam. Include student identification when needed. Start the two-column body with **Criteria assessment**, then the score matrix and numbered questions. State what students must show and include only the supplied grading and submission policies. For any passing threshold, specify whether it uses points from this exam or cumulative points.
5. Include minimal response guides only when requested or when students must answer on the exam; otherwise identify the separate answer paper. Follow the [response-guide rules](references/response_guides.md) for blank structures without mathematical assistance, identifiable scored subparts, handwriting space, matching page geometry, and any requested response-page count. Build and inspect the PDF for the header and logo, the correct version ID as the third centered bold line below term and school year in the right-hand header cell, continuous numbering, readable tables and figures, sensible column breaks, and sufficient workspace. Verify the final PDF's scores against the prompts and remove any remaining placeholders.

Use restrained grayscale structural styling and a clear heading hierarchy, adapting only neutral headings and guided response boxes from [global-economics-classroom-activity](../global-economics-classroom-activity/SKILL.md). Response boxes use `fill=black!1`, `draw=black!25`, `line width=.3pt`, and `rounded corners=2mm`; keep prompts outside empty boxes. No semantic color coding, mathematical highlights, or highlight legends. Use the scaffold's local helpers and build guide; do not import activity section counts, worked examples, practice-exercise rules, or teaching scaffolds into an exam.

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
