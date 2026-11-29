# Student picture manager

Canonical interface: [`index.html`](index.html).

Review PNG filenames and synchronize file_names.txt. Select the project folder containing grade10Pictures/ and its filename list; editing requires explicit browser filesystem permission. Read-only fallback accepts selected PNGs and a TXT list and downloads a reconciled text file.

Chrome/Edge on HTTPS or localhost commonly expose directory access. Existing collision checks and confirmation prompts remain.

Serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`
and open `http://127.0.0.1:8000/teacher/tools/student-picture-manager/index.html`.
The return bar links to [Tools](../index.html) and the teacher schedule.
For isolated extraction, use the return URL carried by the launch link, switch
to the original Tools tab, or follow the local return-help instructions.

Verification from the repository root:

```powershell
node teacher/tools/tests/hub.browser.cjs
```

Cross-tool browser checks use only synthetic data; see [Tools setup](../README.md).
