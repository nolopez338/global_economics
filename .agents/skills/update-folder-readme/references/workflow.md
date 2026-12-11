# Review plan contract

The standard-library helper has two phases. Scan writes a disposable plan under
`.cache/update-folder-readme/<sha256(repository-relative-folder)>/plan.json`.
Only successful commit writes `state.json`. Missing, corrupt or incompatible
state means baseline review. Target identity is repository-relative, so moving
the checkout does not invalidate it. For a repository-root summary, keep the
cache outside the documented folder at
`<system-temp>/update-folder-readme/<sha256(absolute-repository-root)>/`;
moving that checkout requires a fresh baseline. A target inside `.cache` is
unsupported. A helper/schema change or missing cache requires a new baseline;
there is no timestamp-cutoff fallback or migration of unverified cached analyses.
The repository's helper `.cache` directory is omitted from root inventories.

The plan includes input metadata/hashes, directory/child-README membership,
added/content_changed/removed/unchanged reports, cached analyses, and review
keys. Source files use `file:NAME`; folders use `folder:NAME`; consulted sources
use `dep:repository/relative/path`. The output README is never a source input.

Edit only these plan fields:

- `analysis.purpose`: concise one-sentence folder role and intended use.
- `analysis.files.NAME`: `{ "type": "LaTeX", "description": "Defines ….",
  "commands": ["\\Command", "\\Variant"], "sections": [
  {"level": 1, "title": "Exact Unicode heading", "description": "Explains …."}
  ] }`. Empty commands/sections render as `None.`. Levels are source hierarchy,
  not guessed document numbering. Markdown includes explicit headings; LaTeX
  includes repeated and custom section commands. No filename-only guesses.
- `analysis.folders.NAME`: `{ "description": "Provides ….",
  "readme": "README-child.md" }`; use null when absent. Multiple child README
  candidates require inspecting and selecting the summary; do not modify them.
- `analysis.dependencies`: repository-relative path to list of affected owners,
  e.g. `{"book/preamble/sections.tex": ["file:lesson.tex"]}`.
  Include every additional source actually consulted, including child contents,
  the vocabulary example if used, and custom macro definitions. A changed or
  removed dependency invalidates its owners. To register a new dependency,
  rerun scan with repeatable `--dependency PATH=OWNER` arguments **before reading
  it**, then fill the new plan. Carry forward previous edits if still valid.
  This fingerprints dependencies before review and detects concurrent edits.
  Remove unused dependency entries and their input records by rescanning with
  `--drop-dependency PATH` once no descriptions rely on them.
- `verified`: all keys in `review` that you have actually reviewed.
- `conformance`: exact template hash, after checking the full live template.
- `reconciled`: true once any existing/manual README changes are reconciled.

Descriptions and titles are plain text; the renderer escapes Markdown table
content and preserves Unicode. Inline relative Markdown links are supported
in descriptions and validated, including their targets. Use exact public
command names without surrounding backticks; the renderer adds them. Do not
put generated artifact references in any description.

When only metadata changes, hashes permit semantic reuse. A changed dependency
invalidates its owners; membership changes require checking affected summaries.
Folder keys change when immediate child README candidates/content change.
The summary purpose must be reconsidered whenever the plan says
`summary_review`; unchanged analyses may still be reused. Template updates
require conformance review of the complete rendered result. Helper/schema
updates conservatively require a new baseline. Read errors stop scan/commit;
semantic limitations stop certification and must be reported to the user.

Commit prints reviewed/reused input counts (excluding the output README), plus
status/path. It refuses stale plans even for timestamp-preserving content edits
by fully hashing the snapshot again before replacement. If interrupted after
README replacement but before cache commit, the next scan reconciles the output;
the previous cache is never marked current prematurely. Plan files are not
trusted source facts: agent verification remains necessary.

## Target selection

Use `scripts/update_readme.py TARGET [--force]` for scanning and the same
target with `--commit PLAN` for publication. `--root ROOT` overrides Git-root
discovery. Folder targets optionally use `--readme NAME` to choose an immediate
Markdown summary. Explicit Markdown filepaths choose that file even when a
different README exists in its directory. A missing file requires an explicit
filepath (for example `./notes.md`); parents are never created. Existing folders
take precedence over interpreting a bare name as a filename.

Bare Markdown filenames search exact names in normal content directories,
including untracked files. Multiple matches stop with every relative path;
after clarification, `--select PATH` selects one of those matches. Explicit
paths never perform this search, and `--select` is invalid for them. Discovery
excludes skill/configuration internals, caches, dependency directories, and
build/staging directories. A traversal error stops discovery rather than
allowing a falsely unique match. On POSIX, native absolute paths within the
repository are also accepted; a single leading slash otherwise means
repository-relative. Windows absolute paths remain inside the repository.

Folder and child-summary discovery retains case-insensitive `README.md` and
`README-*.md` matching. Arbitrary Markdown filenames are summaries only when
explicitly selected; they do not expand child-summary discovery. A folder with
no conventional candidates may reuse its cached output name after deletion.
When multiple child candidates exist, inspect and select the actual summary;
do not modify them. Additional maintained child contents may be consulted only
as registered dependencies when needed for a supported folder description.

Codes matching `README-(B|W)_G(10|11)_T(1|2|3)_(PA|CA|SL|LE|ER).md`
provide optional context: Book/Webpage, grade, term, and Practice activity,
Classroom activity, Slides, Learning evidence, or Extra resource. Never infer
a destination or substantive contents from these codes alone.

## Publication and template targets

The commit phase renders a complete proposal in memory, validates it, stages it
beside the target, and rechecks inputs and output before publication. New targets
use a Windows no-overwrite rename or POSIX hard link; failure is fatal, with no
overwriting fallback. Existing targets preserve permissions and use atomic
replacement. No-op runs preserve bytes and mtime. Full hashes at commit protect
against timestamp-preserving input edits even when ordinary scanning reuses
metadata. Unsupported or unreadable semantic inputs must be reported rather than
marked verified merely to pass commit checks.

When the explicitly selected output is the live template, the output is not a
source input. Conformance still checks the entire live template; its preserved
prefix is prepended to the validated six-section summary. Its self-entry includes
both control and summary headings. After publication, cache state records the
new template hash, so an unchanged rerun can reuse analyses without repeatedly
requesting template reconciliation. Other outputs never retain the control
prefix. Concurrent template changes invalidate the plan like other controls.
