# Assessment extraction

Canonical interface: [`index.html`](index.html).

The HTML interface runs the existing extraction engine through an explicit loopback upload. It supports school HTML-based XLS and XLSX, and binary XLS with optional xlrd. Downloaded ZIPs contain individual CSVs, Unified_Extracted.csv and csv-manifest.json. Source files are never changed by the UI.

Launch with python teacher/tools/assessment-extraction/launch.py from the repository root (Python 3.10+; default port 8766). Use --port or --no-browser as needed. Static hosting presents accurate launch instructions; it cannot run Python. The CLI engine also remains available at the old teacher/tools/extract_results.py path.

Serve the repository root with `python -m http.server 8000 --bind 127.0.0.1`
and open `http://127.0.0.1:8000/teacher/tools/assessment-extraction/index.html`.
The return bar links to [Tools](../index.html) and the teacher schedule.
For isolated extraction, use the return URL carried by the launch link, switch
to the original Tools tab, or follow the local return-help instructions.

Verification from the repository root:

```powershell
python -B teacher/tools/assessment-extraction/test_extraction.py
```

Cross-tool browser checks use only synthetic data; see [Tools setup](../README.md).
