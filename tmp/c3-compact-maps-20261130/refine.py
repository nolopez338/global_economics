"""Task-specific refinements after the first normal-size page review."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[2]
p=root/'book/grade11/term_2/1-practice_activities/G11_T2_L1_C3_practice.tex'
s=p.read_text(encoding='utf-8')
# Long graph headings and navigation occupy separate lines, with positive space.
s=s.replace(r'\hfill\hyperref[prob:c3-',r'\par\noindent\hfill\hyperref[prob:c3-')
# Keep the advanced summary and return navigation together without shrinking type.
start=s.index('% BEGIN C3 DIAGRAMS: sol:c3-3')
stop=s.index('% END C3 DIAGRAMS: sol:c3-3',start)
part=s[start:stop].replace('[mode=compact]','[mode=compact,row gap=4mm]')
s=s[:start]+part+s[stop:]
# The comparison and budget are distinct symbolic families, but can share a page.
s=s.replace('\\clearpage\nFor the \\hyperref[diag:c3-budget-detail]{distinct budget family}', 'For the \\hyperref[diag:c3-budget-detail]{distinct budget family}')
# Preserve formula/label cohesion in the wide budget cards.
s=s.replace('MoE $=', 'MoE~$=')
# Clarify the centre is carried to the endpoint stage; arrows need not repeat that input.
s=s.replace('A shared input card feeds both cases.', 'A shared input card feeds both cases; its centre is carried unchanged to the endpoint cards.')
p.write_text(s,encoding='utf-8')
variant=root/'tmp/c3-compact-maps-20261130/disabled-source/G11_T2_L1_C3_practice.tex'
variant.write_text(s.replace('% \\GTenHighlightsfalse % Uncomment to disable instructional highlights.','\\GTenHighlightsfalse % Isolated review variant.'),encoding='utf-8')
