# Student portraits & name practice

Canonical interface: [`index.html`](index.html).

Read-only PNG portrait gallery with A–E group filters, filename search, sorting, and name-recall practice. Choose a folder containing PNG portraits; files remain on the device. This workflow does not rename files.

The folder picker uses browser file inputs. Practice requires a nonempty portrait selection.

Serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`
and open `http://127.0.0.1:8000/teacher/tools/student-portraits/index.html`.
The return bar links to [Tools](../index.html) and the teacher schedule.
For isolated extraction, use the return URL carried by the launch link, switch
to the original Tools tab, or follow the local return-help instructions.

Verification from the repository root:

```powershell
node teacher/tools/student-portraits/tests/student-name-matcher.test.js
```

Cross-tool browser checks use only synthetic data; see [Tools setup](../README.md).
