# Global Economics Study Resources

This repository contains a static browser-based study hub, teacher schedule
pages and authoring utilities, and LaTeX teaching materials grouped by grade,
term, and topic.
There is no repository-wide build step.

## Entry points

- `index.html` is the student-facing navigation root. Grade hubs are
  `grade10/index.html` and `grade11/index.html`.
- `teacher/schedule.html` is the main teacher schedule page. See
  [`teacher/README.md`](teacher/README.md) before editing schedule data.
- `assets/interactive/index.html` opens the browser-only interactive assessment
  authoring tools.
- [`book/README.md`](book/README.md) describes the LaTeX collection and its
  authoring skills. Its documented lifecycle status remains unconfirmed.
- `general_fundamentals/index.html` collects shared mathematical references and
  lessons; `seminars/index.html` opens the seminar hub.
- [`teacher/tools/index.html`](teacher/tools/index.html) opens Teacher Tools;
  see its [local guide](teacher/tools/README.md) for application requirements.
- [`other/README.md`](other/README.md) identifies standalone and experimental
  pages that are not linked from the student hub.

Serve the checkout from its root when using tools that call `fetch()`:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/`. The production host and deployment process
are not documented in this repository.

## Deterministic validation

```bash
node other/cambridge/validate_grade3_heatmap_data.js
```

The command validates the colocated Cambridge heatmap data and dashboard
safeguards. Schedule source/data checks, generation commands, and Node.js
requirements are documented in [`teacher/authoring/README.md`](teacher/authoring/README.md).
Application-specific requirements and checks are documented in
[`teacher/tools/README.md`](teacher/tools/README.md).

## Content and dependency boundaries

- `assets/`, `grade10/`, `grade11/`, and the HTML below `teacher/` are published
  or publishable static files. No bundler is required.
- `teacher/authoring/` and `book/` are source areas. Files under
  `teacher/assets/js/` that carry an `AUTO-GENERATED FILE` header are generated
  runtime inputs and should not be edited manually.
- `.gitignore` excludes common LaTeX auxiliary output and selected browser QA
  artifacts. It does not ignore all PDFs; the checkout also contains reference
  documents, submissions, and compiled teaching materials.
- Keep the LaTeX collection's preambles, images, and activity datasets local to
  the collection. Do not introduce cross-year imports.
- Workbooks under `teacher/tools/2026-02-19-results/` are externally supplied
  inputs. Their retention and privacy status is not documented; do not move,
  delete, or expose their contents without authorization.
- `other/Test Basic/` and `other/Test Codex/` are currently empty. Their local
  README describes their historical use for manual browser experiments and
  leaves publication status unconfirmed.

Browser pages load selected third-party libraries from CDNs, including MathJax,
D3, jsPDF, QRCode.js, and SheetJS. Those features require network access unless
the browser has cached the dependency. Teaching-resource links may also point
to access-controlled external services; deterministic validation intentionally
does not request them.

## Destination buttons

Navigation and resource buttons use the shared `link-button` component with one
modifier for internal pages, external pages, YouTube, Excel, PDF, or Word.
See [the component guide](assets/css/link-buttons.md) for static and generated
examples, theme behavior, migration coverage, and validation commands.

## Repository Structure

[Repository map](REPOSITORY_MAP.md)

The map contains the complete eligible directory tree, including hidden
configuration and empty directories, with its exclusions documented separately.
The map inventories paths; per-file source-review progress is recorded in
`.readme-state.json`.

Last updated: 2026-12-08 19:32:14 UTC
