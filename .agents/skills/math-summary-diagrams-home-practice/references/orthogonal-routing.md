# Orthogonal structural routing

Read this guide whenever creating or substantively adapting mathematical diagram connectors, procedure trees, process maps or dependency diagrams, including line-connected annotations. It governs structural routes in printable, slide and animated output; it does not change source selection, diagram coverage, assessment boundaries, semantic roles or reveal rules.

## Routing contract

Every connector, tree branch, dependency arrow shaft and structural connecting line consists exclusively of horizontal and vertical segments: directions 0°, 90°, 180° or 270°. Use crisp right-angle bends. No diagonals, sloped shortcuts or fallback segments, curved connectors, rounded bends, spline edges or curved crossover bridges. This includes sequential edges, forks, joins, cross-group routes, feedback and annotation leaders. Neutral cards and highlight markers may retain their own corner styling; connector paths must use sharp corners independently.

Preserve actual dependencies and meaningful reading order. A layout inconvenience never licenses a new mathematical dependency, a false join, an omitted branch or a sloped fallback. If a source figure must be reproduced exactly and its structural routing conflicts, report the conflict rather than silently changing the source contract.

## Plan before drawing

1. Inventory directed edges and identify real forks/joins separately from comparisons and unrelated crossings. Lay out complete cards, formulas, graphs, highlights and labels before allocating routes. Opening and completed slide states use the same completed-size geometry.
2. Choose cardinal ports: south→north for downward stages, east→west for lateral stages, and appropriate same-side ports for exterior feedback. Leave each port normally to its boundary: vertical at north/south, horizontal at east/west. Avoid corner/center ports that hide a diagonal entry or run along a border.
3. Reserve inter-row horizontal channels and inter-column/exterior vertical corridors. Budget stroke, arrowhead, label and highlight padding as well as the centerline. Use the widest/tallest intervening objects, not just the source width. Increase spacing or add waypoints rather than cutting through an obstacle.
4. Route each complete edge, including first and last segments. A downward dogleg is source → (source x, channel y) → (target x, channel y) → target. A same-side feedback path needs an exterior corridor, with horizontal departures/arrivals at west/east ports. Use multiple corridors to pass groups without clipping their contents. Verify every explicit waypoint pair shares x or y.
5. Keep labels on an identified straight segment in reserved whitespace, clear of bends and arrowheads. Prefer separate positioned labels to automatic midpoint placement on a compound path. Keep case identities and arrow meanings explicit without encoding them only in color.
6. Share a trunk only for an intended fork or join. Use a small neutral junction dot when the meeting could be mistaken for a crossing. Unrelated routes crossing at right angles have no dot; separate them spatially when feasible, or use a small white under-stroke gap/halo with the uninterrupted route drawn last. The halo has the same orthogonal centerline, never a curved bridge. Explain an unavoidable crossover locally and inspect it in grayscale.

## Native mechanics

In TikZ, use cardinal anchors, projection coordinates `(a |- b)` / `(a -| b)`, `|-`, `-|`, and explicit horizontal/vertical waypoints. A plain `--` or `to` from source to target is safe only after proving the endpoints share x or y; prefer the supplied orthogonal helpers even for apparently aligned cards. `|-` alone guarantees axis-aligned segments but may leave/enter on the wrong side or cross a card: deliberate ports and corridors remain necessary. Prohibit `bend left/right`, `out`/`in`, `controls`, `edge path` curves and `rounded corners` on connectors; set `sharp corners` after any inherited options. Graph plotting commands are a separate mathematical-content audit, not evidence of a structural routing violation.

The printable library's `PPConnect` uses a midpoint channel between opposing cardinal ports, never a diagonal direct `to`. It is for adjacent unobstructed stages. Use `PPRoute` with explicit projections/waypoints for obstacles, same-side ports, cross-group routes or feedback. The [printable API guide](procedure_diagrams.md) specifies port restrictions. The slide helper supplies `GEConnectV` and `GEConnectH`, each with an explicit corridor point, in the [slide guide](../../math-summary-diagrams-slides/references/process-maps.md). Neither helper performs obstacle avoidance or validates arbitrary raw TikZ paths.

For other native formats, use their orthogonal/elbow routing only with sharp bends and fixed waypoints. Inspect actual entry/exit geometry after layout changes; a tool's “orthogonal” setting is not proof. In Manim, construct structural paths from axis-aligned corner points with miter joins; re-route from current bounds when needed. Do not smooth the path or rotate it to an arbitrary angle during animation. Inspect intermediate frames as well as holds. An invisible object-motion trajectory is not a visible structural connector.

## Mathematical-content conflict

A sloping function graph, geometric side, tangent, vector, rotation or value-driven mathematical arrow may require a non-cardinal direction or curve. Identify its mathematical role and report the conflict with a literal prohibition on diagonal/curved lines; do not turn it into a staircase, alter data/axes, rotate the mathematics, omit it, or silently invent an exemption. Keep the authentic mathematical representation in an isolated validation case and explicitly disclose the unresolved literal conflict. If delivery depends on resolving that conflict, obtain the user's decision at that boundary. Apply the strict routing contract to all structural connectors meanwhile.

## Acceptance evidence

Compile isolated native cases for a sequence, parallel fork, genuine join, unequal card sizes with cross-group routing, and supported feedback/annotation paths. Exercise crossings separately from junctions. For Beamer, include opening/completed full/locator/zoom views from one definition, with complete route coverage across overlapping windows. Use actual starter/renderer integration in representative cases, without rebuilding lessons or deployed support files.

Inspect every segment from exit to entry in enabled, disabled and grayscale renders. Check cardinal direction, sharp bends, boundary-normal ports, clearance from cards/formulas/graphs/highlights, arrowheads, labels, explicit crossing/junction semantics and faithful dependencies. Source checks and PDF path extraction can help detect diagonal segments or Bézier operators in structural strokes; neither proves obstacle clearance, mathematical fidelity or readability. Record the files/pages inspected, actual automated checks, repairs, mathematical conflicts and any unavailable checks. See each diagram skill's validation guide for its additional coverage and portability invariants.
