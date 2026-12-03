# Destination buttons

Use this component for navigation and resource buttons. Keep ordinary inline
links, linked images, whole-card links, calendar cells, and action controls in
their existing presentations. There is no external icon service or build step.

## Shared files and categories

`link-buttons.css` owns layout, colors, six local SVG masks, visible type badges,
interaction states, focus rings, wrapping, and reduced-motion behavior.
`../js/link-buttons.js` owns destination classification and dynamic enhancement.
`theme.css` owns the `--navigation-color` theme token.

| Modifier (always with `link-button`) | Identity | Icon |
| --- | --- | --- |
| `link-button--internal` | Surrounding navigation theme | Page |
| `link-button--external` | Purple `#6b21a8` | External arrow |
| `link-button--youtube` | Red `#b91c1c` | Video/play |
| `link-button--excel` | Green `#166534` | Spreadsheet/X |
| `link-button--pdf` | Burgundy `#831843` | Document/PDF |
| `link-button--word` | Indigo `#3730a3` | Document/W |

The CSS icons have empty generated content and are decorative. Visible badges
identify the category in addition to color and shape. Keep the original,
descriptive link title; use `aria-label` where an icon-only return link needs a
name. Retain meaningful Back arrows. Do not add emoji or a second category icon.

Template fragment placeholders carry `data-link-button` and load the shared
assets. They stay outside the six categories while their URL is `#`; replacing
that URL with a real destination automatically activates the shared classifier.

Internal navigation uses Grade 10 blue (`#1b52a0`), Grade 11 dark teal
(`#0b625b`, chosen for white-text contrast), or shared slate (`#2e4057`). Scoped
theme classes work by inheritance. Seminar bodies use `data-link-theme="shared"`
alongside their existing grade theme: only navigation changes to slate. Five
Grade 11 lessons with `theme-main` use `data-link-theme="grade11"` to give their
navigation the grade identity without changing their lesson styling. Teacher
pages use the shared fallback in Light, Dark, and Plain modes. Dark mode changes
the focus-ring palette; resource colors stay constant. Material headings and
borders retain their instructional colors.

## Static authoring

Load both shared files once, using paths relative to the HTML file. Put the CSS
after page styles so it owns button presentation. Icon URLs are relative to the
shared stylesheet and need no per-page adjustment.

```html
<link rel="stylesheet" href="../../assets/css/link-buttons.css">
<script src="../../assets/js/link-buttons.js" defer></script>

<a class="link-button link-button--internal" href="lesson.html">Open lesson</a>
<a class="link-button link-button--pdf" href="notes.PDF#page=3"
   target="_blank" rel="noopener">Read notes</a>
<a class="link-button link-button--excel" href="register.xlsx"
   download="class-register.xlsx">Download register</a>

<div class="link-button-group">
  <!-- Adjacent buttons wrap with a consistent gap. -->
</div>
```

Use exactly one category modifier. Legacy classes such as `page-link` may remain
as placement or script hooks; they no longer own component presentation. Do not
add page-specific category colors, pseudo-icons, or inline visual overrides.

For verified extensionless documents, declare the type at the link source:

```html
<a class="link-button link-button--word" data-link-category="word"
   href="https://files.example/download?id=123">Edit the report</a>
```

Existing SharePoint PDF links declare `data-link-category="pdf"` based on their
typed `/:b:/` sharing URLs. A SharePoint hostname alone does not identify a PDF;
folders and Word documents must not inherit PDF styling. Update source metadata
if the resource changes type. Missing term-map keys still remove `href` and set
`aria-disabled="true"`. Disabled seminar placeholders are non-focusable spans
with `link-button link-button--internal` and `aria-disabled="true"`.

## Generated links and classification

Prefer classes at rendering time when the destination is known:

```js
const link = document.createElement('a');
link.className = 'materials-button link-button link-button--internal';
link.href = `materials.html?${params}`;
link.textContent = 'Materials';
```

For destinations determined from data, opt in with `link-button` and use the
shared classifier. `LinkButtons.enhance(link, siteBase)` can classify immediately;
the shared observer also handles inserted links and changed destinations,
download filenames, categories, and targets. It is idempotent and does not scan
ordinary links into buttons. It retains an internal `data-link-button` opt-in
marker when a destination temporarily becomes a fragment or unsupported file,
allowing later reclassification. Repeated `start()` calls reuse the observer.

```js
link.className = 'link-button';
link.href = URL.createObjectURL(pdfBlob);
link.download = 'report.pdf'; // Verified filename from the output generator.
link.dataset.linkCategory = 'pdf';
LinkButtons.enhance(link, repositoryBaseURL);
container.append(link);
```

The precedence is recognized document extension (including uppercase and encoded
paths), verified document metadata/download filename, YouTube hostname, repository
webpage, external webpage. Excel includes XLS/XLSX/XLSM/XLSB/XLT/XLTX/XLTM;
Word includes DOC/DOCX/DOCM/DOT/DOTX/DOTM. URL parsing separates paths, queries,
fragments, and hostnames; domain substrings never identify YouTube.

The runtime discovers the local deployment base from its own script URL and also
recognizes the existing published base
`https://nolopez338.github.io/global_economics/`. Same-host URLs outside that
base are external. Extensionless page routes and directories are supported.
Classification does not fetch resources, inspect arbitrary labels, or change
destinations. `mailto:`, `tel:`, fragment links, unsupported extensions, and
untyped blob/download endpoints remain outside the component. Add verified
metadata at an ambiguous download's source instead of guessing. Existing new-tab
links retain their behavior and receive `noopener`. Eighteen PDF links formerly
opened by `collapsible.js` now declare their same new-tab behavior in markup.

## Audit coverage and verification

The repository audit covered 167 first-party HTML pages, 2,751 authored anchors,
shared/inline CSS, JS/MJS renderers, and HTML templates. Vendor code, build output,
temporary work, and hidden agent configuration were excluded.

Static source anchor counts (including pending term-map resources; excluding
the two disabled seminar spans):

| Section | Internal | External | YouTube | Excel | PDF | Word | Pending |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Root | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| Grade 10 | 95 | 1 | 5 | 0 | 118 | 0 | 0 |
| Grade 11 | 66 | 0 | 2 | 0 | 99 | 0 | 0 |
| Seminars | 31 | 0 | 8 | 2 | 34 | 0 | 0 |
| Teacher | 45 | 3 | 4 | 0 | 2 | 0 | 0 |
| General fundamentals | 8 | 1 | 0 | 0 | 7 | 0 | 0 |
| Shared assets/templates | 13 | 0 | 1 | 0 | 3 | 0 | 2 |
| Other and book visualizers | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Other and book pages have no eligible live destination buttons. Word appears in
whole-card links, which retain their card presentation; Word button styling is
verified in temporary local fixtures. Seven existing button hooks target TeX or
Markdown sources and remain outside the six categories. Other ordinary source,
CSV/ZIP, image, and fragment links are also excluded.

One pre-existing return URL in `general_fundamentals/sum_symbol.html`,
`../../grade11/src/G11_T2.html`, resolves outside the repository deployment base.
Its destination is preserved and classified external. No ambiguous in-scope
document buttons remain; no remote resources were requested to classify links.

Run from the repository root:

```text
node --test assets/js/tests/link-buttons.test.cjs
python assets/js/tests/link-buttons-coverage.py
node assets/js/tests/link-buttons.browser.cjs
node assets/js/tests/link-buttons.integration.cjs
git diff --check
```

The browser test requires Playwright on `NODE_PATH` and installed Chrome, matching
the repository's existing browser suites. It serves a temporary local server,
blocks external requests, audits computed categories/icons/contrast across all
pages, and captures desktop/mobile screenshots under ignored
`.build/link-buttons/`. Representative Grade 10, Grade 11, seminars, teacher,
fundamentals, other, and authoring pages exercise six categories, keyboard focus,
long labels, enlarged layouts, and applicable display modes. It also checks
dynamic insertion/reclassification and an actual generated blob PDF download.
Screenshots require human/model inspection in addition to the assertions.

Verified on 2026-12-03: 48 classifier tests passed; the full browser sweep checked
167 pages and 560 rendered buttons with zero coverage, category-color, contrast,
or shared-asset failures. All 46 responsive/theme fixtures passed. Integration
checks passed for template activation, reduced motion, disabled placeholders,
mobile shortcut separation, generated schedule links, and preserved action
dimensions. Source-preservation checks found no unexplained changes among 4,582
original anchor attributes; the 18 materialized new-tab declarations preserve
the former runtime behavior.

Some unrelated teaching visualizations require CDN libraries; with external
requests blocked they report missing D3/MathJax. These do not prevent the button
checks. The tests verify local presentation and behavior, not remote resource
availability or authentication.
