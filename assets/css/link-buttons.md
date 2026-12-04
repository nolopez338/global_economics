# Buttons and destination variants

All first-party pages load `button-structure.css` and `../js/button-structure.js`.
Navigation and resource buttons also load `link-buttons.css` and
`../js/link-buttons.js`. No external icon service, icon library or build step is
required. Icons extend the existing local SVG mask collection.

## Structure and accessibility

Every action button and button-styled navigation/resource link presents one
leading decorative icon and one visible label. There are no trailing type badges,
boxed format tags, duplicate arrows or extra category icons. Meaningful format
names and availability information stay in the label.

The structure layer enhances native buttons, existing button-link hooks,
collapsible controls, styled contents navigation, and HTML controls with
`role="button"`. Ordinary inline links, whole-card navigation and SVG graph nodes
retain their presentation. Existing semantic elements, attributes, destinations,
handlers, downloads, loading states, disabled logic and keyboard behavior remain
with their original owners.

Empty CSS generated content makes the local SVG masks decorative in the
accessibility tree. A visible name is provided for formerly icon-only controls,
using their existing accessible names. Accessible-name changes, text replacement,
live insertion, expansion and loading changes are observed. Existing child nodes
are moved into a label without cloning their handlers. Mathematical notation
and meaningful internal arrows remain content. The live compact clock keeps its
drawing and timer nodes when it temporarily becomes an exit control.

Icons are 1.5em with a .55em label gap. Labels wrap, including long unbroken words.
Compact toolbars have room for their visible names; intentional horizontal
scrollers remain scrollable. Existing colors, borders and interaction states
belong to the original variants. Existing focus rules take precedence over the
shared fallback. Hidden controls retain their visibility rules.

## Authoring and dynamic controls

Load structure CSS after page styles and the destination stylesheet:

```html
<link rel="stylesheet" href="../../assets/css/link-buttons.css">
<script src="../../assets/js/link-buttons.js" defer></script>
<link rel="stylesheet" href="../../assets/css/button-structure.css">
<script src="../../assets/js/button-structure.js" defer></script>

<a class="link-button link-button--pdf" href="notes.pdf" download>Download notes</a>
<button type="button">Save changes</button>
```

Use a clear label. Back/previous/return navigation uses a left arrow, next/forward
navigation a right arrow, home navigation a home, and PDF resources a document.
Other actions use their corresponding local icons. For an ambiguous action,
explicitly set an existing icon name such as `data-button-icon="calendar"` or
`data-button-icon="pdf"`. This controls presentation only. Dynamic renderers can
call `ButtonStructure.enhance(control)` or `ButtonStructure.scan(container)` for
immediate enhancement; the observer also handles these changes automatically.

Keep meaningful information in the label rather than adding decorative spans.
For specialized controls, a direct `.button-label` child can retain rich notation
or status text. Do not add a second icon. New pages must load the shared files;
the source coverage check enforces this for all first-party HTML pages.

## Destination classification and palettes

Use `link-button` and exactly one category modifier:

| Modifier | Identity | Default icon |
| --- | --- | --- |
| `link-button--internal` | Inherited navigation theme | Page |
| `link-button--external` | Purple `#6b21a8` | External arrow |
| `link-button--youtube` | Red `#b91c1c` | Play/video |
| `link-button--excel` | Green `#166534` | Spreadsheet |
| `link-button--pdf` | Pale contextual surface | Document |
| `link-button--word` | Indigo `#3730a3` | Document |

Navigation themes remain Grade 10 blue `#1b52a0`, Grade 11 teal `#0b625b`, and
shared slate `#2e4057`. Teacher Light/Dark/Plain modes retain their palettes.

PDF context resolves at the button, in this order:

1. The nearest explicit `--pdf-context-color` or `data-pdf-context` role.
2. The nearest material category's `--material-accent`.
3. The inherited navigation theme, falling back to shared slate.

Roles are `outline`, `slides`, `classroom-activities` and `practice-activities`.
Outline/slides are blue, classroom activities green, and practice orange.
Nested explicit roles survive nested materials and themes. Labels, paths and
filenames never select palettes. PDF foreground, border, hover, active and focus
colors keep the contextual Light/Dark behavior. The document inherits currentColor.

`LinkButtons.enhance(link, siteBase)` classifies opted-in links. Precedence is
recognized document extension, verified category/download filename, YouTube host,
internal webpage, external webpage. Use `data-link-category="pdf"` for verified
extensionless PDF endpoints and generated blobs. Missing term-map destinations
and disabled seminar placeholders retain their existing disabled behavior.
Unsupported source/CSV/ZIP links can still use the shared structure while keeping
their original presentation and destination. Ordinary inline links do not opt in.

## Grade section disclosures

On URLs under `grade10/` and `grade11/`, `button-structure.js` gives section and
subsection controls one leading local `chevron-down.svg` when `aria-expanded` is
`false`, and `chevron-up.svg` when it is `true`. Native section summaries derive
their ARIA state from the parent details element's `open` state. The existing
observer also handles inserted controls and programmatic state changes. Labels,
listeners, destinations and persistence stay with the original section renderer.
Filter menus, criterion popovers, fullscreen and window actions retain their
existing icons, as do all controls outside these grade directories.

## Verification

Run from the repository root, with Playwright on NODE_PATH and Chrome installed
for browser suites:

```text
node --test assets/js/tests/link-buttons.test.cjs
python assets/js/tests/link-buttons-coverage.py
node assets/js/tests/button-structure.browser.cjs
node assets/js/tests/section-chevrons.browser.cjs
node assets/js/tests/link-buttons.browser.cjs
node assets/js/tests/link-buttons.integration.cjs
node assets/js/tests/link-buttons-context.browser.cjs
node teacher/tests/class-view.browser.cjs
git diff --check
```

The browser sweeps cover all 167 first-party HTML pages and representative desktop
and mobile layouts. They assert one icon and label, no supplementary badges,
asset resolution, label fit, disabled/loading updates, live accessible names,
mouse/keyboard activation, generated PDF downloads, theme colors, focus, hover,
active states, reduced motion and enlarged layouts. Screenshots and reports are
saved under ignored `.build/button-structure/` and `.build/link-buttons/` for
visual inspection. Remote requests are blocked: unrelated CDN-dependent teaching
visualizations may report missing D3/MathJax. These suites do not verify remote
resource availability or authentication.
