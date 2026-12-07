from pathlib import Path
import difflib

root=Path('.agents/skills')
updates={}
def read(p): return updates.get(p, p.read_text(encoding='utf-8-sig'))
def save(p,s): updates[p]=s

policy='Every structural connector, tree branch and dependency arrow shaft must use only horizontal/vertical segments with crisp 90-degree bends. Read [orthogonal routing](../math-summary-diagrams-home-practice/references/orthogonal-routing.md) when creating or adapting these lines; it covers ports, corridors, crossings and conflicts with essential mathematical geometry. Preserve source and assessment boundaries.'
for name in ['math-summary-diagrams-slides','math-summary-diagrams-home-practice','global-economics-slides','global-economics-home-practice','global-economics-exam','global-economics-exam-solution','global-economics-exam-alternate','global-economics-classroom-activity','global-economics-slides-warm-up','math-practice-highlights','manim-video-creator']:
    p=root/name/'SKILL.md';s=read(p);a=s.index('\n# ');end=s.index('\n',a+1)
    line=policy
    if name=='math-summary-diagrams-home-practice': line=line.replace('../math-summary-diagrams-home-practice/references/','references/')
    if name=='math-practice-highlights': line='When diagram styling changes structural connectors, apply this contract without redesigning graphs or expanding a highlighting-only task. '+line
    if name=='manim-video-creator': line+=' This governs visible structural routes throughout animation, separately from invisible motion trajectories. Report genuine mathematical vector/graph/rotation conflicts rather than distorting them; retain the execution boundary below.'
    save(p,s[:end]+'\n\n'+line+s[end:])

p=root/'math-summary-diagrams-home-practice/references/procedure_diagrams.md';s=read(p).replace('small arrowheads and subtly rounded orthogonal bends','small arrowheads and crisp right-angle bends')
s=s.replace('## Mathematical model and teaching sequence',"Read [orthogonal routing](orthogonal-routing.md) before constructing structural routes. Its strict horizontal/vertical contract governs this reference's visual authority too; do not copy conflicting routes from a source example.\n\n## Mathematical model and teaching sequence")
s=s.replace('version 2.0','version 2.1').replace('Edge between card boundaries, default south → north; empty label {} is allowed.','Orthogonal midpoint-channel edge between opposing cardinal ports, default south → north; empty label {} is allowed. Adjacent unobstructed stages only.')
s=s.replace('Explicit TikZ corridor path between anchors.','Explicit exclusively horizontal/vertical TikZ corridor path between cardinal anchors, with sharp bends.')
a=s.index('The library supplies spacing and anchors,');b=s.index('## Runnable nonprobability example',a)
s=s[:a]+r'''The library supplies spacing and anchors, not obstacle avoidance or pagination. `PPConnect` computes a horizontal midpoint channel for south→north or north→south ports, or a vertical midpoint channel for east→west or west→east ports. All entry, middle and exit segments are axis-aligned even for offset or unequal cards. Use it only when that channel and both port stubs are unobstructed and the target lies in the chosen direction. It rejects other port pairs; same-side feedback and cross-group paths need `PPRoute`. Never restore the old direct `to` behavior or add curved/bend options.

Reserve side corridors and inter-row channels before routing. This west-side example uses a fixed x coordinate outside every intervening card, not an offset from a possibly narrower source:

~~~tex
\PPRoute[ppd/from anchor=west,ppd/to anchor=west]{shared}{second}
  {-- (2mm,0 |- \PPNode{shared}.west) |-}{}
~~~

Use it only when `2mm` lies in a sufficiently wide reserved left corridor and the final horizontal leg has clear entry. A more complex `PPRoute` must list projections/waypoints whose successive points share x or y. Use cardinal anchors, not `south west` or corner ports. Both helpers force sharp corners after local options, but arbitrary `PPRoute`/raw TikZ geometry still needs segment inspection. Remove obsolete `bend left/right`, `out`/`in`, curves and rounded-route styles during migration.

Draw joins only at genuine mathematical combinations. Distinguish an unavoidable crossing with an orthogonal white under-stroke gap/halo and no junction dot; use dots for ambiguous genuine junctions. Explain the distinction and inspect it in grayscale. `ppd/mapping` (dashed) and `ppd/correspondence` (dotted, undirected) remain available with no universal mathematical interpretation. Built-in labels use midway/right on the final path operation; prefer an empty label and a separate positioned node on a reserved straight segment for compound routes. See [the common guide](orthogonal-routing.md) for port, clearance and mathematical-content conflict checks.

'''+s[b:]
s=s.replace('remove obsolete lateral anchors/bend options or explicitly set the intended anchors and reroute','remove obsolete lateral/bend options or set opposing cardinal anchors; use PPRoute for other ports and reroute orthogonally')
save(p,s)

p=root/'math-summary-diagrams-slides/references/process-maps.md';s=read(p)
s=s.replace('## Shared definition, geometry and states',"Read [orthogonal routing](../../math-summary-diagrams-home-practice/references/orthogonal-routing.md) before constructing routes. Its strict axis-aligned, sharp-bend contract takes precedence over conflicting connector styling in the visual reference.\n\n## Shared definition, geometry and states")
s=s.replace('v2 replaces','v2.1 replaces')
s=s.replace('Use ge procedure arrow for dependencies and normal TikZ routes.',r'''Use `GEConnectV[options]{source.south}{target.north}{(channel point)}` for opposing vertical ports and `GEConnectH[options]{source.east}{target.west}{(channel point)}` for opposing horizontal ports. The point supplies the horizontal channel's y or vertical channel's x; reserve it clear of every card, formula, graph, highlight and label. Both helpers use projections for every segment and force sharp bends. They do not check port names or obstacles. For same-side feedback, cross-group paths and line-connected annotations use explicit cardinal anchors and horizontal/vertical waypoints with `ge procedure arrow,sharp corners`. Never use an unchecked direct source-to-target `--`/`to`, diagonal fallback, curved path or rounded bend. Shared trunks/junction dots represent real forks/joins only; distinguish unrelated crossings as in the common guide.''')
s=s.replace(r'\draw[ge procedure arrow] (given.south)--(rule.north);',r'\GEConnectV{given.south}{rule.north}{(0,-1.2)}').replace(r'\draw[ge procedure arrow] (rule.south)--(result.north);',r'\GEConnectV{rule.south}{result.north}{(0,-2.6)}')
save(p,s)

for name,guide in [('math-summary-diagrams-slides','../../math-summary-diagrams-home-practice/references/orthogonal-routing.md'),('math-summary-diagrams-home-practice','orthogonal-routing.md')]:
    p=root/name/'references/validation.md';s=read(p)
    s+='\n## Orthogonal route acceptance\n\nFollow [the shared routing contract]('+guide+') in every case. Inspect every entry, exit, shaft segment, bend, label and arrowhead: only horizontal/vertical structural segments and crisp right angles, with clearance in enabled, disabled and grayscale output. Include sequential, parallel-fork, genuine-join, unequal-card/cross-group, feedback and annotation cases, and distinguish crossings from real junctions. For slides, inspect these routes in the unchanged full/locator/zoom geometry too. Record genuine sloping mathematical graphs as explicit literal-policy conflicts; never staircase them. Automatic source or PDF path checks complement rendered inspection and do not prove obstacle avoidance.\n'
    s=s.replace('Different card widths, direct edges and side-corridor routes','Different card widths, orthogonal midpoint-channel edges and side-corridor routes')
    if name.endswith('slides'):s=s.replace('and home-practice resources retain pre-existing bytes','retain pre-existing bytes; home-practice skill resources may change only within the authorized skill-maintenance scope')
    save(p,s)

for name,file in [('global-economics-slides','references/layout-and-build.md'),('global-economics-home-practice','references/template_home_practice.md')]:
    p=root/name/file;s=read(p)
    s+="\nFor any structural diagram or line-connected annotation, follow [orthogonal routing](../../math-summary-diagrams-home-practice/references/orthogonal-routing.md), including first/last segments and sharp bends. Use the companion's orthogonal helpers; recheck corridors after card-size or highlight changes. Report essential sloping mathematical content conflicts explicitly while preserving its mathematics.\n"
    save(p,s)

for name,file in [('global-economics-slides','beamer_starter.tex'),('global-economics-home-practice','template_home_practice.tex')]:
    p=root/name/'assets'/file;s=read(p)
    save(p,'% Structural connectors: horizontal/vertical segments only, crisp 90-degree bends.\n% Reserve cardinal ports/corridors; no diagonal, curved or rounded fallback.\n% Follow the diagram companion routing guide; report mathematical-graph conflicts.\n'+s)

print('*** Begin Patch')
for p,s in updates.items():
    old=p.read_text(encoding='utf-8-sig')
    diff=list(difflib.unified_diff(old.splitlines(True),s.splitlines(True),n=3))
    if not diff:continue
    print('*** Update File: '+p.as_posix())
    for line in diff[2:]:
        if line.startswith('@@'):print('@@')
        else:print(line,end='')
print('*** End Patch')
