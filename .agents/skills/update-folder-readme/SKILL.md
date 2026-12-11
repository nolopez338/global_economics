---
name: update-folder-readme
description: Create or incrementally update one Global Economics directory summary from a folder, Markdown filepath, or exact filename, using the live template and cached, verified source analyses.
---

# Update Folder README

Accept one folder or Markdown target, absolute or relative to the repository
root, with optional `--force` for full hashing and semantic review:

```text
$update-folder-readme book/grade10/term_1/1-practice_activities
$update-folder-readme README-B_G11_T2_PA.md
$update-folder-readme "teacher/assets/css/folder notes.markdown"
$update-folder-readme book/preamble/template_README.md
```

For a folder, preserve its existing `README.md` or `README-*.md` summary name;
otherwise create `README.md`. Inspect multiple candidates and select the clearly
identifiable summary with `--readme NAME`; ask only when genuinely ambiguous.
An explicit Markdown filepath selects that exact summary regardless of its name,
or creates it when missing; its parent must already exist. A bare Markdown
filename triggers exact discovery, including untracked content. No match requires
an explicit creation filepath. Multiple matches require listing all paths and
asking for a selection, then rerunning with `--select repository/relative/path`.

Accept either slash style and `.md`/`.markdown` case insensitively. Relative paths
and a single leading slash or backslash are repository-relative. Reject escapes,
`..`, drive-relative/UNC paths, invalid portable components, extra positional
arguments, and symlink/junction traversal. Explicit paths bypass discovery;
discovery skips Git internals, caches, dependencies, and build directories and
reports traversal failures. See [target details](references/workflow.md#target-selection)
for filename context and child-summary discovery.

Change only the selected summary and its helper cache. Never modify source
documents or child READMEs. The live template may change only when explicitly
selected as a Markdown target, under the prefix-preservation rule below.

## Workflow

1. Read **the live** `book/preamble/template_README.md` on every invocation;
   it is authoritative and must already exist. Read the selected summary when
   present. The Grade 10 Term 1 practice README is a vocabulary/content example,
   not a structural authority; do not copy its omissions or stale claims.
2. From the repository root run
   `python .agents/skills/update-folder-readme/scripts/update_readme.py TARGET`.
   The helper also runs from any repository directory, or with `--root ROOT`.
   It prints the plan path, change report, and review requirements. Read the
   plan and follow [the review contract](references/workflow.md).
3. Review only `review` inputs and affected folder summaries. A baseline or
   `--force` requires all inputs, regardless of age. A template change requires
   full conformance review but permits reuse of valid source analyses. A manual
   edit or missing output requires reconciliation. Reuse unchanged semantic
   analyses; source eligibility is based on cached changes, never the summary's
   timestamp. Metadata screening uses nanosecond mtime and size; `--force` also
   detects timestamp-preserving edits.
4. Fill `analysis` with verified, concise English descriptions useful to agents
   navigating the repository: concrete contents, purpose, and when to consult
   them. Include public definitions with aliases/variants and every explicit
   heading in source order and hierarchy. Imports and uses are not definitions;
   filenames alone do not establish contents. Inspect custom LaTeX section
   definitions and register consulted sources as dependencies **before reading
   them**. Inspect immediate child READMEs for folder descriptions; when absent,
   inspect sufficient maintained content and register dependencies. Do not
   perform a general recursive audit. Inspect eligible binary assets with an
   appropriate viewer. Report unsupported, unreadable, ambiguous, or incomplete
   inputs; never certify incomplete analyses. Mark only actual reviews in
   `verified`, set `conformance` to the template hash after checking every live
   instruction, and set `reconciled` true after reconciling manual output edits.
5. Commit with
   `python .agents/skills/update-folder-readme/scripts/update_readme.py TARGET --commit PLAN`.
   Use the same selection options. The helper validates inventories, ordering,
   links, exclusions, placeholders, structure, and concurrent edits; writes
   changed bytes atomically; and commits verified cache state last. Creation
   never overwrites a concurrent target. If inputs change, rescan and retry at
   most twice, then report the conflict. If a live rendering rule is unsupported,
   adapt and test the helper before committing; never silently override it.

Follow the live template's six sections: Purpose, Files, Folders, Directory
Structure, Public Commands, and Document Sections, under `# Directory Summary`.
Derive the summary's own entry from its final six sections, using its actual
filename and without recursively summarizing the inventory. Preserve Unicode
headings, repetitions, and hierarchy. Use relative forward-slash links and
consistent file ordering across tables and tree. Apply live exclusions everywhere,
including tracked artifacts and old descriptions. Do not include helper cache or
staging files. An unchanged rerun must reuse analyses and preserve summary bytes
and mtime.

## Updating the live template

Only an explicit selection of `book/preamble/template_README.md` authorizes
updating it. Preserve every byte before the first standalone `# Directory
Summary` line, including the instruction prefix and `## Output Template` heading.
Stop if this boundary is missing. Replace only its directory summary, describing
its own directory. Its self-description must explain both roles, and its section
inventory must include the control headings followed by the summary headings in
actual order and hierarchy. Normal summaries omit this prefix. This is the
specific exception to the template's instruction to omit authoring rules.

Finish with `created`, `updated`, or `already current`, the repository-relative
summary path, reviewed versus reused input counts, and material limitations.
Identify unreviewed required inputs and conflicts; if saving stopped, say so.
