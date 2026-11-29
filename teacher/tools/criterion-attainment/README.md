# Criterion attainment

Canonical interface: [`index.html`](index.html).

Open a single CSV exported by assessment-extraction. Explore criterion attainment, passed-count distributions, class comparisons, and student drilldowns. CSV validation rejects missing/duplicate headings and malformed records.

CSV inputs include No., Student Name, Group, C1–C10, Total Periodo and % Periodo, with Grade supported. Nothing is uploaded. Historical CSVs remain in the dated folders one directory above.

Serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`
and open `http://127.0.0.1:8000/teacher/tools/criterion-attainment/index.html`.
The return bar links to [Tools](../index.html) and the teacher schedule.
For isolated extraction, use the return URL carried by the launch link, switch
to the original Tools tab, or follow the local return-help instructions.

Verification from the repository root:

```powershell
node teacher/tools/tests/hub.browser.cjs
```

Cross-tool browser checks use only synthetic data; see [Tools setup](../README.md).
