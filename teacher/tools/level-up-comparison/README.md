# Level-up comparison

Canonical interface: [`index.html`](index.html).

Compare C1–C10 between two exported CSV snapshots. The included historical comparison is preserved. To compare other work, select Before and After CSVs and choose Compare CSV files. Review unmatched, ambiguous, and conflicting records before interpreting changes.

Each CSV is limited to 5 MiB. Requires Student Name, Grade, Group, C1–C10, Total Periodo and % Periodo. Matching uses normalized name plus grade/group, preserving existing interpretation. Files stay in the browser.

Serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`
and open `http://127.0.0.1:8000/teacher/tools/level-up-comparison/index.html`.
The return bar links to [Tools](../index.html) and the teacher schedule.
For isolated extraction, use the return URL carried by the launch link, switch
to the original Tools tab, or follow the local return-help instructions.

Verification from the repository root:

```powershell
node teacher/tools/tests/hub.browser.cjs
```

Cross-tool browser checks use only synthetic data; see [Tools setup](../README.md).
