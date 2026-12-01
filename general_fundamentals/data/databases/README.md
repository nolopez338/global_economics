# Student survey 1 snapshot

Source: `assets/data/survey_clean_data_extended.xlsx` only. Outputs are
`general_fundamentals/data/students_survey1.html` and `students_survey1.sqlite`.
Initial extraction: November 30, 2026 (America/Bogota). The exact extraction
timestamp and SHA-256 fingerprint are in `_metadata`, the embedded JSON, and
`students_survey1-validation.json`; each rebuild updates them.

From the repository root, with Python 3.9+, `openpyxl` (tested 3.1.5), and
IANA timezone data available:

```powershell
python general_fundamentals/data/databases/rebuild_students_survey1.py
```

The script reads formula text and cached results separately, never recalculates
the workbook, and rebuilds both outputs. Missing formula caches stay null and
are reported by cell address. This workbook has **zero formula cells**: derived
values are stored snapshots. Dates retain their spreadsheet calendar meanings;
the survey reference date is **2026-11-01**, not the extraction date. Rebuilding
does not recalculate ages or silently refresh the recorded derivations.

## Schema and mappings

Table names and original column names match the worksheets exactly. Original
values retain SQLite integer/real/text/null storage types without coercive column
affinities. Spreadsheet dates use ISO datetime strings in SQL and tagged
`{"$date":"YYYY-MM-DD"}` values in JSON, revived at UTC midnight for the UI.
Blank cells remain SQL NULL / JSON null; zero and negative values remain numeric.
Each table adds `_excel_row`, preserving original row position. Original header
row numbers, column order, preamble text and row counts are in `_sheet_mapping`
and the embedded `sheet_mapping` object.

| Worksheet / SQL table | Data rows | Relationship |
| --- | ---: | --- |
| Clean answers | 206 | One questionnaire per populated source row |
| Answer status | 8,652 | `clean_sheet_row` → Clean answers `_excel_row` |
| Data dictionary | 48 | `Column` → original answer column name |
| Derivation config | 15 | Original settings, values and meanings |
| Derived dictionary | 111 | `Field` → stored derived answer column name |
| Derived issues | 344 | `Source and clean row` → Clean answers `_excel_row` |

**The clean workbook has no original questionnaire IDs, student names or student
IDs.** Its config describes the earlier verified transfer, but the earlier
workbook is not an input. The extractor adds synthetic `questionnaire_id` keys,
`clean-row-N`, from the actual clean worksheet row number. They are not recovered
original IDs and are stable only while source row order stays the same. The
three related SQL tables carry these keys, with foreign keys to Clean answers.
Answer status additionally enforces uniqueness of `(questionnaire_id,
answer_column)`. Multiple issue records are preserved, never expanded into
respondent rows. In dashboard JSON only, the added issue key is named
`Questionnaire ID` to match the existing parser contract; SQL uses
`questionnaire_id`. Every original issue column remains intact.

`_metadata` records provenance, formula findings and extraction metadata.
`_workbook_parts(path, content)` archives every original OOXML ZIP member as a
BLOB, preserving exact workbook properties, styles, sheet XML, original date
serials, preambles, cell types, formulas/caches and other workbook metadata.
These archival parts also preserve original text containing replacement glyphs;
the extractor does not guess missing characters. No Audit table or audit records
are invented. The static parser explicitly allows the absent Audit worksheet;
all six present worksheets still undergo required-header and dictionary checks.
The teacher workbook parser continues to require Audit by default.

## Dashboard and privacy

Open the HTML directly or serve the repository. All data is embedded in a safely
escaped application/json script; local shared CSS/JS supply the original layout,
charts, statistics, accessible tables, themes and export behavior. No XLSX
runtime, workbook fetch, SQLite query or backend is needed. Retain the repository
asset paths when moving the page. Workbook text is inserted through textContent;
CSV export retains formula-injection protection. Default identity visibility is
off, and analysis CSV omits questionnaire IDs and identity columns until the
original control is enabled. Since this source has no personal identity fields,
those columns show unavailable when revealed. **Any identity fields embedded in
static HTML remain accessible in page source even when hidden in the interface.**

Source counts/categories and height missingness are computed from this snapshot.
Gender (including recorded Unknown) is available in category views and filters.
Quality filters retain the original answer-level dependency rules. Ranking
codes retain zero=unranked, null=unknown, consistent partial rankings, and stored
selected/points conventions. Issues recorded at question level (q16–q18) are
included with the corresponding ranking evidence. No plausibility exclusions
are added; stored age zero and negative enjoyment scores remain observations.

## Validation

Every rebuild checks unique questionnaire keys, unique status keys, complete
supplementary join coverage, per-sheet data row counts, SQLite integrity and
foreign keys, safe JSON round-trip, and **every embedded worksheet value against
its corresponding SQL record**. Preambles are metadata, not observations.
`students_survey1-validation.json` records these extraction checks.

Independent Python calculations matched SurveyCore n, mean, median, quartiles,
sample SD, min and max for sleep, height, math enjoyment, phone use and completed
age. Sleep has 201 usable / 5 unavailable; height 109 / 97; enjoyment 200 / 6.
Ranking (complete / partial / unavailable) and stored weighted totals matched:
Q16 167 / 18 / 21, 1,059 points; Q17 172 / 17 / 17, 1,089 points;
Q18 172 / 15 / 19, 1,082 points.

Headless Edge checks covered file:// initial loading, grade/class/quality and
additional filters, reset controls, histogram/ranking selection, all ranking
modes, categorical/box/scatter charts, empty results, detail search, identity
visibility, CSV/SVG downloads, theme switching and 1440px/390px layouts. Desktop,
mobile and dark renders were inspected. No browser errors, broken assets or
workbook/database/network data requests occurred. The original teacher core
suite has a pre-existing stale assertion expecting 158 source columns; the
teacher workbook has 159. All other 17 tests pass, and comparison with the
unmodified core confirms equivalent teacher parsing and statistical outputs.
