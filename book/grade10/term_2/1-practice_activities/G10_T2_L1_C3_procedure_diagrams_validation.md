# C3 procedure-diagram update — 2026-12-07

## Scope and inventory

Target: `G10_T2_L1_C3_practice_activity.tex` and its matching PDF. The starting
source already contained 16 actual-data maps: Task 1 and Task 2 for two
introductory examples, four general worked problems and two advanced worked
problems. Two additional procedure-section invocations repeated Example 1's
numerical maps. Those two invocations now select genuine symbolic maps. No
additional worked answers or independent-exercise solutions were introduced.

The original helpers were local `c3card`, `c3flow`, `c3arrow`,
`CThreeDistributionPair`, `CThreeExpectationGraph`, `CThreeGraphReading` and the
scenario-specific `CThreeModel…` / `CThreeExpect…` macros. The selected
`CThreeIntroOneSpacedDiagram`, rather than its unused fallback duplicate, is the
retained visual reference. The duplicate fallback drawing was removed while
preserving the public wrapper and optional selection argument.

The existing shared snapshots `practice_procedure_diagrams.tex` (v1) and
`practice_procedure_diagrams_v2.tex` (v2) were inspected and left unchanged.
The current canonical v2.1 neutral library was copied byte-for-byte into
`c3_support/practice_procedure_diagrams.tex`; only this document inputs it.
`c3_support/symbolic_maps.tex` supplies the two local families and symbolic maps.
The inherited article/exam preambles, highlight renderer, palette, registry,
legend, notation reference and navigation definitions remain shared and unchanged.

## Families, stages and dependencies

| Family | Stages and cases | Dependency meaning |
| --- | --- | --- |
| Binary model / induced distributions | Shared observation and event/complement → indicator values → each monetary transformation; aligned indicator and monetary CDF/PMF representations, paired graphs, endpoint supports and loss events | State branches feed each transformation. Value transformations retain the corresponding probabilities; CDF heights are not transformed. The CDF and PMF correspondence trunks fork to the monetary representations. |
| Individual expectation / break-even | Shared probability inputs → weighted expectation formula → each alternative's affine formula; parallel initial evaluation and exact root calculation → strict sign intervals → graph and checks | Initial expectation is a separate evaluation, not an input to solving the root. Each root and sign analysis belongs to its own alternative. No ranking or independence assumption is added. |

The two introductory examples and four general problems each have two monetary
alternatives. The two advanced problems each have three. Increasing and decreasing
transformations and expectation slopes retain their original case identities.
The new symbolic maps use the established semantic roles and normal document-size
type. Existing actual-data diagrams retain their original type and mathematical
content; no whole-diagram scaling was introduced.

## Placement coverage and navigation

Every actual-data summary remains after the corresponding worked reasoning and
before its `secInicio` return navigation. The table gives exact stable source
anchors, rather than depending on pagination.

| Context | Task 1 anchor / retained map | Task 2 anchor / retained map |
| --- | --- | --- |
| Campus art-print stall | `sol:c3-intro-one-model` / `CThreeModelIntroOne[CThreeIntroOneSpacedDiagram]` | `sol:c3-intro-one-decision` / `CThreeExpectIntroOne` |
| Freelance livestream work | `sol:c3-intro-two-model` / `CThreeModelIntroTwo` | `sol:c3-intro-two-decision` / `CThreeExpectIntroTwo` |
| Campus sticker sales | `sol:c3-inventory-model` / `CThreeModelInventory` | `sol:c3-inventory-decision` / `CThreeExpectInventory` |
| Campus fair / online CV workshop | `sol:c3-coffee-model` / `CThreeModelCoffee` | `sol:c3-coffee-decision` / `CThreeExpectCoffee` |
| Freelance digital projects | `sol:c3-energy-model` / `CThreeModelEnergy` | `sol:c3-energy-decision` / `CThreeExpectEnergy` |
| Graduation photography | `sol:c3-manufacturing-model` / `CThreeModelManufacturing` | `sol:c3-manufacturing-decision` / `CThreeExpectManufacturing` |
| Campus concert | `sol:c3-restaurant-model` / `CThreeModelRestaurant` | `sol:c3-restaurant-decision` / `CThreeExpectRestaurant` |
| Student fitness sessions | `sol:c3-agriculture-model` / `CThreeModelAgriculture` | `sol:c3-agriculture-decision` / `CThreeExpectAgriculture` |

Within `sec:t2-c3-notation`, each symbolic map follows its corresponding reusable
written procedure. `map:c3-symbolic-model` links to both introductory Task 1
explanations; `map:c3-symbolic-expectation` links to both introductory Task 2
explanations. Each returns to the notation/procedure section. Existing source
labels, criteria, numbered sections, task links and return-navigation arguments
were preserved.

## Routing changes

All C3 structural styles now force sharp corners and miter joins. State routes
leave west/east cardinal ports, use reserved exterior vertical corridors and
enter the transformation's west/east ports horizontally. Model outputs leave
south ports and use nested return corridors beneath/outside intervening cards.
The shorter exit stub stays between adjacent transformation-card borders. The
three-alternative maps reserve more room before their distribution rows.

Curved PMF-to-CDF annotation leaders were replaced by explicit horizontal/vertical
paths, offset from mathematical stems, endpoints and labels. Actual state and
distribution forks have neutral junction dots. Nested model-output corridors
avoid unrelated crossings. Existing graph axes remain distinct from annotation
leaders; no junction dot is assigned to their crossings. The symbolic root route
uses a channel below the taller initial-evaluation card. In the photography map,
the indicator row was lowered 3 mm so the wrapped event card leaves space for
the complete vertical shaft and arrowhead.

## Mathematical and source checks

The complete document body is byte-identical to the starting source after
normalizing only the two intended numerical-to-symbolic macro replacements.
All original label declarations and all 18 expectation-graph argument sets are
unchanged. Exact rational checks independently confirmed every affine slope,
initial expectation, root, endpoint payoff and probability total. PMF/CDF values,
threshold order, loss-event identities and strict sign directions were compared
with the written source and rendered maps. Monetary values remain in USD;
indicators and probabilities remain unitless.

## Validation evidence

Task-owned builds, logs, images and machine-readable reports are under
`tmp/g10-c3-orthogonal-review/`. Existing reusable validators were used; no new
general-purpose validation code or skill changes were needed.

- The canonical native fixtures compiled until references settled in enabled and
  disabled modes. Each four-page fixture was inspected in enabled, disabled and
  grayscale form. Coverage includes sequence, unequal cards, fork, genuine join,
  exterior feedback, lateral ports and crossing versus junction. Each fixture's
  PDF audit found 64 canonical shaft segments and zero diagonal/curve violations.
- The actual document's disabled build settled at 67 pages. All pages were
  reviewed using numbered contact sheets; all 18 diagram pages were also opened
  at reading resolution with Poppler. Its 656 canonical shaft segments passed the
  PDF path audit, including entry and exit segments. Navigation inspection found
  no invalid internal destinations or aux/page bindings.
- The delivered enabled PDF settled at 68 pages. Its final log and the disabled
  final log contain no LaTeX/package warnings, overflow/underflow diagnostics,
  missing-glyph reports or unresolved references. The delivered toggle remains
  enabled.
- Every enabled page was reviewed in numbered contact sheets. All 18 diagrams
  were opened at reading resolution in enabled, disabled and grayscale form.
  Enabled/grayscale diagram pages are 5, 7, 9, 11, 18, 20, 24, 27, 31, 34, 38,
  41, 45, 48, 53, 57, 63 and 67. Disabled diagram pages are identical through
  page 57; its last two diagrams occur on pages 62 and 66. Poppler supplied an
  independent reading-resolution check; the final photography map was inspected
  at 150 dpi in enabled and grayscale output and at 110 dpi disabled.
- Final enabled and disabled PDF path audits each found 264 canonical connector
  strokes, 656 shaft segments and zero diagonal/curve violations. The audit checks
  transformed paths, including entry and exit segments; filled arrowheads,
  cardinal-port clearance, labels, highlights and crossing/junction semantics
  were checked visually. Mathematical graph strokes and card borders are outside
  that palette-based shaft audit.
- Both final variants passed inspection of all 263 internal links and aux/page
  bindings. The enabled PDF has 165 named destinations; the disabled PDF has 164.
  Their different natural pagination does not remove content or navigation.
- After the last 3 mm clearance repair, every page of both PDFs was rendered and
  compared with its previously reviewed version at 110 dpi and zero tolerance.
  Only page 45 changed in each variant; all other pages are pixel-identical.
  The repaired page was re-inspected in all three modes. The comparison helper's
  nonzero exit means the expected changed page, rather than a build failure.
- This task changed no neighboring sources, PDFs or shared helpers. A late
  hash snapshot detected concurrent C1/C2 work elsewhere in the directory; those
  files were left alone. Both pre-existing shared renderer snapshots remain
  unchanged; C3 support is private to this document.

## Changed delivery files

- `G10_T2_L1_C3_practice_activity.tex`: routing and symbolic-map integration.
- `G10_T2_L1_C3_practice_activity.pdf`: matching, inspected 68-page enabled PDF.
- `c3_support/practice_procedure_diagrams.tex`: unmodified canonical v2.1 snapshot.
- `c3_support/symbolic_maps.tex`: C3 family identities and two symbolic maps.
- `G10_T2_L1_C3_procedure_diagrams_validation.md`: inventory and verification record.

No structural-routing conflicts or unperformed required checks remain. The
mathematical-geometry qualification below is intentional and disclosed.

## Mathematical geometry conflict

The 18 affine expectation graphs are genuinely sloping mathematical lines,
including decreasing lines. Their endpoint data, slopes, roots and initial-value
markers were preserved. They were never staircased, rotated or replaced by
structural routes. `tmp/g10-c3-orthogonal-review/graph-conflict/graph-conflict.pdf`
isolates an authentic example, `g_1(p)=-20+80p`, for inspection. These lines
(and the matching positive-region shading boundaries) would conflict with a
literal prohibition on all sloping mathematical geometry. The requested strict
orthogonal rule is satisfied by structural connector shafts and leaders; the
authentic mathematical geometry is explicitly retained and disclosed.
