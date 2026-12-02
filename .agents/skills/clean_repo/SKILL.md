---
name: clean_repo
description: Perform a complete, incremental repository cleanup audit using one persistent review ledger, present evidence-based deletion and review candidates, and remove only exact items approved through two separate human decisions. Use for temporary, abandoned development, or obsolete test artifacts while protecting maintained resources.
---

# clean_repo

Identify disposable temporary files, abandoned development artifacts, and obsolete test artifacts while protecting repository functioning, published resources, source material, and maintained tests. **“Ready to delete” is a recommendation requiring approval, never permission to delete automatically.**

Follow: audit → A decision → A action → B review decision → B action → report. Never delete in the audit turn. A general cleanup request does not bypass either approval gate.

A cleanup invocation includes its audit and ensuing approval/action follow-ups. Starting a new audit starts a new invocation and discards all earlier deletion approvals, even if unchanged verdicts are reused from the ledger. Keep current A/B IDs and approvals only in the active conversation.

## STEP 1 — Complete, incremental audit

Start immediately without preliminary questions unless the repository root is ambiguous. Inventory every eligible file in the requested scope and assess every new, changed, replaced, or previously unassessed file. There is no audit time limit, sampling allowance, or shortlist-only coverage. Continue until coverage is complete or an actual blocker prevents further progress; continue unaffected work when a blocker affects only part of the scope.

The audit is read-only **except for maintaining `.agents/skills/clean_repo/review_history.json` through the atomic ledger protocol below**. Do not modify any other repository content during the audit. The sole additional write is a temporary sibling used to atomically replace that ledger; it is not another history file. Do not run cleanup actions during the audit.

### Inventory and investigation

- Read applicable `AGENTS.md`, root documentation, ignore rules, and relevant cleanup/build scripts; read scripts without executing them.
- Inspect Git status and inventory all eligible regular files in scope: tracked, untracked, ignored, and hidden files. Prefer `rg --files --hidden --no-ignore` with explicit exclusions and safe filesystem enumeration to fill gaps. Do not follow links; check traversal boundaries before descending. An inventory command's omitted or unreadable directories are coverage gaps, not empty directories.
- Eligible files include maintained resources as well as apparent cleanup candidates. Apply the protection exclusions below, plus the ledger and its staging file. Record excluded categories and boundaries separately from eligible coverage. Required source, teaching PDFs, tests, runtime assets, and student inputs remain protected even when inventoried for a `keep` assessment.
- Reconcile the inventory with the ledger before substantive investigation. Follow the incremental rules below; unchanged files with valid prior verdicts need change detection only.
- For files requiring assessment, inspect their contents or format-appropriate evidence and relevant local documentation to establish their role. Investigate temporary/build outputs, compiler intermediates, caches, logs, backups, scratch exports, and experiments without assuming they are disposable. Do not assign `keep` to a file merely because it was not inspected.
- Search relevant consumers and build/configuration files for references, including hidden authoring and skill resources. Consider HTML links, scripts, stylesheets, fetch paths, datasets, LaTeX inputs/includes, images, bibliography resources, build scripts, and skill resources. Account for relative paths and indirect loading; absence of search hits is not proof of safety. Complete the checks necessary for each verdict; record unresolved dependencies rather than assuming safety.
- Retain a stable audit baseline for every assessed file: exact path, regular-file type, identity where available, exact byte size, precise UTC modification timestamp, SHA-256 fingerprint, and Git status. Check metadata/identity before and after reading and hashing; if the file changes during observation, retry until stable or mark it unassessed with the blocker. Never present an unstable baseline as deletion-ready.

Do not compile LaTeX, run full test suites, launch browsers, install packages, or access the network during this audit. These restrictions do not justify skipping eligible files: use available read-only evidence and report checks that actually cannot be completed.

### Classification

**A — Ready to delete:** Require positive evidence that a file is disposable or reproducible, plus targeted checks revealing no required use. Documented compiler intermediates, stale diagnostic logs, disposable caches, or clearly identified scratch outputs can qualify. Explain the evidence. A filename pattern, ignored status, age, or lack of search results alone is insufficient; reproducibility does not override publication or retention needs.

**B — Ready for review:** Use for plausible candidates whose purpose, dependencies, reproducibility, ownership, or retention requirements remain unresolved. State exactly what the human must review before approving deletion.

**Keep:** An inspected, clearly required or retained file receives `keep` and stays out of both candidate tables. An empty candidate list is valid; never invent cleanup opportunities.

**Unassessed:** If a file cannot be read, hashed, stably observed, or otherwise sufficiently investigated, explicitly record the reason and any incomplete checks. Use `review_state: "unassessed"` and `verdict: null`; this is not a fourth verdict and cannot be reused as a valid assessment. Do not fabricate a `keep` verdict or silently preserve a stale verdict for its changed contents. A completed assessment with a genuine unresolved retention question can instead receive `review` with supporting evidence and the exact question.

### Protection rules

- Preserve required source, configuration, lockfiles, data, images, fonts, bibliography files, and authoring resources.
- Do not treat maintained tests, fixtures, validators, or test utilities as disposable merely because runtime does not require them. Establish obsolescence before recommending removal.
- Generated files may be runtime inputs or published deliverables. PDFs may be teaching resources or published outputs; regeneration alone does not justify deletion.
- Files in `tmp/`, `.build/`, and test-named directories may contain unique work. Inspect their role. Ignored and untracked files may also be valuable.
- Treat modified tracked files and unique untracked source material as B candidates at most.
- Skip active lock files and outputs that appear in use.
- Exclude repository internals, external paths, submodule contents, symlinks/junctions, and their targets. Do not traverse links to discover cleanup candidates.

### One persistent review ledger

Use only `.agents/skills/clean_repo/review_history.json` as the persistent reference. Create it on the first cleanup invocation and update it on every subsequent invocation, including audits with no candidates or no changed files. Updating this skill is not itself a cleanup invocation. Reserve sibling names `.review_history.json.stage-<unique ID>` for atomic staging; exclude the ledger and all such staging paths from inventory candidates, dependency searches, hashing, and recursive review. Unknown leftover staging files are excluded, not adopted as history or deleted.

The ledger stores **latest known state**, not appended audit snapshots. Replace the top-level invocation metadata and each affected path's record in place. Preserve last known records outside the requested scope without claiming they were checked in the current invocation. Never store approvals, A/B IDs, or permission to delete in the ledger.

Use schema version `1` with these fields. Null means the stated value is absent: no completion time while running, no cache-reset reason when the cache is valid, no unresolved question when resolved, or unavailable observations for an unassessed file. Explain unavailable identity/precision information in `identity_notes` or `observation_notes`; put actual coverage blockers in `incomplete_checks` and the affected file's `unresolved_question`.

```json
{
  "schema_version": 1,
  "repository": {
    "root_realpath": "<canonical absolute repository root>",
    "git_common_dir_realpath": "<canonical Git common directory or null>",
    "root_file_identity": "<volume/device and file ID/inode, or null>",
    "identity_notes": []
  },
  "audit": {
    "invocation_id": "<unique ID>",
    "started_at_utc": "<ISO 8601 UTC timestamp ending in Z>",
    "completed_at_utc": null,
    "scope": ["<normalized repository-relative scope, or .>"],
    "coverage_status": "in_progress",
    "excluded_boundaries": [],
    "incomplete_checks": [],
    "cache_reset_reason": null,
    "counts": {
      "newly_reviewed": 0,
      "changed_reviewed_again": 0,
      "previously_unassessed_reviewed": 0,
      "unchanged_reused": 0,
      "no_longer_present": 0,
      "unassessed": 0
    }
  },
  "files": {
    "<repository-relative file path>": {
      "review_state": "assessed",
      "last_reviewed_at_utc": "<time of substantive review>",
      "last_observed_at_utc": "<time of latest stable observation>",
      "mtime_utc": "<UTC timestamp with full available fractional precision>",
      "mtime_precision": "<for example, 100 ns or 1 ns>",
      "size_bytes": 0,
      "file_type": "regular",
      "file_identity": "<volume/device and file ID/inode, or null>",
      "observation_notes": [],
      "sha256": "<64 lowercase hexadecimal characters>",
      "git_status_at_review": "<porcelain status, clean, ignored, or non-Git>",
      "verdict": "keep",
      "evidence": "<concise factual support for this verdict>",
      "unresolved_question": null,
      "seen_in_invocation": "<current invocation ID>",
      "disposition": "reviewed_new"
    }
  }
}
```

- Repository identity uses the canonical checkout root and Git common directory, plus root identity where available. A remote URL alone cannot identify a checkout. Verify available identity components before trusting the cache; uncertain or conflicting identity requires a fresh audit. Store unavailable identities as `null` with the reason, never invented values.
- Normalize file keys relative to the verified root with `/` separators; reject absolute, escaping, duplicate, or conflicting keys. Preserve actual path spelling and apply filesystem case rules when matching. Store UTC timestamps as strings without rounding the source modification time through lower-precision datetime or floating-point conversions; retain native ticks/nanoseconds as an additional string if necessary. Exact byte size and SHA-256 are required for valid reuse.
- `review_state` is `assessed` or `unassessed`; valid assessed verdicts are only `keep`, `review`, and `delete`. The latter means **recommended for deletion**, never authorized. For an unassessed record, use null for unavailable observations and for `last_reviewed_at_utc` and `verdict`, and explain the obstacle. It does not carry a valid prior assessment of the current file.
- `disposition` is `reviewed_new`, `reviewed_changed`, `reviewed_previously_unassessed`, `reused_unchanged`, or `unassessed`. For reused records, update only observation/invocation fields; preserve the last substantive review timestamp, verdict, evidence, unresolved question, and baseline. Out-of-scope records keep their earlier `seen_in_invocation`; never count them as current reuse.

### Incremental reconciliation

1. Resolve the repository and scope, load the ledger, and validate schema, repository identity, field types, paths, timestamps, fingerprints, and assessment consistency. A missing, malformed, incompatible, or foreign-repository ledger requires a fresh audit of the requested scope. Explain why cached verdicts could not be used and replace invalid state through the atomic protocol; do not trust any verdicts from that ledger. If only an individual assessment is invalid in an otherwise compatible ledger, reassess that file. A new scope is not a cache error: review its previously unseen files and retain valid records elsewhere.
2. Build the full eligible inventory without following excluded paths. Reconcile existing records with it. Remove records only for files positively confirmed no longer present, including approved deletions. Absence from a narrow scope, a permission-denied listing, or a failed stat is not proof of deletion. Preserve unvisited out-of-scope records; drop records now known to be excluded or ineligible without counting them as deleted files.
3. Compare each current file with its valid previous assessment using precise modification time, byte size, type, file identity where available, SHA-256, and current Git status against `git_status_at_review`. Hash every file considered for reuse, even when metadata matches: same-size edits with restored timestamps must be detected. Compare stable pre/post-read observations. Metadata checks and hashing are change detection, not repeated substantive review.
4. Reuse only when all available checks agree. An identity change means replacement even when bytes match; changed modification metadata, content, type, or Git status requires reassessment. If identity is consistently unavailable, precise stable metadata plus a complete matching SHA-256 may establish sameness; if any other uncertainty remains, reassess. Newly unavailable identity, failed hashing, partial reads, and concurrent edits never establish sameness.
5. Review all new, changed/replaced, and previously unassessed or invalidly assessed files. For unchanged valid `keep` files, **do not repeat content or dependency investigation**. Reuse unchanged `review` and `delete` verdicts too, preserving their evidence and unresolved questions without repeating the full investigation. Reuse is not deletion approval. If an interruption left some records unvisited, do not count them as reused until change detection succeeds this invocation.
6. Set `seen_in_invocation` and disposition for every eligible file encountered. Check that all eligible files in scope have either a current substantive assessment, verified unchanged reuse, or an explicit unassessed record. Retry files added or changed during the audit; reconcile inventory once more before closing. An inaccessible subtree must be listed as an incomplete boundary even when its unknown file count cannot be determined. Do not claim complete coverage from counts alone.
7. Coverage is `complete` only when inventory reconciliation and every required check have finished with no unassessed files or incomplete checks. Otherwise use `incomplete` and identify actual blockers. A completed `review` verdict can have a human retention question without making audit coverage incomplete. Use `in_progress` while working; an interrupted invocation's completion timestamp remains null. On finishing a complete or blocked audit, set `completed_at_utc` to its actual UTC end time and persist counts and limitations.

Count each present eligible file once: files absent from the valid ledger and successfully assessed are `newly_reviewed`; files with valid prior assessments that changed are `changed_reviewed_again`; files already recorded but missing a valid assessment are `previously_unassessed_reviewed`; unchanged valid assessments are `unchanged_reused`; unsuccessful assessments are `unassessed`. Fresh audits count successfully assessed inventory as new to the valid ledger. `no_longer_present` counts confirmed removed records separately. Identify unknown counts for inaccessible subtrees; never treat them as zero. Counts describe the audit; report later approved deletions separately.

### Atomic persistence and interruption

At audit start, persist the current invocation metadata with `in_progress` and null completion time; checkpoint reconciled records during the audit and write the final state before presenting findings. An interrupted run may retain old records with older invocation IDs, but it must not claim they were checked. On restart, begin a new invocation, reconcile everything in scope, and reuse only valid records that pass current change detection.

For every write, serialize the entire next ledger to a uniquely named temporary sibling opened exclusively in the verified ledger directory; flush and sync it, close it, then parse and validate that complete file before an atomic same-filesystem replacement (for example, `os.replace`). Readers must see either the previous valid ledger or the complete next one. Never truncate the live ledger, unlink it before replacement, append snapshots, or fall back to a non-atomic copy. Remove only the exact temporary sibling created by this write attempt if the write fails; preserve the previous ledger and report the failure. Do not adopt or delete unknown staging files from other invocations. Verify the ledger directory, file, and staging path are within the repository and have no symlink/junction/reparse-point ancestors; refuse linked ledger paths. Serialize concurrent writers using an operating-system lock/mutex without creating another persistent repository file; hold it through read/check and replacement. Recheck that the loaded ledger is still current under that lock and abort on conflict rather than overwrite another invocation's work.

If ledger creation/replacement is blocked, finish available read-only investigation, report the persistence blocker and incomplete coverage, and do not proceed to deletion without a successfully persisted baseline. After each approved batch, update this same ledger atomically: remove successfully deleted or otherwise confirmed absent paths, retain failed/unapproved paths, invalidate changed/deferred assessments for reassessment, and record any pending incomplete checks. Never clear a ledger record merely because deletion was attempted. A post-deletion persistence failure must be reported; do not execute further batches until reconciliation succeeds.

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

Report the requested scope and coverage status, ledger location, and any cache-reset reason. Include counts of newly reviewed files, changed files reviewed again, previously unassessed files now reviewed, unchanged verdicts reused, files no longer present, and unassessed files. Explicitly list unassessed paths with their blockers and inaccessible boundaries with unknown counts. Keep these separate from the A/B tables so an unreadable file does not acquire a deletion recommendation by default. Both tables must still be shown, even when empty. Save the final audit ledger before asking for a decision; unresolved persistence failures block deletion.

When A contains candidates, ask only:

> Which Ready to delete items should I remove? Reply ‘delete A1, A2’, ‘delete all A’, or ‘skip A’. The B items will receive a separate review step.

**Stop and wait. Delete nothing in this turn.** If A is empty, say so and proceed directly to STEP 4's review decision, still without deletion.

## STEP 3 — Execute the first approved batch

Interpret approval only against the displayed A list. It covers selected, previously listed items only. Do not infer approval from ambiguity or treat “delete everything” as authorization to merge stages; clarify the current stage before acting. Accept “skip” or “keep” as retaining that stage and proceed to the next applicable decision. Accept “stop” by ending the workflow without further action or pressure.

Apply these rules to every approved batch:

1. Expand approved groups into an exact file list. Resolve every path and verify boundary-aware containment within the repository before reading it for the deletion recheck. Reject external paths, repository internals, submodule contents, symlinks, junctions, and paths with linked/reparse-point ancestors. Skip active locks or outputs now appearing in use. If identity, baseline, or containment cannot be established, defer the file.
2. Immediately before deleting each file, recheck its identity/type, precise modification metadata, size, SHA-256 fingerprint, and Git status against the baseline presented in this invocation's audit. A reused verdict still needs this recheck. Defer changed or uncertain files and explain; invalidate their current assessment in the ledger, reassess them under STEP 1's protections, present updated findings, and require renewed approval. Do not silently refresh their approval or recover approval from a previous invocation.
3. Delete only the approved regular files using literal paths. On Windows, use native PowerShell file operations end-to-end, such as `Remove-Item -LiteralPath` on individually verified files. Do not use blanket commands, wildcard deletion, `git clean`, `git reset`, staging, commits, or existing broad cleanup scripts.
4. Keep directories unless separately and explicitly approved, empty, and safely verified under the same containment rules. Approval of listed files does not approve their parent directories.
5. Verify approved deletions occurred and inspect resulting Git changes for unexpected effects, comparing with the baseline. Report deleted, skipped, changed/deferred, and failed items accurately; do not claim application behavior was verified unless relevant checks actually ran.
6. Atomically update the same ledger to the verified final state under the persistence rules above, including removal of confirmed deleted paths. A failed deletion retains its record; a ledger failure must be reconciled before any further batch.

Approval for A never authorizes B. After completing or skipping A, continue to STEP 4.

## STEP 4 — Request the separate review decision

Present remaining B items with their stable IDs, exact paths, evidence, and unresolved review questions. Ask:

> After manually reviewing these items, confirm which may be deleted. Reply ‘reviewed; delete B1, B2’, ‘reviewed; delete all B’, or ‘keep B’.

**Stop and wait again.** Require an explicit decision confirming manual review for the selected B items. If the user requests help reviewing them, perform targeted investigation under STEP 1's read-only rules and ledger-write exception, update both findings and ledger, and obtain a new decision before deletion. Do not treat investigation or earlier A approval as B approval.

If B is empty, finish without an unnecessary question.

## STEP 5 — Execute the second approved batch and finish

Apply STEP 3's exact-path approval, change detection, containment, deletion, and verification rules to the explicitly reviewed and approved B items. Retain all unapproved items.

Finish with a concise report of:

- Files deleted and approximate space reclaimed, based on sizes of successfully deleted files.
- Files retained, deferred, or unsuccessfully deleted.
- Verification performed and remaining uncertainty.
- Audit coverage counts and the final ledger state, including any persistence failure or pending reassessment.

Preserve stable IDs across follow-ups. If prior findings are unavailable or stale, repeat only relevant read-only checks and present an updated list before requesting approval; changed items require renewed approval. Never reuse a removed ID for another path.

Do not automatically start another cleanup pass, expand approved scope, or modify ignore rules, source files, documentation, or repository configuration. The only audit-maintenance exception remains the ledger and its atomic staging operation described in STEP 1.
