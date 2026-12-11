# Discrete probability solution patterns

Use only for applicable PMF/CDF questions. See [main guide](template_exam_solution.md) for load order, width budgets, canonical content and scoring. [example_probability.tex](../assets/example_probability.tex), loaded by the scaffold, exercises the actual support interface; it is replaceable content, not a required assessment topic.

## Required answer groups

For questions matching preferred-reference Questions 3--6, retain five logical groups in this order in both detailed required answers and summary:

1. **Task 1: outcome mapping.** Variable definition, units and complete numeric support stay with every distinct named outcome or composition and its probability/value. Keep composition meaning, feasible bounds, subset counts/denominator and any face-sum/bonus/uncapped/final columns that define the outcomes.
2. **Task 1: grouped PMF table left, corresponding graph right.** Group equal variable values here only; keep zero mass outside support. Preserve exact probabilities and actual numerical spacing.
3. **Task 2: complete CDF table left, corresponding piecewise function right.** Include the definition, cutoff units, every interval, both tails, and all cumulative heights. Function names and parentheses use cumulative roles; arguments retain quantity roles.
4. **Task 2: CDF step graph.** Include both tail arrows and correctly placed open/filled endpoints, actual scales, support ticks and labels.
5. **Task 3: both contextual interpretations and probability statements.** Retain distinct events, strict/inclusive inequalities, exact probabilities, required decimal/percentage equivalents and monetary values/units. Exclude worked sums from summary.

For Questions 1--2 patterns, retain variable/units/support, every ordered outcome and mapping, grouped PMF and contextual answer in task order. Do not add CDF material when unasked. Other topics use equivalent task-appropriate groups, not this probability sequence.

Keep the PMF--CDF comparison and its reading text in the detailed reasoning, outside required payloads unless the source explicitly requires the comparison itself. The default summary then excludes this explanatory check. Use the same answer component macros in both presentations; different local plot sizes or pair ratios may improve fit without changing data.

## Graph interface and semantics

The support asset defines reference-compatible styles:

- `keyaxis`: left axes, no scaled ticks, configured argument/units xlabel, highlighted quantity ticks, major gray!15 grid, small tick/axis labels, `clip=false`. Set width/height, limits, ticks and ylabel in each plot.
- `keyCombined`: `.84\linewidth` plotting width, 4cm plotting height, **scale only axis**, left axes, x arrow, y limits -.035 to 1.13, ticks 0,.25,.5,.75,1, light grid, small labels, outside two-column legend at (.5,-.34) with footnotesize text, no clipping. It leaves xlabel to the document, as in the preferred reference. Configure it identically on the two axes except placement/ylabel. Explicitly budget labels and legend in total graph dimensions.
- `keyMass` (solid PMF), `keyStep` (solid CDF), `keyPhantom` (pale densely dashed .9pt translated mass), `keyIncluded` (filled 1.1pt endpoint), `keyExcluded` (white-filled open endpoint). Distinguish style from numerical coordinates; never use ordinal category positions for numerical monetary spacing.
- Graph colors `keyMassColor`, `keyCDFColor`, `keyMassFill`, `keyGuideColor` follow setup/palette. With highlights disabled, ink is black and fill/guide gray, while every point, value and label remains.

Commands within a shared TikZ picture:

| Command | Arguments and placement |
| --- | --- |
| `\keyMass{a}{p}` | Inside lower PMF axis: support coordinate in variable units, exact mass (dimensionless, expressions such as `1/4` allowed). Draws stem from 0 to p and filled top marker; records `keyMassMid-a` at p/2. |
| `\keyPhantom{a}{p}{Fbefore}` | Inside upper CDF axis: same support and mass, cumulative height immediately before a. Draws vertical shadow from Fbefore to Fbefore+p, filled top marker; records `keyShadowMid-a` at Fbefore+p/2. Translation changes height, not stem length. |
| `\keyCorrespondence{a}` | After **both axes end**, still inside same TikZ picture. Joins saved midpoints on background layer with a thin gray curved arrow, including first support where Fbefore=0. Argument spelling must match the saved coordinate names; use simple numeric support tokens. Separate TikZ pictures isolate repeated support names. |
| `\keyConnectionReading` | After comparison picture: matching reading paragraph. Uses configured PMF/CDF symbols; asserts identical horizontal limits, ticks, spacing, widths and vertical scales, so make those assertions true in the plots. |

Masses and CDF heights are unitless; `a` uses the variable's numerical units. `correspondence bow` is a physical length (default 3mm), independent of scales. Its cubic controls at one-third/two-thirds shifted by 4/3 of the bow reproduce the reference quadratic curve. Never omit the first support correspondence because its shadow begins at zero. Draw stems/shadows/endpoints before the arrows; the background layer keeps correspondence behind mathematical ink.

Use equal physical plotting widths/heights, x limits and support ticks, and y limits/ranges on both comparison axes. Reuse a local support style or identical options. Draw upper CDF plateaus, zero/one tails, filled current values and open lower heights. Lower PMF stems rise from zero. The scaffold shows `at={(keyTop.south west)},anchor=north west,yshift=-1.35cm` as an adaptable inter-axis placement, not a universal spacing requirement.

These curved midpoint arrows are an explicit, narrow mathematical correspondence exception to the skill's orthogonal structural/dependency routing rule. The support, example and reading text all use curves. Structural diagram connectors still use crisp horizontal/vertical segments.

## Mathematical and assessment checks

Enumerate every feasible distinct outcome/composition before grouping. For unordered sampling, distinguish equally likely physically distinct subsets from possibly unequal compositions. Apply context operations in source order (for example bonus before cap only when stated). Preserve each original monetary value even when multiple rows map to one result.

Check exact PMF sum, nonnegativity, zero outside support, cumulative sums, monotonicity, right-continuity, zero/one tails and jump differences. Check boundary mass selection for strict versus inclusive events. These checks may be assessed or explanatory: follow the actual rubric and explicitly unscored policy; do not transplant the reference's normalization exclusions or its Question 5 exception to another exam.

Inspect the paired PMF and CDF groups inside detailed frames and at full unframed summary width. Keep small tables at natural width including column padding/rules; size plots from their actual minipage linewidth with label clearance. Reflow long tables/functions or split coherent groups rather than scaling the whole answer, shrinking to tiny fonts or forcing excessive empty space.
