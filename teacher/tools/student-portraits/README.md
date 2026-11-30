# Student portraits and name

Open [the gallery and name-practice page](index.html), then use its **Manager**
link for [picture management and group assignment](manager/index.html). Navigation
uses ordinary same-tab links to the other student page, Tools, and the teacher
schedule; these links work without JavaScript and wrap on narrow screens.

## Two-page workflow

The gallery is read-only. Its browser file input reads selected PNGs for previews,
A–E group counts/filters, filename search, A–Z/Z–A sorting, and name-recall practice
(including mistake rounds and component feedback). It never requests filesystem
write permission. `student-name-matcher.js` retains its existing path.

Manager selects a project once per page session, initially with read permission:

```text
selected-project/
  grade10Pictures/
    A-Student_Name.png
  file_names.txt
```

One collection, project/picture handles, and filesystem service support both
filename edits and group assignment. A–E prefixes are recognized case-insensitively;
assignment replaces an existing A–E prefix or adds one to an ungrouped filename.
No data format or real portrait migration is involved. Manager includes PNG
previews, search, A–Z/Z–A sorting, combined group filters/counts, collapsible project
status, actual/list comparison, refresh, list saving, and download. Missing lists
can be created; stale/missing entries are counted and shown by filename.

Activate **Group assignment** and drag a portrait to A–E, or select a student and
use the keyboard-operable group buttons. Successful assignments are hidden during
that assignment session; closing it shows current filenames again. Visual target
feedback and a live status message report each outcome. Ordinary filename edits
require confirmation. Explicit list replacement also requires confirmation.

## Native rename and fallback

All PNG renames use only the selected file handle's native
`FileSystemFileHandle.move(newName)`. Folder selection does not establish rename
support. Each PNG handle is checked separately; unsupported filename inputs,
rename buttons, and assignment choices are disabled. Manager never copies,
recreates, overwrites, or deletes a PNG as a rename fallback. Capability exposed
by the browser may still fail at runtime; errors are reported accurately.

Write permission is requested only on an explicit mutation. Invalid PNG names,
Windows device names, forbidden characters, repeated whitespace, and
case-insensitive collisions are rejected. Collisions are checked against current
directory entries immediately before moving. A service lock and disabled controls
prevent overlapping mutations; cancellation and failures release them.

After a completed rename, Manager rescans the actual directory, writes
`file_names.txt` from those names, then rereads and verifies the saved text.
**A renamed PNG with a failed list update is a partial outcome**, with the new
filename retained. Manager reports that outcome and offers **Retry list
synchronization** and a filename-list download. It never claims a rollback.
`file_names.txt` writes are separate from PNG restrictions and remain available
without native image rename support, subject to folder write permission.

Without directory access, expand **Read-only file selection**, select PNGs and an
optional text list, inspect/filter/compare them, and download a new
`file_names.txt`. This replaces the same displayed collection, rather than opening
a second application. Project selections with unsupported rename or denied write
permission also retain previews, filtering, comparison, and list download. Selecting
another source does not modify the previous folder. Filenames are rendered as
text, and image/download object URLs are released after use.

## Structure

```text
student-portraits/
  index.html
  README.md
  student-name-matcher.js
  css/portraits.css
  js/portraits.js
  shared/filenames.js
  manager/
    index.html
    css/manager.css
    js/app.js
    js/filesystem.js
    js/group-assignment.js
  developer/
    crate_dummy_pngs.bat
    file_names.txt
  tests/
    student-name-matcher.test.js
    filesystem.test.cjs
    manager.browser.cjs
    synthetic-project.cjs
```

The developer batch utility creates **zero-byte filename fixtures**, not usable
portrait images. Its contents and historical list are retained; the batch was not
executed for this change. Never run it against real student data. The root
`teacher/tools/crate_dummy_pngs.bat` and former picture-manager developer batch path
are small delegating launchers. The historical list is stored only here.

## Serving and compatibility

From the repository root:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open [the local gallery](http://127.0.0.1:8000/teacher/tools/student-portraits/index.html)
or [local Manager](http://127.0.0.1:8000/teacher/tools/student-portraits/manager/index.html).
Use localhost or HTTPS for the directory API. Relative URLs also support GitHub
Pages beneath `/global_economics/`. No backend, build step, or new dependency is needed.

These routes, relative to `teacher/tools/`, redirect **directly** to
`student-portraits/manager/index.html`, preserving query strings and fragments:

- `student-picture-manager/index.html`
- `student-group-assignment/index.html`
- `students_manager.html`
- `students_grade_assign.html`

Without JavaScript, each route offers an ordinary canonical fallback link. The
static fallback cannot append the current query/fragment without scripting.
`student-portraits/index.html` remains the gallery URL;
`students_visualizer.html` continues to redirect directly to it.

## Verification

From the repository root (Node 24+, Python, installed Chrome, and Playwright
resolvable with `NODE_PATH` or a local installation):

```powershell
node --test teacher/tools/student-portraits/tests/student-name-matcher.test.js teacher/tools/student-portraits/tests/filesystem.test.cjs
node teacher/tools/tests/hub.browser.cjs
```

The hub suite invokes `tests/manager.browser.cjs`, keeps unrelated tool coverage,
and serves beneath `/global_economics/`. Only generated PNGs, text lists, and
synthetic filesystem adapters are used. Focused unit checks protect native-only
rename, A–E reassignment, unchanged bytes, no PNG write/delete, per-handle capability,
permission failure, collisions, operation locking, verified writes, and partial
outcome/retry behavior. Browser checks exercise real application controls, folder
selection once for both workflows, cancellation, denied permission, missing/stale
lists, download contents, gallery filters and name practice, keyboard assignment,
visible focus, compatibility links, and desktop/390px/320px rendered layouts.

Synthetic adapters do **not** establish that real local file handles expose
`move()` or that a browser/OS grants permission. Real directory selection and
native filesystem rename were not tested against student data. See
[Tools verification](../VERIFICATION.md) for actual run results and artifacts.
