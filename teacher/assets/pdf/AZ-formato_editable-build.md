# AZ editable form: build and verification

## Compile

Run from `teacher/assets/pdf` with TeX Live 2025 or an equivalent XeLaTeX installation:

```powershell
xelatex -interaction=nonstopmode -halt-on-error AZ-formato_editable.tex
xelatex -interaction=nonstopmode -halt-on-error AZ-formato_editable.tex
```

The second pass settles TikZ's page anchors. The resulting PDF belongs beside the source. Required packages are `fontspec`, `geometry`, `graphicx`, `tikz` (PGF), and `eso-pic`. Required font families are Microsoft **Arial**, including bold, and **Book Antiqua** regular. Both families were available and embedded successfully; no required fonts were unavailable or substituted. The build does not use the repository's course preambles.

`AZ-formato_editable-logo.pdf` must remain beside the source. It is a transparent, monochrome vector derivative of the canonical `book/preamble/logo_wire.svg`, with its 153 × 153 viewBox and proportions preserved. It contains paths only, with no raster images, fonts, or painted background. To regenerate it, run `python teacher/assets/pdf/AZ-formato_editable-logo.py` from the repository root (Python dependencies: `lxml`, `reportlab`). Regenerate after any change to the canonical SVG; do not edit the derivative directly.

## Word source inspection

The authoritative DOCX was opened read-only in Microsoft Word and exported to PDF. Its `document.xml`, `styles.xml`, `fontTable.xml`, `settings.xml`, theme, relationships, and embedded JPEG were inspected before LaTeX implementation. Inherited styles were resolved against the rendered export rather than inferred solely from direct run properties.

- Paper: 612 × 936 PDF points, or 8.5 × 13 inches; section margins: 36 points (0.5 inch).
- Word produced **three pages**: the two form variants, then a visually blank page caused by the trailing empty paragraphs. All three pages are preserved.
- The main tables each contain three columns and **44 rows**: one heading row plus 43 writing rows. They use automatic layout, not fixed layout. XML percentage widths, preferred grid widths, minimum row heights, and cell borders do not alone determine the rendered dimensions.
- The title inherits Arial bold, with italic and double underline explicitly disabled on the visible text. Its effective size is 12 points; the 14-point paragraph-mark formatting applies only to trailing whitespace. The metadata uses Arial 9 points. Fields and the first two table headings export at 9.96 points (Word's nominal 10-point formatting); the last heading exports at 8.04 points. Version labels use inherited **Book Antiqua**, exported at 9.96 points. Times New Roman occurs in whitespace in the Word header, with no visible text requiring that family in the LaTeX output.
- The main heading row has gray fill (`C0C0C0`, exported as approximately 0.753 gray) and double rules. Effective rules are 0.72 points; the header table uses 0.48-point rules. The body table's outer ink bounds are approximately x = 35.64 to 575.26 points. Its double heading border extends approximately x = 34.92 to 575.98 points.
- Word's writing rows render mostly 15.84 points high, including their rules, rather than the XML's 15.1-point minimum. Device rounding produces small variations, retained in separate row schedules. The second variant's fifth writing row has a shorter 15.72-point effective height.
- The crest is 50.25 × 50.25 points, or approximately **0.69792 inches square**, at x = 58.75 points. Its top is 58.13 points on page 1 and 70.55 points on page 2.
- Header ink begins at y = 48.48 points on page 1 and 60.84 points on page 2. Main heading ink begins at y = 156.26 and 167.78 points, respectively. These unequal offsets are preserved.
- Variant 1 retains the 41 underscores for the name, eight for grade, and six for group. Variant 2 retains ten name underscores, underlined grade `10` with its trailing underlined space, and the short `_ __` group field. Its version label is much closer to the table than in variant 1.

## Editable structure

The document uses native LaTeX text and TikZ rules, with reusable `FormHeader`, `TableHeading`, `FormRow`, field, and version-label commands. Each `FormRow[height]{date}{description}{responsible}` has three editable cells; all 43 calls in each variant are present explicitly so an individual row can be filled. Dimensions are in PDF points (72 per inch). Entries are fixed-position single lines; when adapting the blank form, keep text inside its cell or deliberately change the row layout. The delivered document contains no screenshots of text or tables.

## Rendered comparison

The final XeLaTeX PDF and Microsoft Word baseline were rendered with the same PDFium renderer at **144 dpi**, producing 1224 × 1872 images for every page. Every baseline and candidate page was visually inspected. Per-page difference images and 50% overlays were used to refine the baseline positions, font advances, field lines, row heights, gray fill, and double borders. The existing repository comparison helper was reused without modification.

Final strict comparison (any changed RGB pixel, including antialiasing):

| Page | Changed pixels | Percentage of page | Result |
| --- | ---: | ---: | --- |
| 1 | 14,991 | 0.654% | Close visual match; not pixel-identical |
| 2 | 14,978 | 0.654% | Close visual match; not pixel-identical |
| 3 | 0 | 0% | Pixel-identical blank page |

These percentages include the large white areas and are diagnostic counts, not a claim of perceptual similarity. Remaining differences are concentrated in small character-advance/antialiasing differences, a few double-border junctions and subpixel edge rounding, and the crest. The requested SVG has clean traced contours; Word embeds a 153 × 153 JPEG with softer edges and compression artifacts. The vector crest consequently looks crisper and differs slightly in its traced lettering and interior contours. No identical-rendering claim is made for the two form pages.

The final compile log has no warnings, missing glyphs/fonts, or overfull/underfull boxes. PDF text extraction confirms the Spanish title, accents, metadata, field variants, headings, and version labels. Both writing-row counts and all three physical page sizes were checked. The final PDF corresponds to the final source.

Task-local evidence is in `tmp/az_form_rebuild`: Word baseline, expanded XML, measurements, compile log, and `comparison-refined` page images, overlays, differences, and JSON report. No reusable validation assets were changed, and unrelated existing work was left untouched.
