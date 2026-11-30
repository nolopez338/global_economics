# Dependencies, licenses and provenance

| Component | Source / provenance | Runtime dependency | License |
| --- | --- | --- | --- |
| Repository Atlas HTML, CSS, JS, Python, tests | Authored in this application directory for this repository | Included | MIT; see LICENSE |
| Python 3.10+ standard library | Installed system Python; https://www.python.org/ | Yes | Python Software Foundation License |
| Git executable | Installed system Git; https://git-scm.com/ | Full Git analysis/deletion checks | GPL-2.0; distribution is not bundled |
| Modern browser | User's installed browser | Yes | Vendor's terms; not bundled |
| Tk folder picker | Optional standard Python tkinter / system Tcl-Tk | No; absolute path alternative | Python/Tcl-Tk distribution licenses |
| Node.js | Optional system installation; https://nodejs.org/ | Frontend tests only | MIT and distribution notices; not bundled |

There are **no pip/npm application dependencies, no vendored browser libraries,
no runtime CDN requests and no required build step**. Fonts and icons use system
fonts/text glyphs. No remote content is fetched by the application.

Implementation references (no code copied or vendored):

- [Microsoft reparse-point tags](https://learn.microsoft.com/en-us/windows/win32/fileio/reparse-point-tags)
  and [MS-FSCC reparse tags](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-fscc/c8e77b37-3909-4fe6-a4ea-2b9d423b1ee4)
  for conservative Windows cloud/reparse identification.
- Git plumbing is invoked as system commands; no Git source is included.

Audit contents and exported repository data retain their existing ownership and
licenses. This application's license does not relicense teaching materials.
