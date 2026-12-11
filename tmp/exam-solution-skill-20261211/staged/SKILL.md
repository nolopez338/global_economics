---
name: global-economics-exam-solution
description: Author or adapt standalone worked LaTeX solution keys for Global Economics exams across grades, terms, topics, and criteria, with original prompts, required answers, task rubrics, and a compact answer summary. Preserve official allocations and compile a matching PDF when requested.
---

# Global Economics Exam Solution

Read the [LaTeX/API and build guide](references/template_exam_solution.md) and adapt the runnable [scaffold](assets/template_exam_solution.tex). Load [exam_solution_support.tex](assets/exam_solution_support.tex); generated keys contain content and configuration, not copied helper implementations. For discrete distributions, also read the [probability guide](references/probability_solutions.md) and use the optional [content example](assets/example_probability.tex). The [inventory](references/reference_inventory.md) records the local/shared boundary and the migration from the older key.

## Source and structure

Use the governing exam/brief and official rubric. Read both TeX and PDF when available; establish the authority if they differ. Preserve original wording, data, figures, numbering, task identifiers, marks, policies and criterion IDs (including gaps). Flag ambiguities or inconsistent totals at the affected item; keep the prompt intact and state any solution assumption explicitly. Do not silently repair it in an annotated restatement.

Default full-key order:

1. Solutions title, linked contents and `toc` anchor.
2. Learning objective, assessment instructions, evaluated criteria.
3. Available-points overview: question/criterion totals and supplied task allocations.
4. Marking policy, distinguishing official allocations from proposed subdivisions and separate exam/cumulative thresholds when supplied.
5. Concise legend for the instructional highlight roles actually used.
6. One scored section per original question.
7. Compact **Summarized solutions**, unless the user explicitly omits it.

Keep original descriptions first. Where an annotated restatement helps (the reference calls it **Revised description**), distinguish it clearly and preserve semantic equivalence: no new givens, changed assumptions or resolved ambiguities. Preserve contents, question, task, original-description and return links where applicable.

## Detailed solution contract

- Use `\ExamTaskHeading` with the source identifier and allocation; put the original task instruction before its work. Prefer concise task titles over repeated "question and worked solution (proposed allocation)" headings.
- Complete and mathematically check **all** questions and subparts before creating any proposed partial-credit subdivisions. Check arithmetic, domains, units, supports, boundaries and interpretations. Use numbered, meaningful reasoning steps where helpful, rather than merely numbering equations.
- Put complete required answers in `\RequiredResultBox`. Keep derivations, explanatory checks and assessment commentary outside those payloads. Place result boxes where appropriate to each task: a definition may precede reasoning, while a derived distribution or interpretation may follow it. There is no universal all-answers-first rule.
- Define each required answer group once as a plain document content macro. Invoke it inside the detailed result box and directly in the summary. Keep labels, frames, rubrics, derivations and navigation outside content macros. Adapt layout to local `\linewidth` so the same content can use the full summary width.
- After every worked solution is complete and checked, derive proposed rubric rows from its actual assessable work and criteria. Insert each rubric after the corresponding completed task and before return navigation. Use the gray `ProposedPartialCredit` frame and inner-width wrapping table from the scaffold, with an exact separated Total row.
- Preserve official rubrics and totals as official. Make new subdivisions' proposed status explicit in marking policy or adjacent text even if the visual heading is only **Partial credit**. Do not award the same work twice, impose extra requirements or treat explicitly unscored checks as assessed conditions. Preserve source exclusions; the reference's normalization exceptions are exam-specific.
- Reconcile rows, subparts, tasks, questions, criteria and the overall total. Accept valid alternative methods and apply the governing follow-through policy. Flag source discrepancies rather than changing official allocations to balance them.

## Summary, highlights and layout

Render only the canonical required-answer payloads, directly and without enclosing frames, borders or backgrounds. Retain instructional highlights, question headings, useful task labels, unique summary anchors and navigation. Exclude worked calculations, derivations, explanatory checks, rubrics and repeated material outside required answers. Preserve definitions, units, supports, every distinct outcome/composition, exact probabilities and monetary values, tables, functions, graphs and interpretations. Keep definitions with their outcome tables; avoid duplicate headings. The [probability guide](references/probability_solutions.md) specifies the five logical answer groups for PMF/CDF tasks; use topic-appropriate equivalent groups elsewhere.

Use existing semantic roles and toggle infrastructure, with a palette selected for the actual document. Distinguish quantities, outcomes, conditions, probabilities, cumulative probabilities and unknown parameters; highlight function arguments separately from names/parentheses. Disabled highlights must preserve complete notation, content, and graph data. Neutral task labels and result/rubric frame appearance stay independent of that toggle.

Use local `\linewidth`, subtracting padding, rules, labels and column gaps. Framed and unframed budgets differ. Keep ordinary readable type; reflow or split coherent groups before shrinking. Avoid whole-content scaling, tiny fonts, negative-spacing fixes, excessive reservations and unnecessary forced page breaks. Keep question/task openings with their first answer group and graphs/labels clear of footers. Exact reference dimensions/page counts/page breaks are defaults or examples, not universal constraints.

Structural diagrams, tree branches and dependency connectors use crisp orthogonal routing; consult [routing mechanics](../math-summary-diagrams-home-practice/references/orthogonal-routing.md) when needed. **Narrow mathematical-visualization exception:** the reference's curved PMF--CDF midpoint correspondence arrows are allowed, including the first support point, with matching explanatory text. Do not apply that exception to structural connectors or distort mathematical graphs to satisfy routing rules.

## Verification and delivery

For a requested PDF, use the repository's [complete LaTeX workflow](../update-latex-complete/references/verification-workflow.md): isolated builds, enough passes for stable references, log review, mathematical/content checks, PDF destinations/bookmarks/links, every-page rendered inspection, and enabled/disabled highlight variants when applicable. Keep fixtures, PDFs, renders, logs and build artifacts outside delivery directories. The guide gives reproducible commands and the support-asset checks.

Deliver the editable key and requested matching PDF. Report source ambiguities, proposed scoring status, checks performed and any remaining limits. Do not rebuild supplied read-only references in place or change shared preambles/highlight infrastructure merely to style a solution key.
