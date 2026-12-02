# Other editable formats and tool limits

Use the same classification, correspondence, preservation, and local-width decisions as for LaTeX. First inspect the native equation model and the actual editing and rendering capabilities of the available tools.

| Format or capability | Supported approach | Limitation to resolve or report |
| --- | --- | --- |
| Word or another native word processor | Preserve editable equations; use native equation arrays or alignment points for local relations and corresponding terms. Render with a compatible document engine. | A library that edits paragraphs may not support the equation tree. Do not replace it with plain text or images, or assume a paragraph tab aligns internal mathematical terms. |
| Editable slide presentation | Work within the actual placeholder or text-box width. Use native equation structures and alignment where available; render all affected slides. | Some APIs expose only text or images. Manual x-coordinates, text boxes for individual factors, and spaces are not substitutes for mathematical alignment. |
| HTML, MathML, or a renderer supporting mathematical source | Use supported native math alignment structures; preserve semantic mathematics and inspect the actual browser or export at the intended width. | MathJax/KaTeX dialects and export renderers may support different environments. Verify support instead of assuming full LaTeX compatibility. |
| Markdown with mathematical source | Edit supported math environments and render in the intended viewer. | Plain Markdown previews may not render mathematics, and viewers can differ in width and equation support. Report which renderer was checked. |
| PDF or raster image only | Obtain or locate the editable original, or report the source limitation. | A final-format file alone is insufficient for faithful native equation editing. Do not reconstruct notation, flatten editable equations, or claim source-level preservation from extracted text. |

Where equation editing is supported but fine-grained alignment is not, a coherent compact chain or ordinary relation alignment may still be possible. Apply only supported operations within the request and disclose the remaining limitation. Do not simulate columns with repeated spaces, font changes, negative spacing, or absolute-position padding.

Retain the document's existing equation font, display/text style, numbering, anchors, and navigation. Test the rendering path actually used for delivery; a successful conversion can still change mathematical typography or pagination. If rendering is unavailable, describe the source work and unverified visual aspects accurately. An explicit source-only request requires no rendering.
