---
name: clean_repo
description: Perform a fast, read-only repository cleanup audit, present evidence-based deletion and review candidates, and remove only exact items approved through two separate human decisions. Use for temporary, abandoned development, or obsolete test artifacts while protecting maintained resources.
---

# clean_repo

Identify disposable temporary files, abandoned development artifacts, and obsolete test artifacts while protecting repository functioning, published resources, source material, and maintained tests. **“Ready to delete” is a recommendation requiring approval, never permission to delete automatically.**

Follow: audit → A decision → A action → B review decision → B action → report. Never delete in the audit turn. A general cleanup request does not bypass either approval gate.

## STEP 1 — Fast, read-only audit

Start immediately without preliminary questions unless the repository root is ambiguous. Aim to finish the initial audit in roughly 60 seconds. This is a best-effort budget: report incomplete checks and lower confidence instead of expanding into a comprehensive audit.

Use cheap, targeted checks:

- Read applicable `AGENTS.md`, root documentation, ignore rules, and relevant cleanup/build scripts; read scripts without executing them.
- Inspect Git status and inventory tracked, untracked, and ignored candidates. Prefer `rg --files` and targeted searches before broader enumeration; include hidden/ignored paths selectively when relevant.
- Focus on temporary/build directories, compiler intermediates, caches, logs, backup copies, scratch exports, and apparent experiments. Read relevant local documentation and candidate contents only as needed to establish their role.
- Search likely consumers and build/configuration files for references, including hidden authoring and skill resources when relevant. Consider HTML links, scripts, stylesheets, fetch paths, datasets, LaTeX inputs/includes, images, bibliography resources, build scripts, and skill resources. Account for relative paths and indirect loading where apparent; absence of search hits is not proof of safety.
- For each listed file, retain an audit baseline: exact path, file identity/type, approximate size, modification metadata, Git status, and a content fingerprint suitable for detecting changes. Bound fingerprint work to shortlisted files. If establishing a baseline would exceed the budget, disclose the gap and defer deletion until an updated read-only assessment is presented and approved.

Do not compile LaTeX, run full test suites, launch browsers, install packages, access the network, or perform exhaustive dependency analysis during this audit.

### Classification

**A — Ready to delete:** Require positive evidence that a file is disposable or reproducible, plus targeted checks revealing no required use. Documented compiler intermediates, stale diagnostic logs, disposable caches, or clearly identified scratch outputs can qualify. Explain the evidence. A filename pattern, ignored status, age, or lack of search results alone is insufficient; reproducibility does not override publication or retention needs.

**B — Ready for review:** Use for plausible candidates whose purpose, dependencies, reproducibility, ownership, or retention requirements remain unresolved. State exactly what the human must review before approving deletion.

Keep clearly required files out of both lists. An empty list is valid; never invent cleanup opportunities.

### Protection rules

- Preserve required source, configuration, lockfiles, data, images, fonts, bibliography files, and authoring resources.
- Do not treat maintained tests, fixtures, validators, or test utilities as disposable merely because runtime does not require them. Establish obsolescence before recommending removal.
- Generated files may be runtime inputs or published deliverables. PDFs may be teaching resources or published outputs; regeneration alone does not justify deletion.
- Files in `tmp/`, `.build/`, and test-named directories may contain unique work. Inspect their role. Ignored and untracked files may also be valuable.
- Treat modified tracked files and unique untracked source material as B candidates at most.
- Skip active lock files and outputs that appear in use.
- Exclude repository internals, external paths, submodule contents, symlinks/junctions, and their targets. Do not traverse links to discover cleanup candidates.

### Repository-specific attention

Verify the live repository before relying on documentation. Pay particular attention to:

- Static HTML pages and their JavaScript, CSS, datasets, and linked PDFs.
- LaTeX sources and included resources; generated JavaScript used as runtime input.
- Maintained tests under teacher tools and authoring areas.
- Manual browser experiments with unclear publication status.
- Externally supplied workbooks and student-related inputs with undocumented retention requirements.
- Unique source files inside `tmp/` and `.build/`.

## STEP 2 — Present findings and pause

Present two separate tables titled **Ready to delete** and **Ready for review**, with stable IDs `A1`, `A2`, … and `B1`, `B2`, … . Include these columns:

| ID | Exact repository-relative path | Approx. size | Git status | Supporting evidence | Unresolved question / manual check |
| --- | --- | --- | --- | --- | --- |

The final column is required for B; it can be omitted for A. Show empty lists explicitly. Keep output compact. Group files only if every exact member is enumerated and shares the justification. Do not target an entire directory because some contents are disposable.

Summarize counts and approximate space by list, distinguishing A's recommended reclaimable space from B's conditional space. State material limitations and incomplete checks; never claim all dependencies were checked.

When A contains candidates, ask only:

> Which Ready to delete items should I remove? Reply ‘delete A1, A2’, ‘delete all A’, or ‘skip A’. The B items will receive a separate review step.

**Stop and wait. Delete nothing in this turn.** If A is empty, say so and proceed directly to STEP 4's review decision, still without deletion.

## STEP 3 — Execute the first approved batch

Interpret approval only against the displayed A list. It covers selected, previously listed items only. Do not infer approval from ambiguity or treat “delete everything” as authorization to merge stages; clarify the current stage before acting. Accept “skip” or “keep” as retaining that stage and proceed to the next applicable decision. Accept “stop” by ending the workflow without further action or pressure.

Apply these rules to every approved batch:

1. Expand approved groups into an exact file list. Recheck each file's identity/type, metadata, content fingerprint, and Git status against its audit baseline. Defer changed files and explain; do not silently refresh their approval.
2. Resolve every path and verify boundary-aware containment within the repository. Reject external paths, repository internals, submodule contents, symlinks, junctions, and paths with linked/reparse-point ancestors. Skip active locks or outputs now appearing in use. If identity, baseline, or containment cannot be established, defer the file.
3. Delete only the approved regular files using literal paths. On Windows, use native PowerShell file operations end-to-end, such as `Remove-Item -LiteralPath` on individually verified files. Do not use blanket commands, wildcard deletion, `git clean`, `git reset`, staging, commits, or existing broad cleanup scripts.
4. Keep directories unless separately and explicitly approved, empty, and safely verified under the same containment rules. Approval of listed files does not approve their parent directories.
5. Verify approved deletions occurred and inspect resulting Git changes for unexpected effects, comparing with the baseline. Report deleted, skipped, changed/deferred, and failed items accurately; do not claim application behavior was verified unless relevant checks actually ran.

Approval for A never authorizes B. After completing or skipping A, continue to STEP 4.

## STEP 4 — Request the separate review decision

Present remaining B items with their stable IDs, exact paths, evidence, and unresolved review questions. Ask:

> After manually reviewing these items, confirm which may be deleted. Reply ‘reviewed; delete B1, B2’, ‘reviewed; delete all B’, or ‘keep B’.

**Stop and wait again.** Require an explicit decision confirming manual review for the selected B items. If the user requests help reviewing them, perform targeted read-only investigation, update the findings, and obtain a new decision before deletion. Do not treat investigation or earlier A approval as B approval.

If B is empty, finish without an unnecessary question.

## STEP 5 — Execute the second approved batch and finish

Apply STEP 3's exact-path approval, change detection, containment, deletion, and verification rules to the explicitly reviewed and approved B items. Retain all unapproved items.

Finish with a concise report of:

- Files deleted and approximate space reclaimed, based on sizes of successfully deleted files.
- Files retained, deferred, or unsuccessfully deleted.
- Verification performed and remaining uncertainty.

Preserve stable IDs across follow-ups. If prior findings are unavailable or stale, repeat only relevant read-only checks and present an updated list before requesting approval; changed items require renewed approval. Never reuse a removed ID for another path.

Do not automatically start another cleanup pass, expand approved scope, or modify ignore rules, source files, documentation, or repository configuration.
