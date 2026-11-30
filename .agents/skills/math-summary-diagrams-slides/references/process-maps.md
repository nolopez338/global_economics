# Process-map construction

Use these patterns with the [canonical inline TikZ helpers](../assets/beamer_process_maps.tex). They are mechanics, not additional lesson content. All examples below are synthetic checks, never an authorization to add exercises to a lesson.

## Plan coverage and timing

Before layout, list source task/subtask → process → logical instructional-frame IDs → dependencies → information known at entry. Include every qualifying process, even inside a subtask. An instructional frame with multiple overlays contributes one node containing its completed content in summaries. Keep a frame shared by nested processes once in each applicable map, not duplicated within a map. Exclude maps themselves from every miniature inventory. Avoid equivalent nested pairs; distinct nested processes can have distinct maps.

For example, sequential `S1 → S2 → S3` requires opening, S1, S2, S3, closing. A parallel process `P1 → {P2,P3} → P4` uses aligned independent branches and a join only at P4. A task with prerequisite subtask A and independent subtasks B/C then combining subtask D has individual pairs for every qualifying multi-frame subtask, followed immediately by one combined map after D's closing summary. Draw A→B and A→C, then B/C→D, not B→C. Single-frame subtasks still contribute their frame nodes to the combined map. A subtask can also contain parallel branches. Do not infer a dependency from adjacent teaching frames. If the whole task is itself a qualifying process, give it a complete opening map too; the final combined task map may also serve as its closing summary when it has matching geometry and coverage, immediately after the last subtask summary.

Record a coverage table in temporary notes: map pair, instructional IDs, opening/closing positions, completed content fragments, hidden-at-entry fields, edges, combined group membership. Inspect timing against everything revealed before that process, not simply against the start of the whole task. If nested pairs interrupt a larger process, its maps still bracket its first and last instructional frames.

## Share mathematics, vary visibility

Define semantic content fragments once, including source text, formulas, substitutions, graphs, tables and interpretations. Use these fragments at full size with explicit space-reserving instructional reveals; miniatures must not replay overlays. Parameterize unknown portions rather than copying complete derivations. An opening placeholder must not contain the actual hidden answer as a caption or diagram label.

```tex
\newif\ifGEMapComplete
% Shared mathematical atoms, also used by full-size instructional content:
\newcommand{\KnownExpression}{3\cdot4}
\newcommand{\ComputedValue}{12}
\newcommand{\ResultField}{%
  \ifGEMapComplete $\ComputedValue$\else [result pending]\fi}
\newcommand{\CalculationContent}{%
  Compute $\KnownExpression$.\par
  Product: \ResultField.}
% Instructional frame: formula, substitution and calculation revealed in order.
% Use \KnownExpression and \ComputedValue there too; GEMapComplete is map-only.
```

For substantial graphs/tables define one renderer with an explicit known/completed state. Preserve axes, data and semantic roles; opening state conceals unknown plotted results with a neutral reserved placeholder, not an informative silhouette. Avoid `\only` or unbounded natural-size boxes that alter geometry. Minipage widths, viewport heights and node anchors remain constant. Miniature interiors may condense wording faithfully, but must retain the frame's substantive representations, not only a heading. Fragile content should use suitable reusable macros rather than verbatim inside node arguments.

## One layout, two states

Copy this companion's `assets/beamer_process_maps.tex` fragment inline into the deck preamble, after its packages, structural colors and semantic renderer. The authoring starter marks the insertion point. Require `tikz`, `adjustbox` and TikZ's `arrows.meta`, `fit`, `backgrounds` libraries; retain inline `GEInk`/`GETeal` or bind them to the caller's established structural colors without inventing mathematical roles. Do not load the skill asset at deck compile time. Existing standalone decks already containing these helpers keep their inline definitions; compare before adapting, avoiding duplicate commands or silent changes to neighboring decks. `\GEProcessNode` accepts ID, coordinate, readable heading, content-viewport width/height and content. It locally fits an 11 cm content fragment to that viewport, preserving aspect ratio. Change the natural fragment width if its own layout requires it; never shrink the whole TikZ picture or navigation labels. Use fixed viewport dimensions for corresponding nodes even if opening placeholders are shorter.

```tex
\newcommand{\CalculationMap}{%
  \begin{tikzpicture}[x=1cm,y=1cm]
    \GEProcessNode{s1}{(0,0)}{1. Set up}{32mm}{17mm}{\SetupContent}
    \GEProcessNode{s2}{(4.5,0)}{2. Calculate}{32mm}{17mm}{\CalculationContent}
    \draw[ge process arrow] (s1.east) -- (s2.west);
  \end{tikzpicture}}
\begin{frame}[t]{Route through the calculation}
  \GEMapCompletefalse\CalculationMap
\end{frame}
% Actual instructional frames here, with their own stable reveal indices.
\begin{frame}[t]{Calculation in review}
  \GEMapCompletetrue\CalculationMap
\end{frame}
```

Use local frame groups or explicit state settings on every map; never let a closing-map switch reveal subsequent instruction. Translate headings and pending labels into the lesson language. Opening/closing maps are normal numbered frames; do not use `noframenumbering`. Nodes' headings are separate opaque readable labels, outside scaled miniatures. Their named anchors (`s1-heading`) also belong in group bounds.

## Branches and combined task maps

Position by the dependency graph first. Reuse the same node IDs, headings and fragment calls in combined maps (or factor them into reusable subtask node macros); preserve relative branch order and connections. Combined placement can translate/compact the individual groups while keeping clear correspondence. Choose efficient rows/columns to retain all nodes on one frame. Explicitly route inter-group edges through free corridors; background padding and headings also need clearance.

Normally arrange stages left to right, or top to bottom when useful. Number steps consistently while distinguishing teaching order from dependency. Keep consistent miniature sizes where practical, aligned rows/columns, balanced spacing and generous branch separation. Draw actual sequential dependencies; align independent branches, split from shared prerequisites and join only where results combine. Label conditional alternatives and feedback only when source-supported; alternatives must not look jointly required. Combined maps retain both within-subtask and between-subtask dependencies.

Keep backgrounds behind nodes and connectors. For dense maps simplify redundant miniature framing and shorten outer headings before reducing navigation labels. Preserve every required node on one combined frame without clipping or overlapping groups. Tiny text and local scaling are allowed only inside miniature content; step IDs, headings, navigation and connector labels remain readable at presentation distance. This exception does not apply to instructional frames, opening legends or printable practice diagrams.

```tex
% Nodes a1,a2 (subtask A) and b1,b2 (subtask B) already placed.
% B's node content is still individual instructional-frame content.
\begin{scope}[on background layer]
  \node[ge process group,fit=(a1)(a1-heading)(a2)(a2-heading)] (groupA) {};
  \node[ge process group,fit=(b1)(b1-heading)(b2)(b2-heading)] (groupB) {};
\end{scope}
\node[ge process heading] at (groupA.north west) {Subtask A};
\node[ge process heading] at (groupB.north west) {Subtask B};
% Actual prerequisite only; label when it clarifies the dependency.
\draw[ge process arrow] (a2.east) -- (b1.west);
```

The companion asset sets `fill opacity=0.20`, `draw opacity=1`, `text opacity=1` on the group background. Never set `opacity=.20` on a group scope or picture. Contents/arrows remain on the main layer and opaque. Group headings need additional reserved space above the fit boundary. Use teal/ink structural colors without redefining mathematical roles. Miniature semantic highlights continue to use the resolved consolidated mapping and its enabled/disabled behavior.

For downward edges, terminate at a clear heading entry anchor (for example `a2-heading.north`) or route into the box from a free side; never draw a vertical arrow through its external heading. For forks, route each edge from its actual prerequisite to its branch entry. For joins, use distinct target entry points or an explicit merge coordinate with clear arrowheads; avoid arrows through another branch or group heading. A conditional fork needs labels that show alternatives, not a required parallel pair. Iterative feedback requires source support and an unobstructed return corridor.

## Validate the system and each deck

When modifying helpers, compile isolated temporary cases for (1) a sequence, (2) a parallel fork with a later join, (3) several subtasks including a parallel relationship. Exercise shared full-size content, concealed opening states, completed closing states, immediate pair placement and a combined map retaining all nodes. Compile twice until totals settle, inspect logs, render and inspect each map and representative instructional overlays. Compare geometry between each opening/closing pair. Check the entire diagram including entry and exit at node boundaries: boxes, arrows, arrowheads, labels and surrounding content must remain clearly separated. Check substantive miniature fidelity, answer timing, group opacity in code, background layering, padding, fit/clipping, overlaps, connector routing and navigation readability at normal presentation size. Check disabled highlights and grayscale using the caller's semantic mapping and delivered toggle setting. These checks supplement, not replace, source/mathematical validation; synthetic fixtures cannot establish fidelity for a real lesson.
