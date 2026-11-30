# Verification record

Verified on **2026-11-29**, Windows, Python 3.11.4, Git 2.50.1.windows.1,
Node.js 24.22.3, and the available Chromium-based in-app browser.

## Automated checks

- Python suite: **21 tests, 20 passed, 1 skipped**. The OS denied real symlink
  creation without additional privilege/developer mode. A real Windows junction
  was created, rejected by the path guard, excluded from traversal, and removed
  only inside its disposable test fixture. Traversal/Git/application protections
  were also checked independently of the skipped symlink creation.
- Frontend contracts: **9 passed**, using Node's built-in test runner in process.
  `node --test` child-process isolation is denied by this execution sandbox;
  `node tests/frontend.test.cjs` runs the same `node:test` checks successfully
  without spawning a child process. No Node package installation is necessary.
- JavaScript syntax check passed. Scoped Git diff whitespace check passed.
- After the full suite, focused regression reruns passed for punctuation/regex
  reference false positives, relative Python imports, permanent deletion,
  changed ignored files, preserved-copy changes, cancellation, staged renames
  with unusual filenames, and HTTP security. The final deletion implementation
  was also exercised through the actual UI.

Coverage includes tracked/staged/unstaged/untracked/ignored/hidden files;
pre-existing and staged deletions; useful regression tests, fixtures, PDFs,
archives, datasets and generated runtime inputs; SHA-256 duplicate evidence;
changed retained copies; Unicode/spaces/URL encoding/extensionless TeX inputs;
relative Python imports and directory/glob leads; permission errors; missing
helper/Git; revoked/lost sessions; linked worktrees/external metadata; nested
repositories; stale plans; cancellation and partial failures; post-scan and
receipt-persistence failures; report completeness/seals/imports; HTML escaping;
hard-link allocation deduplication; 20,000-record table bounds; Host/Origin/token,
CSRF/bootstrap, cross-origin allowlisting and static-file exposure restrictions.

## Actual browser interaction

Used only OS-temporary **disposable fixture repositories** for deletion. No real
teaching material was selected for mutation.

Observed these interactions in the rendered app:

1. Read-only onboarding, absolute-path selection, selected canonical root and scan.
2. Completed metric cards, separate working/Git accounting, treemap and directory
   drill-down into `lessons`, breadcrumbs, Git-status/classification filters and
   the corresponding file table.
3. File detail panel: exact paths, bytes, Git XY status, evidence, producer command,
   line-numbered reference types, text preview and selection.
4. Git view: loose-object/count-objects evidence, largest historical blobs,
   uncompressed versus compressed-object labels and relevant commit details.
5. Exact Safe-candidate list inspection, explicit add-to-selection, repository
   write authorization, verified plan and initially disabled confirmation button.
6. Typed `DELETE` for the disposable `lessons/lesson.aux`. Final build verified
   absence and showed **39 logical bytes** reduction in fresh before/after totals,
   with a per-file result and downloadable sealed receipt. An independent Needs
   review fixture deletion (`diagnostic.log`) showed **41 bytes** reduction.
7. Comparison displayed only the operation's removed fixture path and its signed
   byte delta. Pre-existing deletion records stayed separate. Disconnect returned
   to read-only onboarding with repository access revoked.
8. An independent static-only server showed **Select a local repository**, no
   selected repository, helper setup, detected directory capability, and the local
   application fallback. It did not inspect the hosting repository.
9. Visually inspected the dashboard at its normal viewport and onboarding at
   **390 × 844**. Restored the browser viewport afterward. Final helper UI console
   contained no error messages. Test tabs and owned preview helpers were closed
   after verification.

The native Tk folder dialog, actual hosted HTTPS-to-loopback policy approval,
every browser's directory picker/IndexedDB implementation, and POSIX exact-file
deletion were not interactively verified on this Windows host. Denial, unsupported
capabilities, file:// setup, lost handles and fallback states have automated
frontend contract coverage. See README for these platform and concurrency limits.

## Live repository audit

Ran read-only inventory/reference audits against the real repository. No teaching
files were deleted, staged, committed or rewritten. One observed scan completed
in about **69 seconds**, inventoried **1,673 regular files**, accounted for about
**1.93 billion internal Git bytes**, and reported zero traversal errors. These are
historical observations, not constants or a promise about the current checkout.

The real repository was being edited concurrently. The scan detected this and
marked its evidence **stale**, which blocks deletion planning until a stable fresh
audit. The reference budget was reached; coverage explicitly records omitted
inputs and truncation. Tests caught and removed false directory/glob leads from
ignore rules, punctuation, comment banners and regex literals. Long minified
source lines are inspected once per line rather than once per candidate token.

Uniquely named audit/plan/operation/receipt evidence remains under ignored
`runtime/`. In keeping with the request, development did not clean it up. Live
totals include the runtime files present at measurement time in their own category;
later evidence persistence adds additional bytes. These reports can be large and
must not be published with static assets.

Concurrent repository reorganization also added a local `assets/navigation.js`
integration and teacher-tools return links. Those edits were preserved and the
final helper UI was verified with them present. Unrelated edits elsewhere in the
checkout were left untouched.
