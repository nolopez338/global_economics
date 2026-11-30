# Repository Atlas — repository storage management

A build-free, local-first HTML/CSS/JavaScript dashboard with a standard-library
Python helper. Entry point: `index.html`. Application code, tests, launchers,
documentation and runtime evidence all live in this directory. No CDN, telemetry,
AI service, package installation or frontend build is required.

## Launch locally

Prerequisites: Python **3.10+** and an installed **Git** executable on `PATH`.
Windows' optional Python/Tk installation supplies the native folder picker; an
absolute-path field works without Tk. Git absence still permits file inventory,
but blocks deletion because fresh Git checks cannot be completed.

Double-click `launch.bat`, or from the repository root run:

```text
python teacher/tools/storage_management/launch.py
```

The launcher binds **127.0.0.1 only**, opens
[the local application](http://127.0.0.1:8765/), and waits for an explicit
repository selection. Select the repository root using **Browse folders** or
an absolute path. It never automatically selects the checkout hosting its source.
If the port is occupied, choose another:

```text
python teacher/tools/storage_management/launch.py --port 8767
```

Use `--no-browser` to start without opening a browser. Stop with Ctrl+C in the
launcher console. All sessions and write permissions expire when it stops.
Always use the printed `http://127.0.0.1:PORT` address, rather than `localhost`;
the Host allowlist intentionally accepts only that exact address.

## Workflow

1. **Select repository.** Read-only access. The active absolute root and permission
   state remain visible. The helper supports one selected repository at a time.
2. **Scan storage & audit.** Asynchronous/cancellable traversal captures guidance,
   Git status, file metadata, skipped boundaries and partial errors. It checks
   references without executing repository code. Nothing is hashed eagerly.
3. **Inspect Git history.** Internal packs/indexes, loose object sizes and
   `count-objects -v` are separate from working files. Optional deeper analysis
   shows the 100 largest ref/reflog-reachable historical blobs and commit evidence
   for the largest 20. Cancel costly analysis with the progress control.
4. **Audit candidates.** Search/filter, drill into the keyboard-accessible treemap,
   use breadcrumbs, sort the paginated table, and inspect details/references/text
   previews. **Verify duplicate content** explicitly hashes only same-size groups.
   This may read large local files; cloud/reparse files are excluded.
5. **Review selection.** Nothing is preselected. Inspect the exact Safe list before
   adding it. Needs review files can be approved as an exact batch. Keep files
   require a recorded classification override. Application/Git boundaries cannot
   be overridden. Explicitly authorize write access for the named repository.
6. **Create verified deletion plan.** The helper rechecks the scan, Git snapshot,
   identities and SHA-256 values. Download this dry-run plan if desired. It lists
   exact paths, count, logical bytes and Git status counts. Type **DELETE** in the
   concrete confirmation to execute this one plan. Maximum: 1,000 files per batch.
7. **Compare results.** Each exact file is verified and deleted individually;
   changed/locked files are skipped and reported. Before/after rescans distinguish
   this operation from pre-existing deletions and other changes. Download the
   sealed receipt. Run a full scan again before planning another cleanup.

Deletion is **permanent**: there is no recycle bin or quarantine. Git cannot
recover untracked/ignored files. No staging, commits, push, GC, pruning, reflog
expiration or history rewriting is implemented. Working-file deletion does not
erase historical blobs. Git-maintenance recommendations require separate review.

## Hosted static page and file://

Deploy only `index.html` and `assets/` to your existing static host. Do not publish
`runtime/`, tests, Python modules or exported reports: they can contain private
local paths and source snippets. The helper itself exposes only an exact static
asset allowlist; it never serves the checkout as a directory.

The hosted entry screen is **Select a local repository**. It never inspects the
hosting checkout. Where the browser supports `showDirectoryPicker` in a secure
context, **Choose local folder** asks for read access and inventories metadata
in IndexedDB. It does not read file contents or obtain an absolute filesystem path.
Git bytes remain unknown, and there is no browser-only deletion/reference audit.
Metadata is cleared on disconnect/new selection; tab reload loses the directory
handle. Browser storage eviction, denied/revoked permissions and unavailable APIs
require re-selection or the helper. Use separate tabs/origins with care: the
browser-only metadata database is shared by tabs on the same origin.

A static webpage cannot execute Python or Git. The reliable full-feature path is
to launch the helper and click **Continue in local application**. Opening
`index.html` via `file://` shows setup instructions and detected capabilities;
browser folder access depends on the browser. Chrome/Edge commonly support the
directory API on secure contexts; Firefox/Safari and embedded browsers may not.

An optional direct connection is available for a **trusted HTTPS origin**:

```text
python teacher/tools/storage_management/launch.py --allow-origin https://your-host.example
```

Expand **Hosted connection, file:// setup & platform limitations**, paste the
helper address and the per-launch token printed in the console, and connect.
The token stays in tab memory and goes in a request header, never in a URL.
Select the helper repository **separately**, by native picker or absolute path.
A previous browser selection is not mapped to an assumed absolute path.
Mixed-content, private-network restrictions, browser permission policies or
organization settings may block this flow; the local-application link avoids
that cross-origin connection. Do not disable browser security to make it work.
Allowlisting a host trusts that page's JavaScript with local repository access.

## What the numbers mean

- All headline totals are measured live; previous repository measurements are not
  hardcoded. **MB = 1,000,000 bytes; MiB = 1,048,576 bytes.**
- Logical totals cover regular files plus internal Git metadata. Links, nested
  repositories, cloud directory boundaries and inaccessible paths have explicit
  coverage notes. Their excluded bytes are not guessed. Linked worktree/submodule
  pointer files are accounted as metadata; external Git directories are identified
  but not walked or modified. Git plumbing may read the selected repository's
  external/common object database, reflogs and configured alternates.
- Allocated working-file bytes use `st_blocks` where supplied by the OS and count
  each `(device, inode)` once. **Windows allocated size is unavailable in this
  version.** No physical Git allocation or physical freed-space estimate is claimed.
  Logical bytes still count every hard-link entry. Sparse files, compression,
  placeholders and shared links can differ substantially from logical sizes.
- Cloud/offline/recall files are not read for references, previews or hashes.
  Known Windows Cloud Files reparse tags are inventoried as protected metadata.
  Cloud directories and other reparse points are not traversed. Selecting a
  reparse root requires selecting a real local directory instead. No hydration
  consent workflow is implemented; these files stay protected. Browser-only OS
  enumeration behavior is controlled by the browser/provider, not Python.
- Git logical blob sizes are uncompressed. `objectsize:disk` represents one object
  encoding, which may share delta bases; it is not additive pack allocation.
  Pack/index file lengths and Git's KiB-reported counts are labeled separately.
  Reachable/ref/reflog analysis cannot establish that other objects are disposable.
- Before/after rescans include runtime files present at each measurement. Saving
  operation evidence adds bytes; final receipts are persisted after measurement.
  The receipt names this effect rather than equating selected bytes to disk freed.

## Evidence and classification limits

Root README and discovered `AGENTS.md` guidance are captured in the audit. Git
status is recorded before auditing, including staged and unstaged XY columns,
ignored directory rules and existing deletions. Existing deletions have **zero
additional working bytes**; index sizes, if available, are historical only.

Classification is intentionally conservative. Useful tests/fixtures, PDFs,
LaTeX sources, source documents, datasets, archives, backups, authored files in
build/tmp/experiment folders and generated runtime inputs are kept. Missing-source
bytecode needs review. Age is never used as a deletion signal. Ignored LaTeX
intermediates can be recommended Safe when a same-stem source exists and no indexed
consumer is found; this is still a recommendation, not a semantic guarantee.

Reference indexing covers text code, markup, CSS URLs, imports/fetches, TeX inputs,
Python import syntax, scripts, docs, configuration and workflow patterns. It
resolves relative/root paths, URL decoding, common omitted extensions and
directory/glob matches. Ignore rules are exclusions, not consumers. Each inbound
record has a source/line and kind: resolved dependency, lexical match,
directory/glob, or dynamic lead. "Resolved" means a recognized static expression
maps to an existing path, **not** that the code runs or uses it in every context.
Macro expansion, computed paths, external users and implicit build conventions
cannot be fully resolved. Text reads are limited to 2 MiB per file / 80 MiB per
audit; every skipped text input is recorded. Evidence is bounded to 2,000 matches
per target / 200,000 total, with truncation counts in coverage. Producer commands
are suggestions and are never executed. No AI integration is included.

The helper keeps the inventory on the Python side and sends at most 250 file
records per API page (UI: 100). The treemap/accessibility breakdown shows the 100
largest immediate entries and aggregates smaller entries; search and the table
remain available for every file. The browser-only inventory uses IndexedDB and
ordered cursors rather than loading all records into a JavaScript array. Exports
deliberately assemble a complete downloadable artifact and can use more memory.

Scans are point-in-time traversals, not filesystem transactions. Git state is
checked again after scanning. Details recheck identity, and plans hash every
selected file. Files not revisited have `changed_after_scan: null` (not rechecked).
Changes in ignored files may not change Git status; identity and content checks
still prevent their stale deletion. Imported reports are always historical/stale.

## Security and deletion guarantees

- Loopback bind; exact Host and Origin checks; per-launch random authentication;
  header-based session IDs; explicit CORS allowlist without wildcards. Same-origin
  bootstrap requires both Origin and `Sec-Fetch-Site: same-origin`. Tokens are not
  cookies, query parameters, persistent storage, log output or report fields.
- Mutation requests require JSON and the token/session. No arbitrary shell API.
  Git commands are fixed argument arrays, with hooks/fsmonitor disabled and lazy
  fetching/protocol access disabled. Repository scripts are never executed.
- Session selection/disconnect cancels read jobs and revokes old sessions/plans.
  Repository switching/disconnect waits for active deletion verification; write
  revocation skips remaining files. Do not share this helper with untrusted tabs.
- Canonical root identity, path membership, reparse boundaries, file type,
  `(device, inode, size, mtime_ns, ctime_ns)` and SHA-256 are checked. Git paths,
  application source/runtime, root directories, nested repos and paths outside
  the selected root are protected. Only exact approved regular files are removed.
- A known duplicate requires an unselected preserved copy, verified again at
  deletion. Windows holds it without write/delete sharing while deleting the
  target. Duplicate equality never authorizes deletion by itself.
- Windows opens the deletion target without write/delete sharing, validates its
  final handle path and content, then deletes by handle. POSIX traverses with
  `O_NOFOLLOW` directory descriptors and revalidates before `unlink`. **POSIX has
  a residual race against an uncooperative process replacing the name immediately
  before unlink, or removing the preserved copy; keep other writers stopped during
  cleanup.** This is not an adversarial OS sandbox against other local processes.
- Per-file failures remain visible. Cancellation stops remaining deletions and
  still finishes verification/receipt. If a post-scan fails, no delta is claimed.
  If receipt persistence fails, the UI offers the in-memory sealed receipt for
  immediate download. Process/power failure can interrupt completion; the reserved
  operation record and plan remain evidence, but are not a completed receipt.

## Reports and runtime separation

`runtime/` is ignored locally and never served by the helper. It contains uniquely
named `audits/`, `plans/`, `operations/`, and `receipts/` JSON records. Application
code never overwrites historical evidence. Records contain a SHA-256 seal of the
sorted/indented JSON data, not a digital signature or OS-level immutability.
People with filesystem access can edit them; verify the seal when needed.

Export JSON, CSV or readable HTML for **every** inventoried file, grouped by
classification. CSV also includes pre-existing deletions, and neutralizes formula
prefixes in spreadsheet cells. JSON/HTML include complete coverage and guidance;
CSV includes candidate details, references, overrides, hashes and identities.
Import accepts `{summary, files, existing_deletions}` and sealed `{data, sha256}`
envelopes (256 MiB HTTP import limit; exports are not capped). No imported path or
classification becomes a live approval plan. Compare imports or consecutive scans
and distinguish changed paths, repository identity and logical byte deltas.

The backend retains only the current audit, previous snapshot and current-session
jobs in memory. Historical JSON evidence persists across launches. Export it from
the current UI before switching, or use the JSON records directly for archival
inspection. There is no automatic deletion of repository caches or historical
reports. Application files/runtime remain protected in the cleanup UI.

## Tests and verification

From the repository root:

```text
python -B -m unittest discover -s teacher/tools/storage_management/tests -t teacher/tools/storage_management -v
```

Tests create repositories in OS temporary directories, including all mutation
targets and test evidence. They never delete real teaching content. Standard
library `unittest` is the only test dependency. Optional frontend contract checks
use an installed Node.js (not an application prerequisite):

```text
node teacher/tools/storage_management/tests/frontend.test.cjs
node --check teacher/tools/storage_management/assets/app.js
```

Create a retained disposable browser fixture:

```text
python -B teacher/tools/storage_management/tests/fixtures.py
```

Paste its printed absolute path into the local application. This fixture explicitly
contains disposable files for testing deletion. See `VERIFICATION.md` for observed
results and platform limitations. No external browser automation dependency is
shipped; actual browser QA was conducted using the available browser-control tool.

## Source map and dependencies

```text
index.html, assets/style.css, assets/app.js   UI, browser read-only mode
launch.py, launch.bat                        loopback launcher
backend/server.py                           static allowlist, auth, scoped APIs
backend/filesystem.py                       safe paths, hashing, exact deletion
backend/git_service.py                      read-only Git plumbing
backend/scanner.py                          inventory, accounting, boundaries
backend/audit.py                            conservative classifications, references
backend/service.py                          jobs, sessions, plans, receipts
backend/reports.py                          complete exports, seals, comparison
tests/                                      disposable fixtures and automated tests
runtime/                                    ignored evidence/cache boundary
```

No browser libraries are required or vendored. `DEPENDENCIES.md` documents license
and provenance. All application source is covered by the colocated MIT license;
system Python/Git/browser distributions retain their own licenses.

## Tools hub navigation

The repository-hosted interface links to `../index.html` (Tools) and
`../../schedule-teacher.html`. An isolated server intentionally serves only this
application. In that mode, use the return-help panel or switch to the original
Tools tab. A local launch link from Tools integration carries an encoded
`?return=<full Tools hub URL>` so direct return links work across origins.
Manual launchers can add this parameter as well. No credentials belong in it.
Alternatively serve the repository root on port 8000 with
`python -m http.server 8000 --bind 127.0.0.1` and use the documented return links.
The PDF and storage helpers both default to port 8765; choose another storage
port with `launch.py --port 8767` if running both at once.
