# Student group assignment

Canonical interface: [`index.html`](index.html).

Assign A–E group prefixes to portrait filenames and synchronize file_names.txt. Select the project folder containing grade10Pictures/, enable Grade Assigning, and use the group targets. Ordinary name editing remains available.

Native FileSystemFileHandle.move() is required for actual renames. The application explicitly reports unsupported capabilities and never substitutes copying or deleting the image. A read-only list fallback remains available.

Serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`
and open `http://127.0.0.1:8000/teacher/tools/student-group-assignment/index.html`.
The return bar links to [Tools](../index.html) and the teacher schedule.
For isolated extraction, use the return URL carried by the launch link, switch
to the original Tools tab, or follow the local return-help instructions.

Verification from the repository root:

```powershell
node teacher/tools/tests/hub.browser.cjs
```

Cross-tool browser checks use only synthetic data; see [Tools setup](../README.md).
