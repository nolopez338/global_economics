# Third-party notices

All application runtime libraries are served locally. The authoritative copyright/license text is included beside each distribution.

| Distribution | Version | License | Local notice |
|---|---|---|---|
| pdf-lib, Copyright Andrew Dillon | 1.17.1 | MIT | `vendor/pdf-lib/LICENSE.md` |
| Mozilla PDF.js / pdfjs-dist | 6.5.438 | Apache-2.0 | `vendor/pdfjs-dist/LICENSE` |
| fflate, Copyright Arjun Barrett | 0.8.2 | MIT | `vendor/fflate/LICENSE` |

PDF.js auxiliary assets retain their upstream licenses in their respective directories. Standard fonts include Foxit (Apache-2.0) and Liberation (SIL Open Font License); CMaps retain Adobe notices. PDF.js's wasm directory includes its own upstream license/notice files for its bundled decoding components. See all `LICENSE*` and `NOTICE*` files under `vendor/pdfjs-dist/`. No maps or remote runtime code are required. Artifact URLs and SHA-256 checksums are in `vendor/manifest.json`.

The pdf-lib distribution contains standard-fonts 1.0.0, upng 1.0.1, pako 1.0.11, and tslib 1.11.1. Their upstream license/copyright notices are included in `vendor/pdf-lib/notices/` (MIT, MIT, MIT/Zlib, and Apache-2.0 respectively). These are already compiled into the bundled pdf-lib distribution; no additional runtime fetch occurs.

The optional Docker engine installs Debian packages and LibreOffice (MPL-2.0, with component-specific notices), Liberation fonts (SIL OFL), and DejaVu fonts (permissive font license). These are not checked into this repository. Package copyright notices are available in `/usr/share/doc/*/copyright` inside the built image; LibreOffice licensing is documented at https://www.libreoffice.org/about-us/licenses/ . Debian's individual package notices govern their redistribution.

Development-only browser automation uses Playwright 1.62.1 (Apache-2.0); it is not loaded by the application. ReportLab is an optional test fixture generator (BSD license), not a runtime library.
