# Exam Solution LaTeX, API and Build Guide

## Loading and ownership

Copy/adapt the [scaffold](../assets/template_exam_solution.tex) into the intended book directory. Its optional [probability content example](../assets/example_probability.tex) is a runnable model; replace it with the actual question content or omit it for other topics. [Reference inventory](reference_inventory.md) maps every reusable local element, shared dependency, configuration choice and exercise-only detail.

The shared [exam preamble](../../../../book/preamble/preamble_exams.tex) owns the article class, geometry, common math/table/graph packages, scoring/navigation and PDF links. Load it once. The support asset owns only local solution presentation; it imports the guarded existing highlight modules, uses the shared renderers, and loads `varwidth`/`needspace`. It does not load the preamble or a class, recreate navigation, or choose a grade/term palette.

From `book/<grade>/<term>/<ordinary-folder>/`, run TeX in that source directory:

```latex
\def\ExamRepositoryRoot{../../../../}
\makeatletter
\edef\input@path{{\ExamRepositoryRoot book/preamble/}}
\makeatother
\input{preamble_exams.tex}
\input{\ExamRepositoryRoot.agents/skills/global-economics-exam-solution/assets/exam_solution_support.tex}
\CoordinatedTermTwoPalette % Example only: choose the actual document palette.
% \GTenHighlightsfalse
\ExamSolutionSetup{variable=X,argument=x,units=USD}
```

This also works for the scaffold in its existing `assets/` directory. The preamble resets `\input@path`; its normal book-depth paths resolve its nested inputs. For another depth, adjust the relative root and, if needed, scope `TEXINPUTS` to the **relative** path from the source directory to `book/preamble/`, with the empty default component, e.g. `../../../preamble/;` on Windows. Restore the prior environment afterward. No machine-specific absolute paths or input from either reference key are needed. Source-specific images use paths relative to the source directory. `-output-directory` changes outputs, not the input working directory.

Load order: preamble, support, selected palette/toggle, `\ExamSolutionSetup`, document metadata/content, `\begin{document}`, title, `\ExamSolutionBody`. A load guard protects all definitions and patches; repeated support inputs do nothing. Repeated setup calls refresh configuration and graph colors without patching headings again. If changing palette/toggle after setup, call setup again (an empty argument suffices) before graph rendering.

## Public interface

All widths use the current local `\linewidth`. Arguments may contain ordinary TeX/highlight commands. Content arguments are long (paragraphs allowed). Dimensions include units (`pt`, `mm`, `cm`); fractions are dimensionless decimal multipliers, normally between 0 and 1.

| Interface | Arguments / behavior |
| --- | --- |
| `\ExamSolutionSetup{keys}` | Configuration described below; scoped by normal TeX groups. No metadata or grading policy is inferred. |
| `\ExamSolutionBody` | Sets configured body font (default `\small`, 10pt in shared 11pt article) and 3pt list top separation; call after title. Use `body font=\normalsize` when needed. |
| `\ExamTaskHeading[font]{title with \score{allocation}}` | Font defaults to `\large`; natural-width black text on black!5, no border, sharp corners. 3pt horizontal / 1pt vertical padding. Varwidth maximum is `\linewidth-6pt`, allowing wrapping; local score override adds `\enspace`, never shared `\hfill`. Creates a phantom hyperlink anchor; put a unique `\label` immediately afterward. `\normalsize` is useful for standalone summary labels. |
| `\RequiredResultBox{payload}` | Centered pale green required answer, default complete outer width `.70\linewidth`. Border .4pt, 2mm corners, 8pt horizontal / 6pt vertical inner padding, smallskip above/below, `nobreak=true`. mdframed subtracts padding and both rules from the outer width before the payload sees `\linewidth`. |
| `ProposedPartialCredit` environment `[mdframed options]` | Centered gray rubric, default complete outer width `.54\linewidth` (equivalent to .23 side margins), same border/padding/corners, bold **Partial credit** heading. Use `\ExamCreditTable{total}{rows}` for the wrapping table, or supply an existing proposed table body verbatim. Preserve official rubrics outside this proposed environment and identify their official status. Optional settings can widen or allow breaks. Proposed status must also be stated in policy/adjacent text; preserve official rubrics separately as official. |
| `\ExamCreditTable{total}{rows}` | Inner-width two-column tabularx: wrapping ragged-right descriptions and right-aligned points; booktabs header and separated bold Total row. Rows use `description & points\\`; supply the exact total and reconcile row values mathematically. It does not infer scoring or parse arbitrary TeX. |
| `\KeyVariable{contextual definition}{complete support}` | Headerless booktabs variable/units/support table at local width. Symbol, units and first-row label are configurable. Pass the support in math delimiters; units are a separate row, not members of a numeric support. Inside `ExamSolutionSummary`, the same arguments render as compact unframed definition/support/units prose. For non-probability work use a suitable label and domain. |
| `\KeyStep{number}{meaningful heading}` | Bold numbered reasoning opening, 4-baseline keep space. Derivation follows outside required payload. |
| `\ExamResultPair[left fraction]{left content}{right content}` | Default .44 left fraction, centered vertical alignment, gap 12pt. Left width = fraction times local linewidth minus half-gap; right = remainder minus gap. Each pair is atomic; size/split tall groups explicitly. Do not wrap the entire task in one pair. |
| `ExamSolutionSummary` environment | Local compact display/table spacing only: 2pt parskip, 4pt display skips, 2pt short-display skips, 5pt tabcolsep. Uses the compact prose form of `KeyVariable`. Does not shrink the font, change linewidth, suppress frames, or collect answers. Invoke payload macros directly. |
| `keyaxis`, `keyCombined`, `keyMass`, `keyStep`, `keyPhantom`, `keyIncluded`, `keyExcluded` styles and graph commands | Probability-specific API detailed in [probability guide](probability_solutions.md). |

Setup keys/defaults: `result fraction=.70`, `rubric fraction=.54`, `variable=X`, `argument=x`, `units=USD`, `variable label=Random variable`, `pmf symbol=p_X`, `cdf symbol=F_X`, `mass ink=blue!75!black`, `cdf ink=cyan!65!blue!80!black`, `body font=\small`, `pair gap=12pt`, `correspondence bow=3mm`. Symbols are math fragments without `$`; units and variable label are text. A local setup group can adapt one question without affecting the next. Empty units are allowed, but override the axis xlabel to omit empty parentheses for dimensionless variables.

`requiredResultBackground` (HTML F6FAF6) and `requiredResultBorder` (8FA995) are public xcolor names; use `\colorlet`/`\definecolor` after loading to customize. `keyMassColor`, `keyCDFColor`, `keyMassFill`, `keyGuideColor` are graph colors refreshed by setup; customize after setup or use the ink keys. Task and result/rubric colors are independent of instructional highlighting. Append frame options with `\mdfdefinestyle{ExamRequiredResult}{...}` or `ExamPartialCredit`; these apply after built-in options. Use `nobreak=false` for a result too tall to stay atomic. Do not globally alter unrelated mdframed styles.

Support defaults include .98 line spread, 2pt paragraph skip, arraystretch 1, 2em emergency stretch, compact centered Large bold title and compact large bold subsections. Ordinary document overrides remain possible. Title/author/date and `\hypersetup` stay document configuration. Scored questions retain shared numbering/TOC/bookmark behavior; the guarded local section alias only changes their visible ink to navigation color `links3`. Return arrows and contents colors remain shared.

## Authoring and navigation

Follow SKILL.md's front-matter order, task organization and scoring authoring order. Use `\sectionScored{title}{criterion scores}{label}` without a manual question number when automatic numbering matches. Format allocations as `D4-\sml{3}`, using actual criterion identifiers. Preserve nonsequential source IDs with explicit starred headings plus contents entries, rather than renumbering:

```latex
\section*{Question 7 --- Original title \score{D4-\sml{3}}}
\label{sec:q7}
\addcontentsline{toc}{section}{Question 7 --- Original title}
```

Shared starred sections create destinations. Use `\phantomsection\label{toc}` immediately before contents. Put task labels immediately after `\ExamTaskHeading`; use unique `sum:...` labels after summary headings. `\TaskHyperref{task-label}{text}` provides existing task link styling. `\secInicio[][question-label]` returns to contents and question; keep original-description links where applicable. `\QuestionsTasks` remains available for source multipart prompt lists with C-number identifiers; for arbitrary IDs use explicit linked task text as in the scaffold, not a parser that assumes every criterion begins with C.

Available points use ordinary adaptable tables. Include source question/criterion totals and task splits when supplied. Do not infer six questions, three tasks, two criteria or passing thresholds from the reference. Use paired tables only if both fit at readable size.

## Canonical results and direct summaries

Prefer plain named content macros, not an answer registry or arbitrary TeX parser:

```latex
\newcommand{\OrderAnswer}{The order is $q=8$ crates; transport is 25 EUR.}
% After suitable reasoning (or earlier for a definition):
\RequiredResultBox{\OrderAnswer}
% Later, under one summary question/task heading:
\OrderAnswer
```

Keep payloads complete and presentation-neutral: no result frames, labels, navigation, derivations, checks or rubrics. Tables, functions, graphs, definitions, exact results and interpretations belong in payloads when required. Exercise graph coordinates may be named content macros as well. Layout can change across the two presentations without changing data: call the same component macros with appropriate local pair ratios and plot heights/label budgets. Avoid duplicate headings and retain each definition with its outcome table. No global rebinding of `\RequiredResultBox` to identity is used: it can conceal accidentally copied non-answer material or retain narrow widths.

The summary takes full section width. Inside a detailed .70-width frame, content width is approximately `.70\linewidth - 16pt - .8pt`; in an unframed summary there is no frame deduction. Pair widths then subtract the column gap. PGFPlots axis dimensions can exclude labels (`scale only axis` in comparisons); leave separate room for tick/axis labels and legends. Measure complete plots as needed. Do not copy reference reservations or force reference pagination; use small opening keeps, split oversized groups or measured budgets for actual graphs.

## Build and inspect

Use the repository [complete verification workflow](../../update-latex-complete/references/verification-workflow.md). Build from the source directory into a fresh external temporary output directory, with a matching job basename. Use `latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=<temp> key.tex`, or enough pdfLaTeX passes to settle contents/links (usually three on a fresh key). Inspect final logs for errors, missing inputs/fonts, overfull boxes, duplicate destinations and rerun requests.

Review mathematics and totals separately from compilation. Render and inspect **every** final fixture page at readable resolution; check frames, long rubric wrapping, pairs, endpoints, navigation and footers. Use existing helpers under `update-latex-complete/scripts/` for rendering, pixel comparisons and PDF destination/aux checks. Inspect bookmark labels and actual destination placement as well as name resolution.

For support changes, protect reference source/PDF hashes before edits. Build a temporary reference copy replacing inline helpers with the support input; preserve all content/configuration. Compare the new PDF with the read-only reference for content, links and rendering, recording intentional differences. Build the runnable scaffold and a small non-probability variant with other metadata, units and criterion IDs. Test enabled and disabled highlights and grayscale; verify notation and graph data survive, and task/frame styling stays. Confirm summary calls contain no enclosing frames or derivations and reuse the canonical payloads. Keep all fixtures, logs, renders and PDFs outside skill/book delivery directories; confirm both reference pairs and unrelated files are unchanged.
