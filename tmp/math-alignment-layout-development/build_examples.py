"""Temporary development harness: extract fenced fixture pairs, no math rewriting."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
text = (root / 'stage/references/examples.md').read_text(encoding='utf-8')
sections = re.split(r'^## [1-7]\. ', text, flags=re.M)[1:]
header = r'''\documentclass[11pt]{article}
\usepackage[margin=25mm]{geometry}
\usepackage{amsmath,array,hyperref}
\begin{document}
'''
pages = []
for index, section in enumerate(sections, 1):
    title = section.splitlines()[0]
    blocks = re.findall(r'```latex\n(.*?)\n```', section, re.S)
    assert len(blocks) in (1, 2), (index, len(blocks))
    before, after = blocks[0], blocks[-1]
    content = f'\\section*{{{index}. {title}}}\n\\subsection*{{Before}}\n'
    if index == 5:
        content += '\\noindent\\begin{minipage}{160pt}\n' + before + '\n\\end{minipage}\n'
    else:
        content += before
    content += '\n\\subsection*{After}\n'
    if index == 5:
        content += '\\noindent\\begin{minipage}{160pt}\n' + after + '\n\\end{minipage}\n'
    else:
        content += after
    pages.append(content)
(root / 'examples.tex').write_text(header + '\n\\newpage\n'.join(pages) + '\n\\end{document}\n', encoding='utf-8')
print('Extracted seven before/after cases into isolated examples.tex')
