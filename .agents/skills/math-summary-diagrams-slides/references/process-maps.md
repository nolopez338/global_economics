# Native mathematical procedure diagrams

## Visual authority and analysis

Inspect **page 11**, \CThreeExpectIntroTwo, titled **“Task 2 summary: parallel expectation analyses”**, in the [Grade 10 PDF](../../../../book/grade10/term_2/1-practice_activities/G10_T2_L1_C3_practice_activity.pdf), and trace the [source macro](../../../../book/grade10/term_2/1-practice_activities/G10_T2_L1_C3_practice_activity.tex). Identify it by macro/title and branches **Y1: home internet alone** and **Y2: mobile-data backup** if pagination changes. Preserve explanations following its picture too. Other similarly titled maps are not substitutes.

Use the [printable design guide](../../math-summary-diagrams-home-practice/references/procedure_diagrams.md) and [library](../../math-summary-diagrams-home-practice/assets/practice_procedure_diagrams.tex) for mathematical analysis, content-sized cards and routing ideas. This slide-specific page-11 authority takes precedence over that guide's page-5 visual authority. Printable deployment/scaling rules govern printable documents only.

Record task/subtask → process → logical instructional-frame/source locations → mathematical objects/operations → substantive representations → dependencies → known-at-entry fields. Include reasoning, formulas, substitutions, intermediate values, precision, units, tables, graphs, comparisons and conclusions. A stage can summarize several frames; a frame can contribute to several stages. Traceability proves coverage without copying slide compositions. Overlays do not create extra instructional frames or nodes. Exclude generated full/locator/zoom frames from inputs and trigger scans.

Analyze prerequisites separately from teaching order. Shared inputs split into parallel cases; join only when outputs mathematically combine. Distinguish conditional alternatives, checks, feedback and comparisons when source-supported. Do not impose probability formulas, seven levels, two columns or a fixed box count on other topics.

## Neutral native construction

- Progress mainly downward with shared inputs above transformations. Align parallel cases horizontally and corresponding mathematical stages vertically.
- Use individual white cards, thin neutral gray outlines (starting point gray!65, .35pt), modest corners (about 2pt) and comfortable padding (about 4pt). Dimensions follow content and role; avoid tall enclosing stage/subtask containers. Headings stay near mathematics, usually inside its card.
- Connect actual dependencies at clear boundaries with restrained neutral arrows (gray!75, .35pt, small arrowheads). Reserve corridors around wider intervening cards. Keep routes/labels clear of formulas, highlights and graphs. No mandatory colored subtask backgrounds or opacity rule.
- Integrate useful native TikZ/pgfplots graphs with formulas/results. Preserve axes, labels, units, scales, endpoints and explanations. No screenshots, raster crops or miniature instructional slides.
- Preserve established semantic treatments in quantities, notation, equations and graph components. Neutral structure, case labels and meaningful marker shapes must survive grayscale and disabled highlights.

Read [orthogonal routing](../../math-summary-diagrams-home-practice/references/orthogonal-routing.md) before constructing routes. Its strict axis-aligned, sharp-bend contract takes precedence over conflicting connector styling in the visual reference.

## Shared definition, geometry and states

Inline [beamer_process_maps.tex](../assets/beamer_process_maps.tex) after the starter's colors/highlight renderer. It loads standard tikz, adjustbox, xparse and amsmath dependencies plus arrows.meta/calc. Bind GEInk to the deck's structural ink; the starter already defines it. Inline body/graph macros too. Delivered decks must compile without skill paths, source-practice inputs, compiled PDFs, screenshots or externalized drawings. Inspect existing inline helpers before migration: v2.1 replaces the miniature API, so migrate old calls during authorized substantive diagram work without changing neighboring decks.

Coordinates/bounds use **cm**, Cartesian y upward. Use letter-led ASCII diagram/view/node IDs; full is a reserved view ID. Stable node IDs are local to each rendering. Full bounds include all nodes, connectors, arrowheads, axes/labels, notes and highlight padding.

| API | Purpose |
| --- | --- |
| \GEDeclareDiagram{id}{xmin}{ymin}{xmax}{ymax}{body} | Register one native definition and full bounds. Duplicate IDs error. |
| \GEDeclareDiagramView{diagram}{view}{xmin}{ymin}{xmax}{ymax} | Register a padded viewport inside full bounds; inverted/outside bounds error. |
| \GEProcedureCard[options]{node}{(x,y)}{text width}{inner height}{content} | North-anchored white card with reserved inner height sized from completed highlighted content; overflow errors. Vary dimensions by role. |
| \GEDiagramField{completed content}{neutral placeholder} | Select via \ifGEDiagramComplete; does not decide what is known. |
| \GEDiagramFull{diagram}{width budget}{height budget} | Uniformly fit complete diagram to both budgets. |
| \GEDiagramLocator{diagram}{view}{width budget}{height budget} | Same full diagram plus an unfilled focus rectangle from that view's bounds; drawn after fitting to stay visible, with stroke clearance reserved inside both budgets. |
| \GEDiagramZoom{diagram}{view}{width budget}{height budget} | Clip/enlarge exactly that viewport from the unchanged native definition. |

Use `GEConnectV[options]{source.south}{target.north}{(channel point)}` for opposing vertical ports and `GEConnectH[options]{source.east}{target.west}{(channel point)}` for opposing horizontal ports. The point supplies the horizontal channel's y or vertical channel's x; reserve it clear of every card, formula, graph, highlight and label. Both helpers use projections for every segment and force sharp bends. They do not check port names or obstacles. For same-side feedback, cross-group paths and line-connected annotations use explicit cardinal anchors and horizontal/vertical waypoints with `ge procedure arrow,sharp corners`. Never use an unchecked direct source-to-target `--`/`to`, diagonal fallback, curved path or rounded bend. Shared trunks/junction dots represent real forks/joins only; distinguish unrelated crossings as in the common guide. Set \GEDiagramCompletefalse for opening views and \GEDiagramCompletetrue for closing views explicitly inside each frame/sequence group. Both states share coordinates, dimensions, edges, full bounds and views. Measure reserved inner heights from completed content rather than imposing identical boxes. Do not replay instructional overlays inside diagrams.

Unknown formulas/results/graphs/conclusions need neutral placeholders in reserved regions. Do not reveal answers via captions, silhouettes, root labels or axes. Known fields remain visible. Keep graph viewports the same width/height/anchor in both states. The helper cannot determine knowledge boundaries or prevent leaks automatically; inspect against everything already taught at that insertion point.

~~~tex
% After inlining helper in the deck preamble:
\GEDeclareDiagram{rate}{-3.3}{-4.1}{3.3}{.3}{%
  \GEProcedureCard{given}{(0,0)}{5.8cm}{9mm}{$d=120\,\mathrm{km},\ t=2\,\mathrm h$}
  \GEProcedureCard{rule}{(0,-1.4)}{5.8cm}{9mm}{$v=d/t=120/2$}
  \GEProcedureCard{result}{(0,-2.8)}{5.8cm}{9mm}{%
    \GEDiagramField{$v=60\,\mathrm{km/h};\ vt=120\,\mathrm{km}$}{Speed and check pending}}
  \GEConnectV{given.south}{rule.north}{(0,-1.2)}
  \GEConnectV{rule.south}{result.north}{(0,-2.6)}}
\begin{frame}[t]{Rate overview}
  \GEDiagramCompletefalse
  \centering\GEDiagramFull{rate}{\linewidth}{.68\paperheight}
\end{frame}
% Qualifying instructional process here.
\begin{frame}[t]{Rate summary}
  \GEDiagramCompletetrue
  \centering\GEDiagramFull{rate}{\linewidth}{.68\paperheight}
\end{frame}
~~~

Card text uses native normal type without miniature fitting. Use faithful line breaks and inline aligned/gathered mathematics to avoid excessive display skips. Overflow requires enlarging reserved regions and updating coordinates/views. Fixed picture bounds alone do not establish content fit.

## Full views and zoom planning

Measure remaining content area below normal title/subtitle and above normal footer/navigation. Pass explicit width **and height** budgets; .68\paperheight is only an example for a short title. Extra navigation/long titles consume space. Never scale the entire frame.

If the complete diagram is legible, show it completely on one slide per state. Otherwise:

1. Fit the entire diagram uniformly within both budgets. Extremely small text **inside full orientation/locator views**, including internal headings/labels, is allowed.
2. Immediately before **every** readable zoom, show the full diagram with an unfilled rectangular focus outline. The initial full view may also locate the first zoom.
3. Alternate full locator → corresponding zoom until the union covers all mathematics, relevant connectors, graphs and interpretations. Add as many views as necessary. Titles, footers/navigation and zoom content remain readable at presentation distance.

Store each viewport once in diagram coordinates. Derive both locator corners and enlarged viewport from it; never redraw, reflow or rearrange a zoom. Include complete cards, formulas, arrowheads, graph axes/labels and semantic padding. Boundaries must not cut them. Connector continuations can meet viewport edges only in clear empty corridors; cover whole routes across overlapping views. Rectangular outlines match actual viewports; use a square when warranted. Letterboxing does not change the registered rectangle.

Overlap consecutive zooms at a meaningful **complete mathematical stage** with identical layout/content. Keep corresponding parallel cases together whenever readable. For unusually wide diagrams add clearly located horizontal regions with shared context rather than dropping a branch. Add bridge views for joins/routes if needed. Record nodes/representations/edge segments and overlap stage for each viewport; rectangle overlap alone is insufficient.

### Requested acceptance sequence

For \CThreeExpectIntroTwo start with:

| Order | View | Content |
| --- | --- | --- |
| 1–2 | Full locator → levels 1–3 | Shared p,1-p; general g_i(p)=E[Y_i] formula; both Y1/Y2 payoff and expectation-formula cards. |
| 3–4 | Full locator → levels 3–5 | Repeat both payoff/formula cards; initial expectations 88,53 USD at p=1/10; exact equations 100-120p=0 and 60-70p=0, roots 5/6 and 6/7. |
| 5–6 | Full locator → levels 5–7 | Repeat both exact break-even cards; strict sign intervals with correct endpoints; both graphs. |
| Additional pair(s) | Full locator → readable zoom | Graph explanations and contextual interpretation, repeating graphs or another complete meaningful stage. |

Three-level windows illustrate continuity, not a universal rule. Adjust bounds or add zooms when actual rendered dimensions demand it. If levels 5–7 are too dense, retain the repeated root stage and add a located graph view. Full bounds include explanations/interpretation even though the original printable placed them below its picture.

Preserve dashed zero, endpoint/root circles, initial square, sign labels, net gain/loss/break-even meanings, long-run averages per stated period, no guarantee of realized profit, and branch-specific payoffs/roots.

## Integration and logical numbering

The caller detects coherent procedures spanning at least two logical instructional frames. Bracket each with opening overview **sequence** immediately before it and matching closing summary **sequence** immediately after it. Avoid equivalent duplicates. A multi-subtask task has a combined sequence after its final subtask summary, including relevant single-frame subtasks. If the final subtask is single-frame and has no required separate summary, place the combined sequence after that instructional frame. If the whole task qualifies too, give it an opening sequence; the combined sequence may serve as closing when geometry/coverage/placement are equivalent. Distinct nested processes may have separate sequences.

Opening/closing share geometry/viewports. Tiny overview text never permits premature answers. Generated views are outputs excluded from trigger scans and instructional-input inventories but counted normally as logical frames. Overlays remain within their frame. Refresh source-map IDs, anchors, navigation/totals; reuse/update existing sequences on reruns.

Follow [validation](validation.md) for coverage evidence and isolated fixtures.
