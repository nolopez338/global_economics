# Printable mathematical procedure maps

## Visual authority and design

The authority is **page 5**, “Task 1 summary: shared states and induced distributions,” in [the Grade 10 reference](../../../../book/grade10/term_2/1-practice_activities/G10_T2_L1_C3_practice_activity.pdf). If pagination changes, locate that title and introductory example 1. Trace the source's invocation of \CThreeModelIntroOne[\CThreeIntroOneSpacedDiagram]: the wrapper supplies the title, normal reading context, graph explanation and interpretation; the optional argument selects this particular map rather than the wrapper's fallback. The map uses c3card/c3flow/c3arrow and \CThreeDistributionPair for its paired graphs. Inspect that rendered page when calibrating a substantive style change. Other diagrams in that file are not substitutes.

Its reusable hierarchy is shared inputs → definitions/transformations → aligned representations/results → relevant visualizations and interpretation. Event inputs and indicator values appear in parallel, two substantial transformations occupy wide stacked cards, and variable columns align formula types and paired graphs in rows. These are examples of reasoning-driven placement, not a probability template.

Use the same design language across topics:

- Progress mainly downward; place parallel inputs, alternatives, variables or representations horizontally. A single chain, parallel branches, a merge or comparison are all valid. Preserve recognizable step identities and actual dependencies without imposing a sequence or number of boxes/columns.
- Frame individual mathematical objects in white cards, with thin light-gray outlines (starting point gray!65, .35pt), subtly rounded corners (about 2pt), and comfortable padding (about 4pt). Heights follow content; widths follow role. Use width=fit for naturally narrow inputs or short results, and slot widths for comparable formula cards. Substantial transformations can span a row; comparable formulas use aligned narrower cards.
- Keep headings near their mathematics or inside its card. Unboxed variable headings and graphs can strengthen the hierarchy. Do not default to tall stage containers, separate large header bands, empty interiors or successive panels. Pages 3–6 of [the Grade 11 reference](../../../../book/grade11/term_2/1-practice_activities/G11_T2_L1_C3_practice.pdf) illustrate the presentation being replaced; their mathematics remains valid.
- Connect specific cards or objects, not enclosing stages. Start with neutral gray!75, .35pt, small arrowheads and crisp right-angle bends. Share inputs once and branch; keep case names identifiable; join only when information actually combines.
- Align comparable content by both case/variable and representation type. Match dimensions and scales when they aid comparison. Integrate useful mathematical graphs beside or beneath associated formulas; show readable axes, units, endpoints and relevant values. Graphs, CDFs, PMFs and three-column arrangements are not universal requirements.
- Keep structural cards/connectors neutral. Preserve established semantic macros and legend mappings in prose, formulas and graph components; introduce no colored stage backgrounds, decorative palette or mathematical color meanings. All content and relationships must survive disabled highlights and grayscale.

Read [orthogonal routing](orthogonal-routing.md) before constructing structural routes. Its strict horizontal/vertical contract governs this reference's visual authority too; do not copy conflicting routes from a source example.

## Mathematical model and teaching sequence

Analyze each family independently of placement and example numbers: meaningful step identities/headings; quantities/units; common inputs/outputs; parallel cases; dependencies; branches/joins; checks and extensions. Declare identities once with PPDeclareFamily and reuse connection macros where useful. Family declarations contain no coordinates, dimensions or value-specific formulas. Row/card placement belongs to each rendering. A different procedure may need a different family; explain the relationship rather than inventing steps to fit.

For Global Economics home practice preserve the caller's four-stage document structure, exact criteria, legends and navigation. Other callers retain their equivalent integration points and section names:

1. **Introduction:** concise legend, then at least two introductory examples. Immediately after a relevant example, introduce each distinct family through a detailed actual-data map. Explain quantities, symbols, units, arrows, substitutions, intermediate reasoning and outputs before relying on compact summaries. Distinguish rules from numerical applications.
2. **Notation Reference and Practice Procedure:** retain the four-column notation reference and example links. Connect reusable written steps to the introduction's named steps, then provide a concise symbolic map for each family with a return link to its detailed explanation.
3. **Worked solutions:** after every general, follow-up and advanced worked reasoning, before return navigation (e.g. \secInicio), include that task's actual inputs, substitutions, important intermediate values, results and units. Separate distinct procedures or label a clearly divided composite. Compactness removes repeated exposition, never the mathematical chain.

Diagrams complement written reasoning. Never add solutions or completed summaries to independent or assessed exercises whose solutions are withheld.

An arrow can mean dependence, transformation, calculation or correspondence; state its actual meaning and avoid unsupported causal implications. Explain meaningful solid/dashed distinctions locally; the reference's state distinction is not a universal line vocabulary. For probability, transform random-variable **values** and retain their probabilities (combining masses when images coincide); sort transformed supports when deriving a CDF. Never imply that transforming CDF heights induces the distribution.

## Portable deployment and ownership

[The canonical asset](../assets/practice_procedure_diagrams.tex), version 2.1, is a single self-contained copy-and-input file. Copy it beside a new source once per source directory; share that deployed snapshot with the document. No absolute skill paths, skill-directory lookup, special TEXINPUTS for the asset, network, shell escape or externalization are needed.

~~~powershell
$skillDirectory = '.agents/skills/math-summary-diagrams-home-practice'
$activityDirectory = 'book/grade10/term_2/1-practice_activities'
$deployedAsset = Join-Path $activityDirectory 'practice_procedure_diagrams.tex'
if (-not (Test-Path -LiteralPath $deployedAsset)) {
    Copy-Item -LiteralPath "$skillDirectory/assets/practice_procedure_diagrams.tex" -Destination $deployedAsset
}
~~~

For an existing deployment, inspect all consumers and compare local customizations before a deliberate merge or migration. Do not overwrite snapshots automatically or silently alter neighboring activities. A skill-maintenance task does not authorize changing classroom sources, PDFs or deployed support files.

Input after the preamble and highlight renderer, before \begin{document}:

~~~tex
\input{preamble_exams.tex}
\input{highlights/highlights.tex}
% \GTenHighlightsfalse % preserve the caller's actual setting
\input{practice_procedure_diagrams.tex}
~~~

Declared asset dependencies: TikZ, xcolor, amsmath, xparse and varwidth; TikZ arrows.meta, positioning and calc (loaded by the asset). Repository documents retain their own preamble/highlight dependencies. Other callers can use article with the asset alone. Graph content and any pgfplots dependency are caller-owned; the asset does not manufacture graphs or mathematical highlight macros.

An input guard supports repeated input. PP commands, /ppd keys, ppd/... styles and internal PP@ names are namespaced. Styles, family headings, dimensions and node registrations are locally scoped; only family declarations, the guard and a unique diagram counter persist. Node IDs may repeat across maps, but must be unique within a map. Use letter-led ASCII IDs with letters, digits or hyphens. Family IDs must be unique; stage IDs must be unique within a family. Avoid mathematics or prose in IDs.

## Map API (default for new authoring)

| Command | Responsibility |
| --- | --- |
| \PPDeclareFamily{id}{declarations} | Preamble declaration of reusable step identities; duplicate family IDs error. |
| \PPStage{id}{heading} | A logical identity inside the family, with no physical container or position. |
| \PPExtension{id}{heading}{short label} | A new operation at its logical place, retaining base IDs/headings. |
| \begin{PracticeMap}[options]{family} ... \end{PracticeMap} | One locally scoped, nonfloating, unbreakable map. |
| \PPRow[row options]{items} | Arrange cards/labels/graphs across a row; align their top edges, then advance below the tallest content. Use the same row width, column count and gap for corresponding comparison rows. No nested rows. |
| \PPCard[card options]{node-id}{content} | Individually framed content in a row slot. |
| \PPStageCard[card options]{stage-id}{node-id}{content} | Card with the family's heading immediately above its content inside the same frame. |
| \PPLabel[card options]{node-id}{content} | Unboxed content/heading in the same aligned slots. |
| \PPGraph[card options]{node-id}{content} | Unboxed caller-supplied mathematical graph in the same slots; local \linewidth is available. |
| \PPWide[row options]{node-id}{content} | A single-card row for shared inputs, a wide transformation or combined result. |
| \PPNote{node-id}{content} | Unboxed note row below the preceding content. |
| \PPConnect[TikZ options]{source-id}{destination-id}{label} | Orthogonal midpoint-channel edge between opposing cardinal ports, default south → north; empty label {} is allowed. Adjacent unobstructed stages only. Connections are rendered after all nodes. Repeat edges for branches/joins. |
| \PPRoute[TikZ options]{source-id}{destination-id}{route}{label} | Explicit exclusively horizontal/vertical TikZ corridor path between cardinal anchors, with sharp bends. The route ends in a path operator, e.g. -- ++(-3mm,0) \|-. |
| \PPNode{id} | Expands to the unique node name in raw TikZ paths, e.g. (\PPNode{input}.west). |

Content is text-mode LaTeX: prose, inline math, \\, \par, aligned/gathered, tabular or local graphs. Prose wraps; long mathematics needs meaningful manual line breaks. Keep relations, operators, alignment tokens and line breaks outside semantic highlight wrappers. No mode shrinks type or changes mathematical meaning/highlight state.

Map options are applied afresh each time; place overrides after mode:

| Map option | Default / purpose |
| --- | --- |
| mode=compact | Default 5mm row gap. Author supplies actual-value summary content. |
| mode=detailed | 7mm row gap for introductory reasoning. |
| mode=symbolic | 6mm row gap; author supplies reusable symbolic content. |
| width=\linewidth | Total available map width. |
| corridor=5mm | Reserved space at each side, inside map width, for routing. |
| column gap=5mm | Slot separation; widen for busy routes/labels. |
| padding=4pt | Internal padding; normal document-size type in every mode. |

Row options: width (default map width minus both corridors), gap (space **after** this row, default mode's row gap), column gap (default map's). Single-card rows are naturally wide. Card options: width (default slot width; an explicit dimension may be narrower and remains centered; width=fit wraps to the slot limit and fits short content naturally), style={TikZ node options} for local node appearance/minimum height; keep structural styling neutral. Content paragraphs are centered; use a local paragraph declaration inside content for another alignment. Comparable cards may use matching minimum heights when comparison benefits; do not reserve tall empty stages. A card wider than its slot warns. Standard overfull-box warnings flag unbroken mathematics; content height is natural and cannot overflow a fixed height band.

The library supplies spacing and anchors, not obstacle avoidance or pagination. `PPConnect` computes a horizontal midpoint channel for south→north or north→south ports, or a vertical midpoint channel for east→west or west→east ports. All entry, middle and exit segments are axis-aligned even for offset or unequal cards. Use it only when that channel and both port stubs are unobstructed and the target lies in the chosen direction. It rejects other port pairs; same-side feedback and cross-group paths need `PPRoute`. Never restore the old direct `to` behavior or add curved/bend options.

Reserve side corridors and inter-row channels before routing. This west-side example uses a fixed x coordinate outside every intervening card, not an offset from a possibly narrower source:

~~~tex
\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{shared}{second}
  {-- (2mm,0 |- \PPNode{shared}.west) |-}{}
~~~

Use it only when `2mm` lies in a sufficiently wide reserved left corridor and the final horizontal leg has clear entry. A more complex `PPRoute` must list projections/waypoints whose successive points share x or y. Use cardinal anchors, not `south west` or corner ports. Both helpers force sharp corners after local options, but arbitrary `PPRoute`/raw TikZ geometry still needs segment inspection. Remove obsolete `bend left/right`, `out`/`in`, curves and rounded-route styles during migration.

Draw joins only at genuine mathematical combinations. Distinguish an unavoidable crossing with an orthogonal white under-stroke gap/halo and no junction dot; use dots for ambiguous genuine junctions. Explain the distinction and inspect it in grayscale. `ppd/mapping` (dashed) and `ppd/correspondence` (dotted, undirected) remain available with no universal mathematical interpretation. Built-in labels use midway/right on the final path operation; prefer an empty label and a separate positioned node on a reserved straight segment for compound routes. See [the common guide](orthogonal-routing.md) for port, clearance and mathematical-content conflict checks.

## Runnable nonprobability example

Save this beside the copied asset and compile from that directory. It uses only declared asset dependencies. The same family supports a detailed introduction, a symbolic rule and an actual-value compact summary; only exposition/values change.

~~~tex
\documentclass[11pt]{article}
\usepackage[margin=18mm]{geometry}
\input{practice_procedure_diagrams.tex}
\PPDeclareFamily{travel}{
  \PPStage{given}{Known quantities}
  \PPStage{speed}{Rate and substitution}
  \PPStage{check}{Result and check}}
% Dependencies are separate from physical placement:
\newcommand{\TravelEdges}{
  \PPConnect{given}{speed}{}
  \PPConnect{speed}{check}{}}
\begin{document}
A journey covers 120 km in 2 hours at constant speed.
\begin{PracticeMap}[mode=detailed]{travel}
  \PPRow{\PPStageCard[width=fit]{given}{given}{Distance $d=120\,\mathrm{km}$\\
    Time $t=2\,\mathrm{h}$}}
  \PPRow{\PPStageCard[width=fit]{speed}{speed}{Rule: $v=d/t$\\Apply: $v=120/2$}}
  \PPRow{\PPStageCard[width=fit]{check}{check}{$v=60\,\mathrm{km/h}$\\
    $60\times2=120\,\mathrm{km}$}}
  \TravelEdges
\end{PracticeMap}
The first arrow supplies distance and time to the rate calculation;
the second supplies speed to the distance check.
\begin{PracticeMap}[mode=symbolic]{travel}
  \PPRow{\PPStageCard[width=fit]{given}{given}{$d$ in km; $t>0$ in hours}}
  \PPRow{\PPStageCard[width=fit]{speed}{speed}{$v=d/t$}}
  \PPRow{\PPStageCard[width=fit]{check}{check}{$v$ in km/h; $vt=d$}}
  \TravelEdges
\end{PracticeMap}
For a second journey, $d=150\,\mathrm{km}$ and $t=3\,\mathrm{h}$.
Using $v=d/t$ gives $150/3=50\,\mathrm{km/h}$; multiplying by 3 hours
returns $150\,\mathrm{km}$. The summary records that worked reasoning.
\begin{PracticeMap}[mode=compact]{travel}
  \PPRow{\PPStageCard[width=fit]{given}{given}{$d=150\,\mathrm{km}$; $t=3\,\mathrm{h}$}}
  \PPRow{\PPStageCard[width=fit]{speed}{speed}{$v=d/t=150/3=50\,\mathrm{km/h}$}}
  \PPRow{\PPStageCard[width=fit]{check}{check}{$vt=50(3)=150\,\mathrm{km}$}}
  \TravelEdges
\end{PracticeMap}
\end{document}
~~~

For parallel tariff calculations, show shared F=8 credits and q=12 units once in PPWide. Follow with two PPStageCards in one row, labelled A/B, calculating C_A=8+1.5(12)=26 and C_B=8+2(12)=32 credits. A second two-card row holds corresponding checks; branch from the shared card and connect each case to its check. A comparison, if required, is a wide result card beneath both checks: A costs 6 credits less. Keep the two cases separate until that actual comparison. Three alternatives simply use three aligned slots, provided the mathematics remains readable; no universal three-column layout is implied. A new operation such as subtracting a membership credit uses PPExtension in the family and a labelled card at its logical location.

For a map resembling the positive reference, start with two input cards and two aligned definition cards, then two wide transformation rows. Branch the definitions into those transformations via separate side corridors. Put variable headings in an unboxed row, corresponding formula types in successive aligned card rows, then relevant graphs in aligned unboxed slots and a short interpretation. Derive its columns, representations and graph content from the actual topic; do not copy reference coordinates, branch counts, numbers or probability formulas.

## Compatibility and migration from version 1

The public PPDeclareFamily, PPStage, PPExtension, PracticeProcedure, PPCell, PPShared, PPConnect, PPAnnotation and PPPanel signatures remain available, including old node IDs such as given-shared and model-1. Existing scaffold examples therefore remain valid. PracticeProcedure now adapts its family into **vertical rows**, with numbered cases **across columns**, shared nodes spanning a row, headings inside cards and content-driven heights. PPPanel renders unboxed graph/table content with its step heading. Its argument formerly called lane count is now the number of parallel case columns.

The adapter requires every case in each nonshared stage. Do not mix PPShared and case cells in a stage. For irregular dependencies, several representations within a step, or graphs in additional rows, migrate to PracticeMap and explicit rows/cards; preserve step IDs/headings and the dependency inventory. PPAnnotation becomes an unboxed row after its step; its optional node styles remain local.

Old stage width is accepted but no longer determines layout; use map width, row width and card width. Old lane height and heading height are accepted with deprecation warnings and no fixed-band behavior; replace them with natural content, widths and row gaps. annotation gap sets space after the annotation row. PPConnect defaults change from east→west to south→north: remove obsolete lateral/bend options or set opposing cardinal anchors; use PPRoute for other ports and reroute orthogonally. Custom raw coordinates, stage-heading node names and stage-container styles were not portable API and need migration. The renderer intentionally does not preserve version 1's physical stage rectangles.

Never drop version 2 into an existing source directory without reviewing its consumers and pagination. Existing deployed snapshots stay in use until their document-specific migration is requested.

## Page composition and continuation

Prefer a coherent one-page map at normal reading size. Budget title, diagram, graph labels, notes and navigation together. First improve grouping, card/row widths, line wrapping, spacing and routes. Avoid whole-diagram scaling, tiny fonts, negative spacing and cramped formulas. Each environment is an unbreakable box, so place an intentional page break before it when appropriate.

Split only when needed for legibility at a meaningful mathematical boundary. Label “Part 1 of 2 — continues with …” and “Part 2 of 2 — continues from …”; expose the exact boundary quantities, values and units in both outgoing and incoming cards. Preserve step identities, case order, dependencies and comparison scales. Explicit continuation prevents a missing inter-page arrow from implying a disconnected method. Do not make panel splitting routine.

## Coordination and validation

Caller ownership remains unchanged. [math-legend-highlight](../../math-legend-highlight/SKILL.md) owns role mapping and legend tables; [math-practice-highlights](../../math-practice-highlights/SKILL.md) owns highlight application/toggles and semantic validation. Consult them only for unresolved work in their scope. This asset supplies neutral structure only.

Follow [validation.md](validation.md) for mathematics, rendering, compatibility and enabled/disabled/grayscale checks. Asset changes require isolated representative fixtures; never edit classroom documents for testing.
