# Repository Map

Complete eligible filesystem inventory of this checkout: **258 directories**
and **1320 files**, relative to the repository root. Directory names end in
`/`; eligible hidden paths and directories with no eligible children are included.
Inline descriptions are limited to purposes supported by reviewed entry points,
local documentation, or the file itself.

## Inventory boundaries

- Apply Git's hierarchical ignore rules, including repository and global exclusions.
- Exclude version-control internals, dependency directories (`node_modules/`,
  `vendor/`, virtual environments), caches, and conventional build directories
  (`build/`, `dist/`, `coverage/`, `.next/`, `.nuxt/`, `.output/`, `.turbo/`).
- Exclude `.build/`, Manim `.render_review/`, and the notation-poster
  `book/fundamentals/tmp/b2-spacing-20261207/baseline-build/` output directory.
- Exclude compiled PDFs with a same-directory, same-stem `.tex` source, plus
  LaTeX navigation outputs (`*.nav`, `*.snm`). Git already excludes common LaTeX
  auxiliary files. PDFs without that source pairing remain listed because their
  generated status is not established; supplied/reference PDFs are retained.
- Exclude the four generated runtime datasets documented in
  `teacher/authoring/README.md`: `schedule-data.js`, `materials-data.js`,
  `schedule-data-base.js`, and `materials-data-base.js` under
  `teacher/assets/js/databases/`. Their authoritative sources remain listed.
- Exclude generated `Extracted/` CSV/manifest outputs in the three dated results
  folders (`2026-09-29_Results`, `2026-11-05 Results`, `2026-11-10 Results`).
  Retain their original workbooks, documentation, and application sources.
- Do not follow symbolic links, junctions, or Windows reparse points. Exclusions
  affect this inventory only; no repository files were removed.

This **display inventory differs from the helper's source-review inventory**.
`README.md` and `.readme-state.json` are excluded from source-change detection but
are displayed here, together with this map. Generated schedule datasets and
extracted results are omitted from display; the helper may still track them as
source candidates. Its saved exclusions and individual review/pending records
are in `.readme-state.json`. No default-directory inclusion override is needed:
meaningful document and data folders do not use the helper's excluded names.

The tree verifies structure, not a complete source-content audit. Source review
may remain pending even when all eligible paths are represented.

## Complete tree

```text
./
├── .agents/  # Repository-local authoring and maintenance skills
│   └── skills/  # Skill instructions, templates, references, and helpers
│       ├── clean_repo/
│       │   └── SKILL.md
│       ├── global-economics-classroom-activity/
│       │   ├── assets/
│       │   │   └── template_classroom_activity.tex
│       │   ├── references/
│       │   │   └── template_classroom_activity.md
│       │   └── SKILL.md
│       ├── global-economics-exam/
│       │   ├── assets/
│       │   │   └── template_exam.tex
│       │   ├── references/
│       │   │   ├── response_guides.md
│       │   │   └── template_exam.md
│       │   └── SKILL.md
│       ├── global-economics-exam-alternate/
│       │   └── SKILL.md
│       ├── global-economics-exam-solution/
│       │   ├── assets/
│       │   │   └── template_exam_solution.tex
│       │   ├── references/
│       │   │   └── template_exam_solution.md
│       │   └── SKILL.md
│       ├── global-economics-home-practice/
│       │   ├── assets/
│       │   │   └── template_home_practice.tex
│       │   ├── references/
│       │   │   └── template_home_practice.md
│       │   └── SKILL.md
│       ├── global-economics-readme/
│       │   ├── references/
│       │   │   └── workflow.md
│       │   ├── scripts/
│       │   │   ├── readme.py
│       │   │   └── test_readme.py
│       │   └── SKILL.md
│       ├── global-economics-slides/
│       │   ├── assets/
│       │   │   └── beamer_starter.tex
│       │   ├── references/
│       │   │   └── layout-and-build.md
│       │   └── SKILL.md
│       ├── global-economics-slides-warm-up/
│       │   └── SKILL.md
│       ├── global-economics-update-schedule-data/
│       │   ├── agents/
│       │   │   └── openai.yaml
│       │   ├── references/
│       │   │   └── data-flow.md
│       │   └── SKILL.md
│       ├── grade11-c10-practice-assessment/
│       │   └── SKILL.md
│       ├── manim-output-path/
│       │   ├── agents/
│       │   │   └── openai.yaml
│       │   └── SKILL.md
│       ├── manim-video-creator/
│       │   ├── references/
│       │   │   ├── typography-example.md
│       │   │   └── typography.md
│       │   └── SKILL.md
│       ├── math-alignment-layout/
│       │   ├── agents/
│       │   │   └── openai.yaml
│       │   ├── references/
│       │   │   ├── examples.md
│       │   │   ├── latex.md
│       │   │   └── native-formats.md
│       │   └── SKILL.md
│       ├── math-legend-highlight/
│       │   ├── agents/
│       │   │   └── openai.yaml
│       │   ├── references/
│       │   │   └── latex.md
│       │   └── SKILL.md
│       ├── math-practice-highlights/
│       │   └── SKILL.md
│       ├── math-summary-diagrams-home-practice/
│       │   ├── assets/
│       │   │   ├── diagram_validation_cases.tex
│       │   │   └── practice_procedure_diagrams.tex
│       │   ├── references/
│       │   │   ├── orthogonal-routing.md
│       │   │   ├── procedure_diagrams.md
│       │   │   └── validation.md
│       │   ├── scripts/
│       │   │   ├── inspect_connector_paths.py
│       │   │   └── validate_examples.py
│       │   └── SKILL.md
│       ├── math-summary-diagrams-slides/
│       │   ├── assets/
│       │   │   ├── beamer_process_maps.tex
│       │   │   └── diagram_validation_cases.tex
│       │   ├── references/
│       │   │   ├── process-maps.md
│       │   │   └── validation.md
│       │   ├── scripts/
│       │   │   └── validate_examples.py
│       │   └── SKILL.md
│       ├── seminar-second-learning-evidence/
│       │   └── SKILL.md
│       ├── seminar-work-summary-term1/
│       │   ├── agents/
│       │   │   └── openai.yaml
│       │   └── SKILL.md
│       ├── update-folder-readme/
│       │   ├── scripts/
│       │   │   ├── test_update_readme.py
│       │   │   └── update_readme.py
│       │   └── SKILL.md
│       ├── update-latex-complete/
│       │   ├── references/
│       │   │   └── verification-workflow.md
│       │   ├── scripts/
│       │   │   ├── assert_math_metrics.tex
│       │   │   ├── compare_pdf_rendering.py
│       │   │   ├── inspect_pdf_links.py
│       │   │   └── render_pdf_review.py
│       │   └── SKILL.md
│       ├── update-latex-fast/
│       │   └── SKILL.md
│       └── update-specific-highlights-summary/
│           ├── agents/
│           │   └── openai.yaml
│           └── SKILL.md
├── assets/  # Shared browser assets, data, interactive tools, and animation sources
│   ├── css/  # Shared styles and link-button component documentation
│   │   ├── base.css
│   │   ├── button-structure.css
│   │   ├── components.css
│   │   ├── components_extra_resources.css
│   │   ├── countdown_timer.css
│   │   ├── decision-tree.css
│   │   ├── distribution-graphs.css
│   │   ├── g10_payoff_intro.css
│   │   ├── g11_t2_c3_slides.css
│   │   ├── graphs.css
│   │   ├── link-buttons.css
│   │   ├── link-buttons.md
│   │   ├── mind_map.css
│   │   ├── mind_map_criteria.css
│   │   ├── mind_map_curriculum_outline.css
│   │   ├── mind_map_effect_concept_move.css
│   │   ├── mind_map_effect_highlights.css
│   │   ├── mind_map_payoff_visuals.css
│   │   ├── mind_map_pre_transitions.css
│   │   ├── mind_map_presentation.css
│   │   ├── mind_map_probability_visuals.css
│   │   ├── practice-selector.css
│   │   ├── pvc-design.css
│   │   ├── schedule.css
│   │   ├── term-materials.css
│   │   ├── theme.css
│   │   └── youtube-links.css
│   ├── data/
│   │   ├── heights/
│   │   │   ├── heights.csv
│   │   │   └── heights.tex
│   │   ├── survey_template/
│   │   │   ├── Global_Economics_Clean_Data_Mining_Template.xlsx
│   │   │   └── Global_Economics_Survey_Database.xlsx
│   │   ├── build_heights_report.py
│   │   ├── fit_heights.py
│   │   ├── README.md
│   │   ├── students.json
│   │   ├── students.README.md
│   │   ├── survey_clean_data.xlsx
│   │   ├── survey_clean_data_extended.xlsx
│   │   ├── survey_data.xlsx
│   │   ├── survey_data_extended.js
│   │   ├── survey_data_extended.xlsx
│   │   ├── survey_raw_data.xlsx
│   │   └── transcription_manifest.csv
│   ├── html/  # Reusable browser pages and practice data
│   │   ├── practice_data/
│   │   │   └── template_practice.js
│   │   ├── curriculum_outline.html
│   │   ├── decision_tree.html
│   │   ├── Gn_hyperlinks.js
│   │   ├── Gn_Tm.html
│   │   ├── mind_map.html
│   │   ├── mind_map_modules.md
│   │   ├── template_practice.html
│   │   └── template_practice_full.html
│   ├── interactive/  # Browser assessment templates and question-authoring tools
│   │   ├── shared/
│   │   │   └── interactive.css
│   │   ├── template/
│   │   │   ├── databases/
│   │   │   │   ├── image-questions-settings.js
│   │   │   │   └── multiple-choice-database.js
│   │   │   ├── src/
│   │   │   │   ├── settings.js
│   │   │   │   ├── template.css
│   │   │   │   └── template.js
│   │   │   └── template.html
│   │   ├── tools/
│   │   │   ├── image-questions.html
│   │   │   └── multiple_choice_questions.html
│   │   └── index.html  # Interactive template control page
│   ├── js/  # Shared browser scripts and focused tests
│   │   ├── tests/
│   │   │   ├── button-structure.browser.cjs
│   │   │   ├── link-buttons-colors.cjs
│   │   │   ├── link-buttons-context.browser.cjs
│   │   │   ├── link-buttons-coverage.py
│   │   │   ├── link-buttons.browser.cjs
│   │   │   ├── link-buttons.integration.cjs
│   │   │   ├── link-buttons.test.cjs
│   │   │   └── section-chevrons.browser.cjs
│   │   ├── button-structure.js
│   │   ├── collapsible.js
│   │   ├── countdown_timer.js
│   │   ├── g11_t2_c3_math.js
│   │   ├── g11_t2_c3_slides.js
│   │   ├── link-buttons.js
│   │   ├── math-render.js
│   │   ├── mind_map.js
│   │   ├── mind_map_criteria.js
│   │   ├── mind_map_effect_concept_move.js
│   │   ├── mind_map_effect_highlights.js
│   │   ├── mind_map_effects.js
│   │   ├── mind_map_graph_popouts.js
│   │   ├── mind_map_pre_transitions.js
│   │   ├── mind_map_presentation.js
│   │   ├── mind_map_solution_steps.js
│   │   ├── options-panel.js
│   │   ├── population-lesson-gate.js
│   │   ├── population-simulation.js
│   │   ├── practice-selector.js
│   │   ├── pvc-app.mjs
│   │   ├── pvc-bounds-overlay.mjs
│   │   ├── pvc-bounds-worker.mjs
│   │   ├── pvc-bounds.mjs
│   │   ├── pvc-geometry.mjs
│   │   ├── pvc-model.mjs
│   │   ├── pvc-pdf.mjs
│   │   ├── pvc-person.mjs
│   │   ├── pvc-placement.mjs
│   │   ├── pvc-rotation.mjs
│   │   ├── pvc-templates.mjs
│   │   ├── survey-simulation-core.js
│   │   └── term-hyperlinks.js
│   ├── manim/
│   │   ├── algebra/
│   │   │   ├── stage1_arithmetic_foundations/
│   │   │   │   ├── 00_preliminaries.py
│   │   │   │   ├── 01_numbers-arrows.py
│   │   │   │   ├── 02_ranges.py
│   │   │   │   ├── 03_adding_subtracting.py
│   │   │   │   ├── 04_signed_multiplication.py
│   │   │   │   ├── 05_absolute_value.py
│   │   │   │   ├── 06_real_number_properties.py
│   │   │   │   ├── 07_fractions_decimals.py
│   │   │   │   ├── 08_ratios_percentages.py
│   │   │   │   ├── 09_powers_roots.py
│   │   │   │   ├── 10_order_of_operations.py
│   │   │   │   ├── common.py
│   │   │   │   └── OUTPUTS.md
│   │   │   ├── stage2_algebraic_expressions/
│   │   │   │   ├── exoplanet_transit.py
│   │   │   │   └── restaurant_bill.py
│   │   │   ├── outline.md
│   │   │   ├── output_config.py
│   │   │   ├── stage1_arithmetic_foundations.md
│   │   │   ├── stage2_algebraic_expressions.md
│   │   │   ├── stage3_equations_and_inequalities.md
│   │   │   ├── stage4_linear_functions_and_systems.md
│   │   │   ├── stage5_polynomials_and_factoring.md
│   │   │   ├── stage6_quadratic_equations_and_functions.md
│   │   │   ├── stage7_rational_expressions_and_radicals.md
│   │   │   ├── stage8_exponential_and_logarithmic_functions.md
│   │   │   └── stage9_advanced_functions_and_mathematical_modeling.md
│   │   ├── logo_purple_transparent.png
│   │   └── output_paths.py  # Resolves declared animation output paths without importing Manim
│   └── svg/
│       ├── link-buttons/
│       │   ├── add.svg
│       │   ├── back.svg
│       │   ├── calendar.svg
│       │   ├── check.svg
│       │   ├── chevron-down.svg
│       │   ├── chevron-up.svg
│       │   ├── clock.svg
│       │   ├── close.svg
│       │   ├── collapse.svg
│       │   ├── copy.svg
│       │   ├── download.svg
│       │   ├── edit.svg
│       │   ├── excel.svg
│       │   ├── expand.svg
│       │   ├── external.svg
│       │   ├── forward.svg
│       │   ├── help.svg
│       │   ├── home.svg
│       │   ├── internal.svg
│       │   ├── move.svg
│       │   ├── pause.svg
│       │   ├── pdf.svg
│       │   ├── play.svg
│       │   ├── print.svg
│       │   ├── redo.svg
│       │   ├── remove.svg
│       │   ├── reset.svg
│       │   ├── save.svg
│       │   ├── search.svg
│       │   ├── select.svg
│       │   ├── settings.svg
│       │   ├── sort.svg
│       │   ├── stop.svg
│       │   ├── subtract.svg
│       │   ├── undo.svg
│       │   ├── upload.svg
│       │   ├── word.svg
│       │   ├── youtube.svg
│       │   ├── zoom-in.svg
│       │   └── zoom-out.svg
│       ├── icon_calendar.svg
│       ├── icon_global.svg
│       └── icon_students.svg
├── book/  # LaTeX teaching collection; local README labels it 2026–2027
│   ├── fundamentals/
│   │   ├── tmp/
│   │   │   └── b2-spacing-20261207/
│   │   ├── basic_algebra.tex
│   │   ├── binomial_combinations-counting-coverage.txt
│   │   ├── binomial_combinations.tex
│   │   ├── G10_T1_survey.tex
│   │   ├── mathematics_notation_posters.tex
│   │   ├── mathematics_notation_posters2.tex
│   │   ├── mathematics_notation_posters2_content_audit.md
│   │   ├── normal-table.tex
│   │   ├── permutations1-introduction-slides.tex
│   │   ├── permutations1.tex
│   │   ├── practice_procedure_diagrams.tex
│   │   └── probability_challenge.tex
│   ├── grade10/
│   │   ├── fundamentals/
│   │   │   ├── algebra-practice.tex
│   │   │   ├── mathematics_notation_poster.pdf
│   │   │   ├── notation-with-excercises.tex
│   │   │   └── notation.tex
│   │   ├── term_1/
│   │   │   ├── 1-practice_activities/
│   │   │   │   ├── compile_all_tex.bat
│   │   │   │   ├── G10_T1_L1_C1C2_practice_activity-alternate-descriptions.tex
│   │   │   │   ├── G10_T1_L1_C1C2_practice_activity.tex
│   │   │   │   ├── G10_T1_L1_C1C3_practice_activity-alternate-descriptions.tex
│   │   │   │   ├── G10_T1_L1_C1C3_practice_activity.tex
│   │   │   │   ├── G10_T1_L1_C1C3_practice_activity2newproposal.tex
│   │   │   │   ├── G10_T1_L1_C4_practice_activity.tex
│   │   │   │   ├── G10_T1_L2_C4C5_practice_activity3.tex
│   │   │   │   ├── G10_T1_L2_C5_practice_activity.tex
│   │   │   │   ├── G10_T1_L2_C6_practice_activity.tex
│   │   │   │   ├── G10_T1_L2_C7_practice_activity.tex
│   │   │   │   ├── G10_T1_L3_C10_practice_activity.tex
│   │   │   │   ├── G10_T1_L3_C8_practice_activity.tex
│   │   │   │   ├── G10_T1_L3_C9_practice_activity.tex
│   │   │   │   ├── G10_T1_practice_activities_summary.tex
│   │   │   │   ├── G10_T1_summary.pdf
│   │   │   │   ├── G10_T1_survey.pdf
│   │   │   │   └── README-G10T1PA.md
│   │   │   ├── 2-class_activities/
│   │   │   │   ├── old/
│   │   │   │   │   ├── G10_T1_L1_supplementary.tex
│   │   │   │   │   ├── G10_T1_L1_supplementary_hard_solution.tex
│   │   │   │   │   ├── G10_T1_L1_supplementary_solution.tex
│   │   │   │   │   ├── G10_T1_L1_V2_solution.tex
│   │   │   │   │   ├── G10_T1_L2_C6_activity_supplementary.tex
│   │   │   │   │   ├── G10_T1_L2_C6_activity_supplementary_solution.tex
│   │   │   │   │   ├── G10_T1_L2_MATERIAL.tex
│   │   │   │   │   ├── G10_T1_L2_reference_midterm.tex
│   │   │   │   │   └── G10_T1_L3_MATERIAL.tex
│   │   │   │   ├── compile_all_tex.bat
│   │   │   │   ├── G10_T1_C1C2C3C4_motivation-content.tex
│   │   │   │   ├── G10_T1_C1C2C3C4_motivation.tex
│   │   │   │   ├── G10_T1_L1_C1C2_classroom_activity.tex
│   │   │   │   ├── G10_T1_L1_C1C2_classroom_activityV2.tex
│   │   │   │   ├── G10_T1_L1_C1C3_classroom_activity.tex
│   │   │   │   ├── G10_T1_L1_C1C3_classroom_activityV2.tex
│   │   │   │   ├── G10_T1_L1_C4_classroom_activity.tex
│   │   │   │   ├── G10_T1_L1_C4_classroom_activityV2.tex
│   │   │   │   ├── G10_T1_L1_C5_classroom_activity.tex
│   │   │   │   ├── G10_T1_L1_C6C7_classroom_activity.tex
│   │   │   │   ├── G10_T1_L1_C6C7_classroom_activityV2.tex
│   │   │   │   ├── G10_T1_L3_C8_classroom_activity.tex
│   │   │   │   ├── G10_T1_L3_C9_classroom_activity.tex
│   │   │   │   └── README-G10T1CA.md
│   │   │   ├── 3-learning_evidences/
│   │   │   │   ├── compile_all_tex.bat
│   │   │   │   ├── G10_T1_C1C2C3C4C5C6C7_exam-V2.tex
│   │   │   │   ├── G10_T1_C1C2C3C4C5C6C7_exam-V3.tex
│   │   │   │   ├── G10_T1_C1C2C3C4C5C6C7_exam.tex
│   │   │   │   ├── G10_T1_C1C2C3C4C5C6C7_exam_solution-V2.tex
│   │   │   │   ├── G10_T1_C1C2C3C4C5C6C7_exam_solution.tex
│   │   │   │   ├── G10_T1_L1_C1C2C3C4_exam-V2.tex
│   │   │   │   ├── G10_T1_L1_C1C2C3C4_exam-V3.tex
│   │   │   │   ├── G10_T1_L1_C1C2C3C4_exam.tex
│   │   │   │   ├── G10_T1_L1_C1C2C3C4_exam_solution-V2.tex
│   │   │   │   ├── G10_T1_L1_C1C2C3C4_exam_solution-V3.tex
│   │   │   │   ├── G10_T1_L1_C1C2C3C4_exam_solution.tex
│   │   │   │   ├── G10_T1_L2_C5C6C7_exam-V2-1.tex
│   │   │   │   ├── G10_T1_L2_C5C6C7_exam-V2.tex
│   │   │   │   ├── G10_T1_L2_C5C6C7_exam.tex
│   │   │   │   ├── G10_T1_L2_C5C6C7_exam_solution-V2-1.tex
│   │   │   │   ├── G10_T1_L2_C5C6C7_exam_solution-V2.tex
│   │   │   │   ├── G10_T1_L2_C5C6C7_exam_solution.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam-V2.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam-V2A.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam-V2B.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam-V2C.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam-V2D.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam-V2E.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam_solution-V2.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam_solution-V2A.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam_solution-V2B.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam_solution-V2C.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam_solution-V2D.tex
│   │   │   │   ├── G10_T1_L3_C8C9C10_exam_solution-V2E.tex
│   │   │   │   └── G10_T1_L3_C8C9C10_exam_solution.tex
│   │   │   ├── 4-catch_ups/
│   │   │   │   ├── G10_T1_C1_catchUp.tex
│   │   │   │   ├── G10_T1_C1_catchUp_soution.tex
│   │   │   │   ├── G10_T1_C2_catchUp.tex
│   │   │   │   ├── G10_T1_C2_catchUp_soution.tex
│   │   │   │   ├── G10_T1_C3_catchUp.tex
│   │   │   │   ├── G10_T1_C3_catchUp_soution.tex
│   │   │   │   ├── G10_T1_C4_catchUp.tex
│   │   │   │   ├── G10_T1_C4_catchUp_soution.tex
│   │   │   │   ├── G10_T1_C5_catchUp.tex
│   │   │   │   ├── G10_T1_C5_catchUp_solution.tex
│   │   │   │   ├── G10_T1_C6_catchUp.tex
│   │   │   │   ├── G10_T1_C6_catchUp_soution.tex
│   │   │   │   ├── G10_T1_C7_catchUp.tex
│   │   │   │   └── G10_T1_C7_catchUp_solution.tex
│   │   │   ├── 5-extra_material/
│   │   │   │   ├── G10_T1_html_outline.tex
│   │   │   │   ├── G10_T1_outline.tex
│   │   │   │   ├── G10_T1_survey.pdf
│   │   │   │   ├── PGF-02-R39_G10_Global_T1_2026-2027-plain.tex
│   │   │   │   └── PGF-02-R39_G10_Global_T1_2026-2027.tex
│   │   │   ├── compile_all_tex.bat
│   │   │   └── README.md
│   │   ├── term_2/
│   │   │   ├── 1-practice_activities/
│   │   │   │   ├── c1_support/
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── c3_support/
│   │   │   │   │   ├── practice_procedure_diagrams.tex
│   │   │   │   │   └── symbolic_maps.tex
│   │   │   │   ├── c5_support/
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── G10_T2_L1_C1_diagrams_validation.md
│   │   │   │   ├── G10_T2_L1_C1_practice_activity.tex
│   │   │   │   ├── G10_T2_L1_C1_practice_activity_highlights_gaps.md
│   │   │   │   ├── G10_T2_L1_C1_procedure_diagrams.tex
│   │   │   │   ├── G10_T2_L1_C2_diagram_support.tex
│   │   │   │   ├── G10_T2_L1_C2_diagrams_validation.md
│   │   │   │   ├── G10_T2_L1_C2_practice_activity.tex
│   │   │   │   ├── G10_T2_L1_C2_practice_activity_highlights_gaps.md
│   │   │   │   ├── G10_T2_L1_C2_practice_maps.tex
│   │   │   │   ├── G10_T2_L1_C3_practice_activity.tex
│   │   │   │   ├── G10_T2_L1_C3_practice_activity_highlights_gaps.md
│   │   │   │   ├── G10_T2_L1_C3_procedure_diagrams_validation.md
│   │   │   │   ├── G10_T2_L1_C4_diagrams_validation.md
│   │   │   │   ├── G10_T2_L1_C4_practice_activity.tex
│   │   │   │   ├── G10_T2_L1_C4_practice_maps.tex
│   │   │   │   ├── G10_T2_L1_C4_procedure_diagrams.tex
│   │   │   │   ├── G10_T2_L2_C5_practice_activity.tex
│   │   │   │   ├── G10_T2_L2_C5_procedure_diagrams.tex
│   │   │   │   ├── G10_T2_L2_C6_practice_activity.tex
│   │   │   │   ├── G10_T2_L2_C7_practice_activity.tex
│   │   │   │   ├── G10_T2_L3_C8_practice_activity.tex
│   │   │   │   ├── G10_T2_L3_C9_practice_activity.tex
│   │   │   │   ├── practice_procedure_diagrams.tex
│   │   │   │   ├── practice_procedure_diagrams_v2.tex
│   │   │   │   └── README-G10T2PA.md
│   │   │   ├── 2-class_activities/
│   │   │   │   ├── tmp/
│   │   │   │   │   ├── c3-cdf-parallel/
│   │   │   │   │   ├── c3-distribution-columns/
│   │   │   │   │   ├── c3-pmf-linebreak/
│   │   │   │   │   └── c3-pmf-parallel/
│   │   │   │   ├── G10_T2_L1_C1_classroom_activity.tex
│   │   │   │   ├── G10_T2_L1_C2_classroom_activity.tex
│   │   │   │   ├── G10_T2_L1_C3_classroom_activity.tex
│   │   │   │   └── G10_T2_L1_C4_classroom_activity.tex
│   │   │   ├── 3-slides/
│   │   │   │   ├── G10_T2_L1_C1_slides.tex
│   │   │   │   ├── G10_T2_L1_C2_slides.tex
│   │   │   │   ├── G10_T2_L1_C3_slides-warm-up.tex
│   │   │   │   ├── G10_T2_L1_C3_slides.tex
│   │   │   │   ├── G10_T2_L1_C4_slides.tex
│   │   │   │   └── G10_T2_L1_C4_slides_basic_example.tex
│   │   │   ├── 4-learning_evidences/
│   │   │   │   ├── G10_T2_L1_C1C2_exam.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_1.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_2.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_3.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_4.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_5.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_6.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_1_7.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_1.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_2.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_3.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_4.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_5.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_6.tex
│   │   │   │   ├── G10_T2_L1_C1C2_exam_solution_1_7.tex
│   │   │   │   ├── G10_T2_L1_C1C2_versions_1_3_1_4_report.md
│   │   │   │   ├── G10_T2_L1_C1C2_versions_1_3_1_4_verification.json
│   │   │   │   ├── G10_T2_L1_C1C2_versions_1_5_1_7_report.md
│   │   │   │   └── G10_T2_L1_C1C2_versions_1_5_1_7_verification.json
│   │   │   └── 5-extra_material/
│   │   │       ├── G10_T2_html_outline.tex
│   │   │       └── G10_T2_outline.tex
│   │   ├── term_3/
│   │   │   ├── 1-practice_activities/
│   │   │   │   ├── archive/
│   │   │   │   │   ├── G10_T3_C0_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C1_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C1_practice_activity_context.pdf
│   │   │   │   │   ├── G10_T3_C1C2C3_practice_activity_context.tex
│   │   │   │   │   ├── G10_T3_C2_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C3_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C4_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C5_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C6_practice_activity.tex
│   │   │   │   │   ├── G10_T3_C7_practice_activity.tex
│   │   │   │   │   ├── G10_T3_Contexts.tex
│   │   │   │   │   ├── G10_T3_MATERIAL.tex
│   │   │   │   │   ├── G10_T3_MATERIAL_V2.tex
│   │   │   │   │   └── G10_T3_summary.tex
│   │   │   │   ├── G10_T3_L1_C1_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C2_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C3_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C4_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C5_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C6_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C7_practice_activity.tex
│   │   │   │   ├── G10_T3_L1_C8_practice_activity.tex
│   │   │   │   └── G10_T3_L1_C9_practice_activity.tex
│   │   │   ├── 2-learning_evidences/
│   │   │   │   ├── G10_T3_C1C7_midterm.tex
│   │   │   │   ├── G10_T3_C1C7_midterm_solution.tex
│   │   │   │   ├── G10_T3_C1C7_midterm_solutionV2.tex
│   │   │   │   ├── G10_T3_C1C7_midtermV2.tex
│   │   │   │   ├── G10_T3_L1_C1C2C3_exam.tex
│   │   │   │   ├── G10_T3_L1_C1C2C3_exam_solution.tex
│   │   │   │   ├── G10_T3_L1_C1C2C3_exam_solution_long.pdf
│   │   │   │   ├── G10_T3_L1_C4_exam.tex
│   │   │   │   ├── G10_T3_L1_C4_exam_solution.tex
│   │   │   │   ├── G10_T3_L1_C4_exam_solution_long.tex
│   │   │   │   ├── G10_T3_L1_C4_examV2.tex
│   │   │   │   ├── G10_T3_L1_C4_examV2_solution.tex
│   │   │   │   ├── G10_T3_L1_C5_exam_solution.tex
│   │   │   │   ├── G10_T3_L4_C8C9C10_activity.tex
│   │   │   │   ├── G10_T3_L4_C8C9C10_dataset_1.csv
│   │   │   │   ├── G10_T3_L4_C8C9C10_dataset_2.csv
│   │   │   │   └── G10_T3_L4_C8C9C10_dataset_3.csv
│   │   │   ├── 3-catch_ups/
│   │   │   │   ├── G10_T3_C5C6C7_activity.pdf
│   │   │   │   ├── G10_T3_C5C6C7_catch_up.tex
│   │   │   │   └── G10_T3_C5C6C7_catch_upsolutions.tex
│   │   │   ├── 4-extra_material/
│   │   │   │   └── normal-table.tex
│   │   │   └── compile_all_tex.bat
│   │   └── PGF-02-R39PLANEACION PERIODICA DE LA ENSENANZA - G10 - T2 - T38.docx
│   ├── grade11/
│   │   ├── term_1/
│   │   │   ├── 1-practice_activities/
│   │   │   │   ├── G11_C10_Task1_report.tex
│   │   │   │   ├── G11_T1_C10_practice_activity.tex
│   │   │   │   ├── G11_T1_C1_practice_activity.tex
│   │   │   │   ├── G11_T1_C2_practice_activity.tex
│   │   │   │   ├── G11_T1_C3_practice_activity.tex
│   │   │   │   ├── G11_T1_C3_practice_activity3.pdf
│   │   │   │   ├── G11_T1_C4_practice_activity.tex
│   │   │   │   ├── G11_T1_C4_practice_activity4-2.pdf
│   │   │   │   ├── G11_T1_C4_practice_activity4.pdf
│   │   │   │   ├── G11_T1_C5_practice_activity.tex
│   │   │   │   ├── G11_T1_C5_practice_activity5.pdf
│   │   │   │   ├── G11_T1_C6C7_practice_activity.tex
│   │   │   │   ├── G11_T1_C8_practice_activity.tex
│   │   │   │   ├── G11_T1_C9_practice_activity.tex
│   │   │   │   └── README-G11T1PA.md
│   │   │   ├── 2-class_activities/
│   │   │   │   ├── G11_T1_C1_classroom_activity_solved.tex
│   │   │   │   ├── G11_T1_C1_practice_activity1_print1.pdf
│   │   │   │   ├── G11_T1_C1_practice_activity1_print1_solved.pdf
│   │   │   │   ├── G11_T1_C2_classroom_activity_solved.tex
│   │   │   │   ├── G11_T1_C2_practice_activity2_print1_solved.pdf
│   │   │   │   ├── G11_T1_C3_classroom_activity2_solved.pdf
│   │   │   │   ├── G11_T1_C3_classroom_activity_solved.tex
│   │   │   │   ├── G11_T1_C3_classroom_activity_solved2.tex
│   │   │   │   ├── G11_T1_C4_classroom_activity_solved.tex
│   │   │   │   ├── G11_T1_C5_classroom_activity.tex
│   │   │   │   ├── G11_T1_C6_classroom_activity.tex
│   │   │   │   ├── G11_T1_C6C7_single_problem.tex
│   │   │   │   ├── G11_T1_C7_classroom_activity.tex
│   │   │   │   ├── G11_T1_C8_classroom_activity.tex
│   │   │   │   └── G11_T1_C9_classroom_activity.tex
│   │   │   ├── 3-learning_evidences/
│   │   │   │   ├── compile_all_tex.bat
│   │   │   │   ├── G11_T1_C1C2C3C4C5C6C7_exam.tex
│   │   │   │   ├── G11_T1_C1C2C3C4C5C6C7_exam_2.tex
│   │   │   │   ├── G11_T1_C1C2C3C4C5C6C7_exam_solution.tex
│   │   │   │   ├── G11_T1_C1C2C3C4C5C6C7_exam_solution_2.tex
│   │   │   │   ├── G11_T1_L1_C1C2C3C4_exam.tex
│   │   │   │   ├── G11_T1_L1_C1C2C3C4_exam_2.tex
│   │   │   │   ├── G11_T1_L1_C1C2C3C4_exam_solution.tex
│   │   │   │   ├── G11_T1_L1_C1C2C3C4_exam_solution_2.tex
│   │   │   │   ├── G11_T1_L2_C5C6C7_exam.tex
│   │   │   │   ├── G11_T1_L2_C5C6C7_exam_2.tex
│   │   │   │   ├── G11_T1_L2_C5C6C7_exam_solution.tex
│   │   │   │   ├── G11_T1_L2_C5C6C7_exam_solution_2.tex
│   │   │   │   ├── G11_T1_L3_C8C9C10_exam.tex
│   │   │   │   ├── G11_T1_L3_C8C9C10_exam_2.tex
│   │   │   │   ├── G11_T1_L3_C8C9C10_exam_3.tex
│   │   │   │   ├── G11_T1_L3_C8C9C10_exam_solution.tex
│   │   │   │   ├── G11_T1_L3_C8C9C10_exam_solution_2.tex
│   │   │   │   └── G11_T1_L3_C8C9C10_exam_solution_3.tex
│   │   │   ├── 4-catch_ups/
│   │   │   │   └── README-G11T1CU.md
│   │   │   ├── 5-extra_material/
│   │   │   │   ├── C10 Submissions/
│   │   │   │   │   ├── 11A-resultados_criterios.csv
│   │   │   │   │   ├── 11B-resultados_criterios.csv
│   │   │   │   │   ├── 11C-resultados_criterios.csv
│   │   │   │   │   ├── 11D-resultados_criterios.csv
│   │   │   │   │   ├── 11E-resultados_criterios.csv
│   │   │   │   │   ├── Global_Economic_C10___Valeria_Barrios__11A.pdf
│   │   │   │   │   └── results_visualizer.html
│   │   │   │   ├── G11_T1_html_outline.tex
│   │   │   │   ├── G11_T1_outline.tex
│   │   │   │   └── README-G11T1EM.md
│   │   │   ├── compile_all_tex.bat
│   │   │   ├── PGF-02-R39_G11_Global_T1_2026-2027-plain.tex
│   │   │   ├── PGF-02-R39_G11_Global_T1_2026-2027.tex
│   │   │   └── README.md
│   │   ├── term_2/
│   │   │   ├── 1-practice_activities/
│   │   │   │   ├── annex_support/
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── c1_support/
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── c2_support/
│   │   │   │   │   ├── C2_procedure_maps.tex
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── c5_support/
│   │   │   │   │   ├── C5_procedure_maps.tex
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── c8_support/
│   │   │   │   │   └── practice_procedure_diagrams.tex
│   │   │   │   ├── G11_T2_L1_C1_practice.tex
│   │   │   │   ├── G11_T2_L1_C1_practice_highlights_gaps.md
│   │   │   │   ├── G11_T2_L1_C1_procedure_diagrams.tex
│   │   │   │   ├── G11_T2_L1_C1_procedure_diagrams_validation.md
│   │   │   │   ├── G11_T2_L1_C2_practice.tex
│   │   │   │   ├── G11_T2_L1_C2_practice_highlights_gaps.md
│   │   │   │   ├── G11_T2_L1_C2_procedure_diagrams_validation.md
│   │   │   │   ├── G11_T2_L1_C3_practice.tex
│   │   │   │   ├── G11_T2_L1_C3_practice_highlights_gaps.md
│   │   │   │   ├── G11_T2_L1_C3_practice_maps.tex
│   │   │   │   ├── G11_T2_L1_C3_procedure_diagrams_validation.md
│   │   │   │   ├── G11_T2_L1_C4_decision_maps.tex
│   │   │   │   ├── G11_T2_L1_C4_practice.tex
│   │   │   │   ├── G11_T2_L1_C4_practice_annex.tex
│   │   │   │   ├── G11_T2_L1_C4_procedure_diagrams.tex
│   │   │   │   ├── G11_T2_L1_C4_procedure_diagrams_validation.md
│   │   │   │   ├── G11_T2_L2_C5_practice.tex
│   │   │   │   ├── G11_T2_L2_C6_practice.tex
│   │   │   │   ├── G11_T2_L2_C7_practice.tex
│   │   │   │   ├── G11_T2_L3_C10_practice.tex
│   │   │   │   ├── G11_T2_L3_C8_practice.tex
│   │   │   │   ├── G11_T2_L3_C9_practice.tex
│   │   │   │   ├── practice_procedure_diagrams.tex
│   │   │   │   └── README-B_G11_T2_PA.md
│   │   │   ├── 2-class_activities/
│   │   │   │   ├── tmp/
│   │   │   │   │   └── c3-compact-baseline/
│   │   │   │   ├── compile_all_tex.bat
│   │   │   │   ├── G11_T2_L1_C1_classroom_activity.tex
│   │   │   │   ├── G11_T2_L1_C2_classroom_activity.tex
│   │   │   │   ├── G11_T2_L1_C3_classroom_activity.tex
│   │   │   │   ├── G11_T2_L1_C4_classroom_activity.tex
│   │   │   │   └── README-B_G11_T2_CA.md
│   │   │   ├── 3-slides/
│   │   │   │   ├── G11_T2_L1_C1_slides.tex
│   │   │   │   ├── G11_T2_L1_C2_slides-warm-up.tex
│   │   │   │   ├── G11_T2_L1_C2_slides.tex
│   │   │   │   ├── G11_T2_L1_C3_slides-warm-up.tex
│   │   │   │   ├── G11_T2_L1_C3_slides.tex
│   │   │   │   ├── G11_T2_L1_C4_slides.tex
│   │   │   │   └── README-B_G11_T2_SL.md
│   │   │   ├── 4-learning_evidences/
│   │   │   │   ├── G11_T2_L1_C1C2_exam.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_2.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_3.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_3_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_4.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_4_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_5_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_6_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_2.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_3.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_3_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_4.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_4_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_5_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_6_1.tex
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_step_comparison_3_4.json
│   │   │   │   ├── G11_T2_L1_C1C2_exam_solution_step_comparison_5_1.json
│   │   │   │   ├── G11_T2_L1_C1C2_exam_verification_3_4.md
│   │   │   │   └── G11_T2_L1_C1C2_exam_verification_5_1.md
│   │   │   ├── 5-extra_material/
│   │   │   │   ├── G11_T2_html_outline.tex
│   │   │   │   └── G11_T2_outline.tex
│   │   │   ├── Archive/
│   │   │   │   ├── 2-learning_evidences/
│   │   │   │   │   ├── G11_T2_L1_exam.tex
│   │   │   │   │   ├── G11_T2_L1_exam_practice.tex
│   │   │   │   │   ├── G11_T2_L1_exam_practice_solution.tex
│   │   │   │   │   ├── G11_T2_L1_exam_solution.tex
│   │   │   │   │   ├── G11_T2_L2_C6_activity.tex
│   │   │   │   │   ├── G11_T2_L2_C6_activity_solution.tex
│   │   │   │   │   ├── G11_T2_L2_C7_activity.tex
│   │   │   │   │   ├── G11_T2_L2_C7_activity_solution.tex
│   │   │   │   │   ├── G11_T2_L2_midterm.tex
│   │   │   │   │   ├── G11_T2_L2_midterm_solution.tex
│   │   │   │   │   ├── G11_T2_L2_mock_midterm.tex
│   │   │   │   │   ├── G11_T2_L2_mock_midterm_hard.tex
│   │   │   │   │   ├── G11_T2_L2_mock_midterm_hard_solution.tex
│   │   │   │   │   ├── G11_T2_L2_mock_midterm_solution.tex
│   │   │   │   │   ├── G11_T2_L2_reference_midterm.tex
│   │   │   │   │   ├── G11_T2_L3_proyect.tex
│   │   │   │   │   ├── G11_T2_L3_proyect_Excel.tex
│   │   │   │   │   ├── G11_T2_L3_proyect_problems.tex
│   │   │   │   │   └── G11_T2_L3_proyect_problems_solutions.tex
│   │   │   │   ├── 3-catch_ups/
│   │   │   │   │   ├── G11_T2_C1_catchUp.tex
│   │   │   │   │   ├── G11_T2_C1_catchUp_solution.tex
│   │   │   │   │   ├── G11_T2_C2_catchUp.tex
│   │   │   │   │   ├── G11_T2_C2_catchUp_solution.tex
│   │   │   │   │   ├── G11_T2_C3_catchUp.tex
│   │   │   │   │   ├── G11_T2_C3_catchUp_solution.tex
│   │   │   │   │   ├── G11_T2_C4_catchUp.tex
│   │   │   │   │   ├── G11_T2_C4_catchUp_solution.tex
│   │   │   │   │   ├── G11_T2_C5_catchUp.tex
│   │   │   │   │   ├── G11_T2_C5_catchUp_solution.tex
│   │   │   │   │   ├── G11_T2_C6_catchUp.tex
│   │   │   │   │   ├── G11_T2_C6_catchUp_solution.tex
│   │   │   │   │   ├── G11_T2_C7_catchUp.tex
│   │   │   │   │   └── G11_T2_C7_catchUp_solution.tex
│   │   │   │   └── 4-extra_material/
│   │   │   │       ├── G11_T2_L1_supplementary.tex
│   │   │   │       ├── G11_T2_L1_supplementary_solution.tex
│   │   │   │       └── G11_T2_L3_MATERIAL.tex
│   │   │   ├── compile_all_tex.bat
│   │   │   ├── STRUCTURE.md
│   │   │   └── STRUCTURE.tex
│   │   ├── term_3/
│   │   │   ├── 1-practice_activities/
│   │   │   │   ├── archive/
│   │   │   │   │   ├── G11_T3_L1_C1C2C3_practice_activity.tex
│   │   │   │   │   ├── G11_T3_L1_C1C2C3_practice_activity1.tex
│   │   │   │   │   ├── G11_T3_L1_C1C2C3_practice_activity2.tex
│   │   │   │   │   ├── G11_T3_L1_C1C2C3_practice_activity3.tex
│   │   │   │   │   ├── G11_T3_L1_C4_practice_activity.pdf
│   │   │   │   │   ├── G11_T3_L1_C5_practice_activity.pdf
│   │   │   │   │   ├── G11_T3_L2_C4_practice_activity.tex
│   │   │   │   │   ├── G11_T3_L2_C5_practice_activity.tex
│   │   │   │   │   ├── G11_T3_L3_C6_practice_activity.tex
│   │   │   │   │   ├── G11_T3_L3_C7_practice_activity.tex
│   │   │   │   │   ├── G11_T3_MATERIAL.tex
│   │   │   │   │   └── G11_T3_summary.tex
│   │   │   │   ├── G11_T3_L1_C1_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C2_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C3_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C4_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C5_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C6_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C7_practice_activity.tex
│   │   │   │   ├── G11_T3_L1_C8_practice_activity.tex
│   │   │   │   └── G11_T3_L1_C9_practice_activity.tex
│   │   │   ├── 2-learning_evidences/
│   │   │   │   ├── G11_T3_C1C7_midterm.tex
│   │   │   │   ├── G11_T3_C1C7_midterm_solution.tex
│   │   │   │   ├── G11_T3_C1C7_midterm_solution_minimal.tex
│   │   │   │   ├── G11_T3_L1_C1C2C3_activity.pdf
│   │   │   │   ├── G11_T3_L1_C1C2C3_exam_solution.tex
│   │   │   │   ├── G11_T3_L1_C1C2C3_exam_student.tex
│   │   │   │   ├── G11_T3_L1_C4C5_exam_student.tex
│   │   │   │   ├── G11_T3_L1_C6C7_exam_solution.tex
│   │   │   │   ├── G11_T3_L2_C4C5_exam_solutions.tex
│   │   │   │   ├── G11_T3_L2_C4C5_exam_student.pdf
│   │   │   │   ├── G11_T3_L4_C10_dataset_1.csv
│   │   │   │   ├── G11_T3_L4_C10_dataset_2.csv
│   │   │   │   ├── G11_T3_L4_C10_dataset_3.csv
│   │   │   │   ├── G11_T3_L4_C8C9_activity.pdf
│   │   │   │   ├── G11_T3_L4_C8C9_example_mean_data.csv
│   │   │   │   ├── G11_T3_L4_C8C9_example_proportion_data.csv
│   │   │   │   ├── G11_T3_L4_C8C9C10_activity.tex
│   │   │   │   ├── G11_T3_L4_C8C9C10_dataset_1.csv
│   │   │   │   ├── G11_T3_L4_C8C9C10_dataset_2.csv
│   │   │   │   └── G11_T3_L4_C8C9C10_dataset_3.csv
│   │   │   ├── 3-exams/
│   │   │   │   ├── G11_T3_L2_exam_solutions.tex
│   │   │   │   └── suplementary_homework.tex
│   │   │   ├── compile_all_tex.bat
│   │   │   ├── STRUCTURE.md
│   │   │   └── STRUCTURE.tex
│   │   ├── PGF-02-R39PLANEACION PERIODICA DE LA ENSENANZA - G11 - T2 - T41.docx
│   │   └── PGF-02-R39PLANEACION PERIODICA DE LA ENSENANZA ELEVENTH GRADE FIRST TERM.md
│   ├── grade9/
│   │   └── G9_T3_C3_practice.tex
│   ├── olympiad/
│   │   ├── asbstract algebra/
│   │   │   └── dot_product_determinant_area_expanded.tex
│   │   ├── Cambridge/
│   │   │   ├── 2026-Cambridge-Checkpoint.tex
│   │   │   ├── 2026-Cambridge-IGCSE.tex
│   │   │   ├── 2026-Cambridge-Stage4-Paper1-Questions.tex
│   │   │   ├── 2026-Cambridge-Stage4-Paper1-Solutions.tex
│   │   │   ├── 2026-Cambridge-Stage4-Paper2-Questions.tex
│   │   │   ├── 2026-Cambridge-Stage4-Paper2-Solutions.tex
│   │   │   └── 2026-cambridge-stage4.xlsx
│   │   ├── diplomas/
│   │   │   ├── diploma_matematicas - basico.tex
│   │   │   ├── diploma_matematicas - final.tex
│   │   │   ├── diploma_matematicas - urraca.tex
│   │   │   └── diploma_matematicas.tex
│   │   ├── DUA/
│   │   │   ├── pasaporte_dua.tex
│   │   │   └── pasaporte_dua_filled.tex
│   │   ├── 2026-01-Olympiad_grades_8-9.tex
│   │   ├── All of Statistics in 1 Hour (ultimate study guide).txt
│   │   ├── borel.tex
│   │   ├── chainrule.tex
│   │   ├── Expected Value.tex
│   │   ├── Normal Sampling Theorem (Cochran's Theorem).tex
│   │   ├── pedagogia matematica.tex
│   │   ├── Probability Top 10 Must Knows (ultimate study guide).txt
│   │   ├── probability-escentials.tex
│   │   ├── statistics-escentials.tex
│   │   └── tstudent.tex
│   ├── preamble/  # Collection-local preambles, graphs, highlights, and images
│   │   ├── graphs/
│   │   │   ├── G10_T1_C7_graphs.tex
│   │   │   ├── G10_T2_bar_graphs.tex
│   │   │   ├── G11_C4.tex
│   │   │   ├── G11_C5_graphs.tex
│   │   │   ├── G11_C6C7_graphs.tex
│   │   │   ├── G11_Histograms.tex
│   │   │   ├── g11_tone_highlights.tex
│   │   │   ├── highlights.tex
│   │   │   ├── normal_distribution_graphs.tex
│   │   │   ├── probability_distribution_graphs.tex
│   │   │   ├── README-graphs.md
│   │   │   ├── specific_highlights.tex
│   │   │   ├── specific_highlights_unions.tex
│   │   │   ├── specific_highlights_view.pdf
│   │   │   ├── tone_highlight_colors.tex
│   │   │   ├── tone_specific_highlights.tex
│   │   │   └── uniform_linear_probability_distributions.tex
│   │   ├── highlights/
│   │   │   ├── tests/
│   │   │   │   ├── check_highlights.py
│   │   │   │   ├── detailed_table_layout.tex
│   │   │   │   └── public_interfaces.tex
│   │   │   ├── g11_tone_highlights.tex
│   │   │   ├── highlights.tex
│   │   │   ├── highlights_catalog.tex
│   │   │   ├── highlights_compat.tex
│   │   │   ├── highlights_compat_g10.tex
│   │   │   ├── highlights_compat_g11.tex
│   │   │   ├── highlights_compat_ttwo.tex
│   │   │   ├── highlights_g10_t1.tex
│   │   │   ├── highlights_g10_t2.tex
│   │   │   ├── highlights_g11_t1.tex
│   │   │   ├── highlights_g11_t2.tex
│   │   │   ├── highlights_palette.tex
│   │   │   ├── highlights_renderer.tex
│   │   │   ├── highlights_roles.tex
│   │   │   ├── highlights_tables.tex
│   │   │   ├── specific_highlights.tex
│   │   │   ├── specific_highlights_catalog.md
│   │   │   ├── specific_highlights_compat.md
│   │   │   ├── specific_highlights_editing.md
│   │   │   ├── specific_highlights_g10_t1.md
│   │   │   ├── specific_highlights_g10_t2.md
│   │   │   ├── specific_highlights_g11_t1.md
│   │   │   ├── specific_highlights_g11_t2.md
│   │   │   ├── specific_highlights_g11_tone_view.tex
│   │   │   ├── specific_highlights_index.md
│   │   │   ├── specific_highlights_palette.md
│   │   │   ├── specific_highlights_renderer.md
│   │   │   ├── specific_highlights_roles.md
│   │   │   ├── specific_highlights_tables.md
│   │   │   ├── specific_highlights_tone_view.tex
│   │   │   ├── specific_highlights_unions.tex
│   │   │   ├── specific_highlights_view.tex
│   │   │   ├── specific_highlights_viewers.md
│   │   │   ├── term_2_highlights_gaps_consolidated.md
│   │   │   ├── tone_highlight_colors.tex
│   │   │   └── tone_specific_highlights.tex
│   │   ├── imgs/
│   │   │   ├── cambridge.png
│   │   │   ├── icontec.png
│   │   │   └── ihs.png
│   │   ├── global_economics_cover.tex
│   │   ├── logo.png
│   │   ├── logo_wire.svg
│   │   ├── main.pdf
│   │   ├── preamble-unused.tex
│   │   ├── preamble.tex
│   │   ├── preamble_exam_layout.tex
│   │   ├── preamble_exams-unused.tex
│   │   ├── preamble_exams.tex
│   │   ├── preamble_G10_T1_C1C2C3.tex
│   │   ├── preamble_G10_T1_C2C3.tex
│   │   ├── README-B_preamble.md
│   │   ├── template_README.md
│   │   └── urraca.png
│   ├── seminars/
│   │   ├── term_1/
│   │   │   ├── english/
│   │   │   │   ├── C1-activity.tex
│   │   │   │   ├── C2-activity.tex
│   │   │   │   ├── C3C4-activity.tex
│   │   │   │   └── outline-eng.tex
│   │   │   ├── second_learning_evidence/
│   │   │   │   ├── C1-C10, Sebastian Lozano, Alejandro Camargo.pdf
│   │   │   │   ├── C3, Andrés Maldonado, Carlos López, Thomas Díaz.pdf
│   │   │   │   ├── C5,6,7,8,9,10. Nicolás Álvarez, Thomas Álvarez, Juan Felipe Ojeda..pdf
│   │   │   │   ├── C5.pdf
│   │   │   │   ├── c5c6c7c8.pdf
│   │   │   │   ├── C7..pdf
│   │   │   │   ├── C9.pdf
│   │   │   │   ├── Criterio_10.pdf
│   │   │   │   ├── Díaz, Maldonado & López C5 & C6.pdf
│   │   │   │   ├── Encuesta_SBLM (2).pdf
│   │   │   │   ├── López, Díaz & Maldonado C7 & C8.docx
│   │   │   │   ├── Lucio_IsaC_Criterio_5-10.pdf
│   │   │   │   ├── Maldonado, Lopez, Diaz C9 & C10 .docx
│   │   │   │   ├── pedro_y_tape.pdf
│   │   │   │   ├── Proyecto_C7-C8.pdf
│   │   │   │   ├── resultados_criterios.csv
│   │   │   │   ├── results_visualizer.html
│   │   │   │   ├── Segunda_evidencia_de_apredizaje__C6_C10_.pdf
│   │   │   │   ├── Seminarios (1).pdf
│   │   │   │   ├── Seminarios Tomás Rincón.pdf
│   │   │   │   ├── Seminarios_2026_2027 (2).pdf
│   │   │   │   ├── SeminariosMiguel_Ignacio_tex (3).pdf
│   │   │   │   ├── seminars_summary.tex
│   │   │   │   └── seminars_summary_table.tex
│   │   │   ├── C1-activity.tex
│   │   │   ├── C1-activity_solution.tex
│   │   │   ├── C2-activity.tex
│   │   │   ├── C2-activity_solution.tex
│   │   │   ├── C3C4-activity.tex
│   │   │   ├── C3C4-activity_solution.tex
│   │   │   ├── C3C4-activity_survey.tex
│   │   │   ├── C3C4-activity_surveyV1.tex
│   │   │   ├── C5C6-Activity.tex
│   │   │   ├── C5C6-activity_solution.tex
│   │   │   ├── C7C8-Activity.tex
│   │   │   ├── C7C8-activity_solution.tex
│   │   │   ├── C9C10-Activity.tex
│   │   │   ├── C9C10-Activity_solution.tex
│   │   │   └── outline.tex
│   │   ├── term_2/
│   │   │   ├── tmp/
│   │   │   │   └── checklist_feria2_review/
│   │   │   ├── C1C2-Activity.tex
│   │   │   ├── C3C4-Activity.tex
│   │   │   ├── C5C6-Activity.tex
│   │   │   ├── C7C8-Activity.tex
│   │   │   ├── C9C10-Activity.tex
│   │   │   ├── Checklist evaluativo feria.docx
│   │   │   ├── checklist_evaluativo_feria.tex
│   │   │   ├── checklist_evaluativo_feria2.tex
│   │   │   └── registro_coevaluacion_feria2.xlsx
│   │   └── Nicolás López II.docx
│   ├── clean-latex.bat
│   ├── compile_all_tex.bat
│   └── README.md
├── general_fundamentals/  # Shared mathematical foundations and browser lessons
│   ├── data/
│   │   ├── databases/
│   │   │   ├── README.md
│   │   │   ├── rebuild_students_survey1.py
│   │   │   ├── students_survey1-validation.json
│   │   │   └── students_survey1.sqlite
│   │   └── students_survey1.html
│   ├── index.html  # Mathematical notation, algebra, and probability resource hub
│   ├── normal-table.html
│   ├── permutations_combinations.browser.test.cjs
│   ├── permutations_combinations.css
│   ├── permutations_combinations.html
│   ├── permutations_combinations.js
│   ├── permutations_combinations.test.cjs
│   ├── population_sample_simulation.html
│   ├── population_sample_simulation_restricted.html
│   ├── pvc_design.html
│   ├── pvc_design.md
│   ├── riemman_hypothesis.html
│   └── sum_symbol.html
├── grade10/  # Grade 10 browser hub and term resources
│   ├── src/
│   │   ├── pages/
│   │   │   ├── term1/
│   │   │   │   ├── practice_data/
│   │   │   │   │   ├── g10-t1-c1c2-practice1-data.js
│   │   │   │   │   ├── g10-t1-c1c3-practice2-data.js
│   │   │   │   │   └── g10-t1-c4c5-practice3-data.js
│   │   │   │   ├── g10-t1-c10dashboard.html
│   │   │   │   ├── g10-t1-c1c2-intro1.html
│   │   │   │   ├── g10-t1-c1c2-intro2.html
│   │   │   │   ├── g10-t1-c1c2-practice1.html
│   │   │   │   ├── g10-t1-c1c3-intro3.html
│   │   │   │   ├── g10-t1-c1c3-practice2.html
│   │   │   │   ├── g10-t1-c4-intro.html
│   │   │   │   ├── g10-t1-c4c5-practice3.html
│   │   │   │   ├── g10-t1-c6c7-practice4.html
│   │   │   │   ├── g10-t1-c7visualize.html
│   │   │   │   ├── g10-t1-expectedValue.html
│   │   │   │   ├── g10-t1-inequalities.html
│   │   │   │   └── g10-t1-outline.html
│   │   │   ├── term2/
│   │   │   │   └── g10-t2-outline.html
│   │   │   ├── decision-criteria-payoff-builder.html
│   │   │   ├── decision_tree.html
│   │   │   ├── expected_value.html
│   │   │   ├── formulas.html
│   │   │   ├── g10-functions.html
│   │   │   ├── g10-functions2.html
│   │   │   ├── g10-t1-le1-c1-c2-practice-profit.html
│   │   │   ├── g10-t1-le1-c1-c5-mock-exam.html
│   │   │   ├── g10-t1-le1-c1-c5-practice-profit.html
│   │   │   ├── g10-t1-le1-c1-c5-practice-revenue-costs.html
│   │   │   ├── g10-t1-le2-c6-practice.html
│   │   │   ├── g10-t1-le2-c7-practice.html
│   │   │   ├── g10-t1-le3-c10-practice.html
│   │   │   ├── g10-t1-le3-c8-practice.html
│   │   │   ├── g10-t1-le3-c8c9c10-practice.html
│   │   │   ├── g10-t1-le3-c9-practice.html
│   │   │   ├── g10-t3-area-shapes.html
│   │   │   ├── g10-t3-continuous-probabilities.html
│   │   │   ├── g10-t3-discrete-probabilities.html
│   │   │   ├── g10-t3-le1-c0-practice.html
│   │   │   ├── g10-t3-le1-c1-practice.html
│   │   │   ├── g10-t3-le1-c2-practice.html
│   │   │   ├── g10-t3-le1-c3-practice.html
│   │   │   ├── g10-t3-le2-c4-practice.html
│   │   │   ├── g10-t3-le3-c5-practice.html
│   │   │   ├── g10-t3-le3-c6-practice.html
│   │   │   ├── g10-t3-le3-c7-practice.html
│   │   │   ├── main_examples.html
│   │   │   └── practice_activity3_1.html
│   │   ├── G10_curriculum_outline.html
│   │   ├── G10_hyperlinks.js
│   │   ├── G10_T1.html
│   │   ├── G10_T2.html
│   │   └── G10_T3.html
│   └── index.html  # Grade 10 navigation entry point
├── grade11/  # Grade 11 browser hub and term resources
│   ├── src/
│   │   ├── pages/
│   │   │   ├── fundamentals/
│   │   │   │   └── binary.html
│   │   │   ├── term1/
│   │   │   │   ├── g11-t1-c1-intro.html
│   │   │   │   ├── g11-t1-c2-intro.html
│   │   │   │   ├── g11-t1-c2-intro2.html
│   │   │   │   ├── g11-t1-c3-intro.html
│   │   │   │   ├── G11-t1-c3-visualize.html
│   │   │   │   ├── g11-t1-c5-visualize - Copy.html
│   │   │   │   ├── g11-t1-c5-visualize.html
│   │   │   │   └── g11-t1-outline.html
│   │   │   ├── term2/
│   │   │   │   ├── g11-t2-C3-slides.html
│   │   │   │   └── g11-t2-outline.html
│   │   │   ├── distributions.html
│   │   │   ├── formulas.html
│   │   │   ├── g11-t2-le1-c1-c5-mock-exam.html
│   │   │   ├── g11-t2-le1-c1-c5-practice.html
│   │   │   ├── g11-t2-le1-c2-c5-practice-analysis.html
│   │   │   ├── g11-t2-le2-c5-c6-practice.html
│   │   │   ├── g11-t2-le2-c6-c7-formulas.html
│   │   │   ├── g11-t2-le2-c6-c7-practice.html
│   │   │   ├── g11-t2-le2-c6-practice.html
│   │   │   ├── g11-t2-le2-c7-practice.html
│   │   │   ├── g11-t2-le3-c10-practice.html
│   │   │   ├── g11-t2-le3-c5c8c9-practice.html
│   │   │   ├── g11-t2-le3-c8-practice.html
│   │   │   ├── g11-t2-le3-c9-practice.html
│   │   │   ├── g11-t3-le1-c1-c2-c3-practice.html
│   │   │   ├── g11-t3-le1-c1-c2-c3-practice1.html
│   │   │   ├── g11-t3-le1-c1-c2-c3-practice2.html
│   │   │   ├── g11-t3-le1-c4-practice.html
│   │   │   ├── g11-t3-le1-c5-practice.html
│   │   │   ├── g11-t3-le3-c6-practice.html
│   │   │   ├── g11-t3-le3-c7-practice.html
│   │   │   ├── main_examples.html
│   │   │   ├── normal_distribution.html
│   │   │   └── practice_activity3_1.html
│   │   ├── G11_curriculum_outline.html
│   │   ├── G11_hyperlinks.js
│   │   ├── G11_T1.html
│   │   ├── G11_T2.html
│   │   └── G11_T3.html
│   └── index.html  # Grade 11 navigation entry point
├── other/  # Standalone resources; publication status unconfirmed
│   ├── cambridge/  # Cambridge assessment pages and colocated assets
│   │   ├── angles_and_constructions.css
│   │   ├── angles_and_constructions.html
│   │   ├── angles_and_constructions.js
│   │   ├── grade3_heatmap_dashboard.css
│   │   ├── grade3_heatmap_dashboard.html
│   │   ├── grade3_heatmap_dashboard.js
│   │   ├── grade3_heatmap_dashboard_data.js
│   │   └── validate_grade3_heatmap_data.js
│   ├── src/
│   │   └── pages/
│   ├── Test Basic/
│   ├── Test Codex/
│   └── README.md
├── output/
│   └── a1-foundations/
│       └── mathematics_notation_posters.tex
├── seminars/  # Seminar browser hub and supporting resources
│   ├── src/
│   │   ├── pages/
│   │   │   └── teacher_project/
│   │   │       ├── assets/
│   │   │       │   ├── verificacion/
│   │   │       │   │   ├── asistencia-agil-revision-01.png
│   │   │       │   │   ├── asistencia-agil-revision-02.png
│   │   │       │   │   ├── ejemplo-Coevaluaciones.png
│   │   │       │   │   ├── ejemplo-Grupos.png
│   │   │       │   │   ├── ejemplo-Instrucciones.png
│   │   │       │   │   ├── guia-1-sesion-1-simulada-revision-01.png
│   │   │       │   │   ├── guia-2-sesion-2-simulada-revision-01.png
│   │   │       │   │   ├── instrumento-medicion-revision-01.png
│   │   │       │   │   ├── plantilla-Coevaluaciones.png
│   │   │       │   │   ├── plantilla-Grupos.png
│   │   │       │   │   ├── plantilla-Instrucciones.png
│   │   │       │   │   ├── propuesta-asistencia-revision-01.png
│   │   │       │   │   ├── propuesta-asistencia-revision-02.png
│   │   │       │   │   ├── propuesta-asistencia-revision-03.png
│   │   │       │   │   ├── propuesta-asistencia-revision-04.png
│   │   │       │   │   ├── propuesta-asistencia-revision-05.png
│   │   │       │   │   ├── propuesta-asistencia-revision-06.png
│   │   │       │   │   ├── resultados.json
│   │   │       │   │   ├── trabajo-acumulado-revision-01.png
│   │   │       │   │   ├── trabajo-acumulado-revision-02.png
│   │   │       │   │   ├── trabajo-acumulado-revision-03.png
│   │   │       │   │   ├── trabajo-acumulado-revision-04.png
│   │   │       │   │   ├── web-escritorio-inicio.png
│   │   │       │   │   ├── web-escritorio.png
│   │   │       │   │   ├── web-movil-inicio.png
│   │   │       │   │   ├── web-movil.png
│   │   │       │   │   └── web.json
│   │   │       │   ├── ajustar_calculo.py
│   │   │       │   ├── compilar.py
│   │   │       │   ├── crear_excel.mjs
│   │   │       │   ├── documento.tex
│   │   │       │   ├── generar_anexos.py
│   │   │       │   ├── project.css
│   │   │       │   ├── renderizar.py
│   │   │       │   ├── revisar_fuentes.py
│   │   │       │   ├── verificar.py
│   │   │       │   └── verificar_web.mjs
│   │   │       ├── evidencias/
│   │   │       │   ├── periodo-1/
│   │   │       │   │   ├── anexos/
│   │   │       │   │   │   ├── calculos.json
│   │   │       │   │   │   ├── diccionario-datos.md
│   │   │       │   │   │   ├── instrumento-medicion-vacio.csv
│   │   │       │   │   │   ├── instrumento-medicion.tex
│   │   │       │   │   │   ├── mediciones-simuladas.csv
│   │   │       │   │   │   └── procedencia.md
│   │   │       │   │   └── trabajo-acumulado.tex
│   │   │       │   ├── periodo-2/
│   │   │       │   │   ├── ejemplos/
│   │   │       │   │   │   ├── coevaluaciones-simuladas.json
│   │   │       │   │   │   ├── guia-1-sesion-1-simulada.tex
│   │   │       │   │   │   ├── guia-2-registro-simulado.xlsx
│   │   │       │   │   │   └── guia-2-sesion-2-simulada.tex
│   │   │       │   │   └── plantillas/
│   │   │       │   │       ├── checklist_evaluativo_feria.tex
│   │   │       │   │       ├── checklist_evaluativo_feria2.tex
│   │   │       │   │       └── registro_coevaluacion_feria2.xlsx
│   │   │       │   ├── presentacion/
│   │   │       │   │   └── asistencia-agil.tex
│   │   │       │   └── propuesta/
│   │   │       │       ├── fuentes.html
│   │   │       │       └── propuesta-asistencia.tex
│   │   │       ├── .gitignore
│   │   │       ├── index.html
│   │   │       └── README.md
│   │   ├── term_2/
│   │   │   ├── first_class.html
│   │   │   └── g10-t2-outline.html
│   │   ├── G10_curriculum_outline.html
│   │   ├── G10_hyperlinks.js
│   │   ├── G10_T1.html
│   │   ├── G10_T2.html
│   │   └── G10_T3.html
│   ├── index.html  # Grade 10 seminar navigation entry point
│   └── listas_estudiantes_seminarios_10.xlsx
├── teacher/  # Teacher schedules, classroom pages, authoring, and tools
│   ├── assets/
│   │   ├── css/
│   │   │   ├── class-view.css
│   │   │   ├── general_calendar.css
│   │   │   ├── instructions-navigation.css
│   │   │   ├── principal-schedule.css
│   │   │   ├── study-hour.css
│   │   │   ├── theme-toggle.css
│   │   │   └── timer-view.css
│   │   ├── html/
│   │   ├── js/
│   │   │   ├── databases/
│   │   │   │   ├── archive/
│   │   │   │   │   └── schedule-data - 2025-2026.js
│   │   │   │   ├── class-data.js
│   │   │   │   ├── teacher-seminar-data.js
│   │   │   │   ├── teacher-tasks.js
│   │   │   │   └── year-calendar-data.js
│   │   │   ├── class-instructions.js
│   │   │   ├── class-page.js
│   │   │   ├── class-view.js
│   │   │   ├── exam-instructions.js
│   │   │   ├── full-schedule-page.js
│   │   │   ├── full-schedule-today.js
│   │   │   ├── materials-page.js
│   │   │   ├── materials-validation.js
│   │   │   ├── principal-schedule.js
│   │   │   ├── render-weekly-schedule-table.js
│   │   │   ├── schedule-renderer.js
│   │   │   ├── schedule-teacher.js
│   │   │   ├── schedule-today.js
│   │   │   ├── school-day-timer.js
│   │   │   ├── tasks.js
│   │   │   ├── theme-toggle.js
│   │   │   └── timer-view.js
│   │   ├── pdf/
│   │   │   ├── AZ-formato_editable-build.md
│   │   │   ├── AZ-formato_editable-logo.pdf
│   │   │   ├── AZ-formato_editable-logo.py
│   │   │   ├── AZ-formato_editable.docx
│   │   │   ├── AZ-formato_editable.tex
│   │   │   ├── Decimo-A.pdf
│   │   │   ├── Decimo-B.pdf
│   │   │   ├── Decimo-C.pdf
│   │   │   ├── Decimo-D.pdf
│   │   │   ├── Decimo-E.pdf
│   │   │   ├── Formato cambio de notas 26-27.docx
│   │   │   ├── grade10-11-list-data1.tex
│   │   │   ├── grade10-11-list-data2.tex
│   │   │   ├── grade10-11-list.tex
│   │   │   ├── grade10-grade11-academic-calendar-2026-2027.md
│   │   │   ├── grade10-list.tex
│   │   │   ├── grade11-list.tex
│   │   │   ├── nuevo-manual-de-convivencia-con-anexos-11-agosto-2026.pdf
│   │   │   ├── Once-A.pdf
│   │   │   ├── Once-B.pdf
│   │   │   ├── Once-C.pdf
│   │   │   ├── Once-D.pdf
│   │   │   ├── Once-E.pdf
│   │   │   ├── programador-ajustado-agenda-22026-2027.pdf
│   │   │   ├── schedule.pdf
│   │   │   └── week.pdf
│   │   ├── png/
│   │   │   ├── exam-backpack.png
│   │   │   ├── exam-blank-paper.png
│   │   │   ├── exam-calculator.png
│   │   │   ├── exam-half-class.png
│   │   │   ├── exam-loose-papers.png
│   │   │   ├── exam-notebook.png
│   │   │   ├── exam-pencil-case.png
│   │   │   └── exam-seated-students.png
│   │   └── svg/
│   │       ├── class-backpack.svg
│   │       ├── class-card-games.svg
│   │       ├── class-cellphone.svg
│   │       ├── class-food.svg
│   │       ├── class-guide.svg
│   │       ├── class-loose-papers.svg
│   │       ├── class-view-circle.svg
│   │       ├── class-view-class.svg
│   │       ├── class-view-countdown.svg
│   │       ├── exam-backpack.svg
│   │       ├── exam-blank-paper.svg
│   │       ├── exam-calculator.svg
│   │       ├── exam-graded.svg
│   │       ├── exam-half-class.svg
│   │       ├── exam-loose-papers.svg
│   │       ├── exam-notebook.svg
│   │       ├── exam-pencil-case.svg
│   │       └── exam-seated-students.svg
│   ├── authoring/  # Authoritative lesson and meeting data with Node authoring tools
│   │   ├── prompts/
│   │   │   ├── extract-grade10-grade11-academic-calendar.md
│   │   │   └── materials-card-color-coding.md
│   │   ├── tests/
│   │   │   ├── calendar-numbering.test.js
│   │   │   ├── lesson-workflow.test.js
│   │   │   ├── materials-workflow.test.js
│   │   │   ├── post-cutoff-numbering.test.js
│   │   │   └── seminar.test.js
│   │   ├── calendar-validation.js
│   │   ├── csv.js
│   │   ├── generate-schedule-data.js
│   │   ├── lesson-workflow.js
│   │   ├── lessons.json  # Stable lesson definitions and undated catalog
│   │   ├── migrate-lessons.js
│   │   ├── migration-baseline.json  # Historical migration audit evidence
│   │   ├── README.md
│   │   ├── reschedule.js
│   │   ├── schedule.csv  # Dated meetings and lesson assignments
│   │   └── validate-materials-data.js
│   ├── bartolina/
│   │   └── schedule-bartolina.html
│   ├── pages/  # Class, calendar, instructions, materials, and resource pages
│   │   ├── class_schedules/
│   │   │   ├── 10A.html
│   │   │   ├── 10B.html
│   │   │   ├── 10C.html
│   │   │   ├── 10D.html
│   │   │   ├── 10E.html
│   │   │   ├── 10Seminars.html
│   │   │   ├── 11A.html
│   │   │   ├── 11B.html
│   │   │   ├── 11C.html
│   │   │   ├── 11D.html
│   │   │   └── 11E.html
│   │   ├── instructions/
│   │   │   ├── catchup_instructions.html
│   │   │   ├── class_instructions.html
│   │   │   └── exam_instructions.html
│   │   ├── class.html
│   │   ├── class_view.html
│   │   ├── full_schedule.html
│   │   ├── general_calendar.html
│   │   ├── instructions.html
│   │   ├── magis.html
│   │   ├── materials.html
│   │   ├── seminarios.html
│   │   ├── study-hour.html
│   │   ├── survey_visualization.html
│   │   ├── tasks.html
│   │   └── timer_view.html
│   ├── pause/
│   │   └── game_subtraction.html
│   ├── tests/  # Teacher page and timing checks
│   │   ├── class-instructions.browser.cjs
│   │   ├── class-view.browser.cjs
│   │   ├── instructions-countdown.browser.cjs
│   │   ├── instructions-navigation.browser.cjs
│   │   ├── school-day-timer.test.js
│   │   ├── tasks-countdown.test.js
│   │   ├── theme-toggle-coverage.md
│   │   └── theme-toggle.browser.cjs
│   ├── tools/  # Teacher Tools hub and self-contained applications
│   │   ├── 2026-02-19-results/
│   │   │   ├── original/
│   │   │   │   ├── 10A.xls
│   │   │   │   ├── 10B.xls
│   │   │   │   ├── 10C.xls
│   │   │   │   ├── 10D.xls
│   │   │   │   ├── 10E.xls
│   │   │   │   ├── 11A.xls
│   │   │   │   ├── 11B.xls
│   │   │   │   ├── 11C.xls
│   │   │   │   ├── 11D.xls
│   │   │   │   └── 11E.xls
│   │   │   ├── README.md
│   │   │   └── results.py
│   │   ├── 2026-09-29_Results/
│   │   │   ├── original/
│   │   │   │   ├── 10A-Evaluaciones Académicas Habilidades.xls
│   │   │   │   ├── 10B-Evaluaciones Académicas Habilidades.xls
│   │   │   │   ├── 10C-Evaluaciones Académicas Habilidades.xls
│   │   │   │   ├── 10D-Evaluaciones Académicas Habilidades.xls
│   │   │   │   └── 10E-Evaluaciones Académicas Habilidades.xls
│   │   │   └── criterion_attainment_histograms.html
│   │   ├── 2026-11-05 Results/
│   │   │   └── original/
│   │   │       ├── 10A-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 10B-Evaluaciones Académicas Habilidades (1).xls
│   │   │       ├── 10C-Evaluaciones Académicas Habilidades (2).xls
│   │   │       ├── 10D-Evaluaciones Académicas Habilidades (3).xls
│   │   │       ├── 10E-Evaluaciones Académicas Habilidades (4).xls
│   │   │       ├── 11A-Evaluaciones Académicas Habilidades (5).xls
│   │   │       ├── 11B-Evaluaciones Académicas Habilidades (6).xls
│   │   │       ├── 11C-Evaluaciones Académicas Habilidades (7).xls
│   │   │       ├── 11D-Evaluaciones Académicas Habilidades (8).xls
│   │   │       └── 11E-Evaluaciones Académicas Habilidades (9).xls
│   │   ├── 2026-11-10 Results/
│   │   │   └── original/
│   │   │       ├── 10A-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 10B-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 10C-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 10D-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 10E-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 11A-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 11B-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 11C-Evaluaciones Académicas Habilidades.xls
│   │   │       ├── 11D-Evaluaciones Académicas Habilidades.xls
│   │   │       └── 11E-Evaluaciones Académicas Habilidades.xls
│   │   ├── assessment-extraction/  # Excel extraction engine and local upload interface
│   │   │   ├── app.js
│   │   │   ├── extract_results.py
│   │   │   ├── favicon.svg
│   │   │   ├── index.html
│   │   │   ├── launch.py
│   │   │   ├── README.md
│   │   │   ├── style.css
│   │   │   └── test_extraction.py
│   │   ├── assets/
│   │   │   ├── js/
│   │   │   ├── hub.css
│   │   │   ├── hub.js
│   │   │   └── navigation.css
│   │   ├── criterion-attainment/  # Single-snapshot criterion analysis
│   │   │   ├── index.html
│   │   │   └── README.md
│   │   ├── level-up-comparison/  # Before/after criterion comparison
│   │   │   ├── index.html
│   │   │   ├── README.md
│   │   │   └── uploads.css
│   │   ├── pdf_manipulation/  # Browser PDF/image workflows and optional conversion helper
│   │   │   ├── css/
│   │   │   │   └── app.css
│   │   │   ├── js/
│   │   │   │   ├── app.js
│   │   │   │   ├── boot.js
│   │   │   │   ├── core.js
│   │   │   │   ├── navigation.js
│   │   │   │   └── pdf-worker.js
│   │   │   ├── server/
│   │   │   │   ├── Dockerfile
│   │   │   │   ├── entrypoint.sh
│   │   │   │   └── server.py
│   │   │   ├── tests/
│   │   │   │   ├── core.test.mjs
│   │   │   │   ├── encrypted_fixture.py
│   │   │   │   ├── functional.cjs
│   │   │   │   ├── server_test.py
│   │   │   │   ├── vendor_fetch.py
│   │   │   │   └── VERIFICATION.md
│   │   │   ├── .gitignore
│   │   │   ├── index.html
│   │   │   ├── package.json
│   │   │   ├── README.md
│   │   │   └── THIRD_PARTY_NOTICES.md
│   │   ├── storage_management/  # Storage inventory and protected local helper
│   │   │   ├── assets/
│   │   │   │   ├── app.js
│   │   │   │   ├── navigation.js
│   │   │   │   └── style.css
│   │   │   ├── backend/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── audit.py
│   │   │   │   ├── filesystem.py
│   │   │   │   ├── git_service.py
│   │   │   │   ├── reports.py
│   │   │   │   ├── scanner.py
│   │   │   │   ├── server.py
│   │   │   │   └── service.py
│   │   │   ├── runtime/
│   │   │   │   └── .gitkeep
│   │   │   ├── tests/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── fixtures.py
│   │   │   │   ├── frontend.test.cjs
│   │   │   │   ├── preview_static.py
│   │   │   │   └── test_storage.py
│   │   │   ├── .gitignore
│   │   │   ├── DEPENDENCIES.md
│   │   │   ├── index.html
│   │   │   ├── launch.bat
│   │   │   ├── launch.py
│   │   │   ├── LICENSE
│   │   │   ├── README.md
│   │   │   └── VERIFICATION.md
│   │   ├── student-group-assignment/  # Compatibility redirect
│   │   │   ├── index.html
│   │   │   └── README.md
│   │   ├── student-picture-manager/  # Compatibility redirect and developer launcher
│   │   │   ├── developer/
│   │   │   │   └── crate_dummy_pngs.bat
│   │   │   ├── index.html
│   │   │   └── README.md
│   │   ├── student-portraits/  # Student portrait gallery, name practice, and Manager
│   │   │   ├── css/
│   │   │   │   └── portraits.css
│   │   │   ├── developer/
│   │   │   │   ├── crate_dummy_pngs.bat
│   │   │   │   └── file_names.txt
│   │   │   ├── js/
│   │   │   │   └── portraits.js
│   │   │   ├── manager/
│   │   │   │   ├── css/
│   │   │   │   │   └── manager.css
│   │   │   │   ├── js/
│   │   │   │   │   ├── app.js
│   │   │   │   │   ├── filesystem.js
│   │   │   │   │   └── group-assignment.js
│   │   │   │   └── index.html
│   │   │   ├── shared/
│   │   │   │   └── filenames.js
│   │   │   ├── tests/
│   │   │   │   ├── filesystem.test.cjs
│   │   │   │   ├── manager.browser.cjs
│   │   │   │   ├── student-name-matcher.test.js
│   │   │   │   └── synthetic-project.cjs
│   │   │   ├── index.html
│   │   │   ├── README.md
│   │   │   └── student-name-matcher.js
│   │   ├── survey/  # Survey Explorer and supporting developer resources
│   │   │   ├── css/
│   │   │   │   └── survey-visualization.css
│   │   │   ├── developer/
│   │   │   │   ├── export-survey-simulation.cjs
│   │   │   │   ├── population-simulation-only.browser.cjs
│   │   │   │   ├── population-simulation-only.test.cjs
│   │   │   │   ├── population-simulation.browser.cjs
│   │   │   │   ├── population-simulation.md
│   │   │   │   └── population-simulation.test.cjs
│   │   │   ├── js/
│   │   │   │   ├── survey-core.js
│   │   │   │   └── survey-dashboard.js
│   │   │   ├── tests/
│   │   │   │   └── survey-core.test.cjs
│   │   │   ├── index.html
│   │   │   └── README.md
│   │   ├── tests/
│   │   │   ├── hub.browser.cjs
│   │   │   └── serve-fixtures.py
│   │   ├── crate_dummy_pngs.bat
│   │   ├── criterion_attainment_histograms.html
│   │   ├── criterion_attainment_level_up_report.html
│   │   ├── export-survey-simulation.cjs
│   │   ├── extract_results.py
│   │   ├── index.html  # Canonical Teacher Tools entry point
│   │   ├── README.md
│   │   ├── REORGANIZATION.md
│   │   ├── students_grade_assign.html
│   │   ├── students_manager.html
│   │   ├── students_visualizer.html
│   │   └── VERIFICATION.md
│   ├── README.md
│   ├── schedule-teacher.html  # Teacher timetable with Tools navigation
│   └── schedule.html  # Main teacher timetable
├── .gitignore  # Git exclusions for LaTeX auxiliary and browser QA artifacts
├── .nojekyll  # Static-hosting marker
├── .readme-state.json  # Helper-managed source review history and pending paths
├── clean-latex.bat  # Recursive Windows LaTeX auxiliary cleanup script
├── compile_all_tex.bat  # Recursive Windows latexmk compilation script
├── index.html  # Student study hub and teacher navigation
├── publish_changes.bat  # Synchronizes teacher task changes through Git
├── README.md  # Repository entry points and usage notes
├── REPOSITORY_MAP.md  # Complete eligible filesystem tree
└── start-project.bat  # Starts the local HTTP server and opens the study hub
```
