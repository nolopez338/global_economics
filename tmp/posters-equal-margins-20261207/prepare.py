"""One-off, explicit spacing budget for the four supplied posters."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'baseline.tex').read_text(encoding='utf-8')
s=s.replace('A3 dimensions unless explicitly marked physical','canvas dimensions unless explicitly marked physical')
s=s.replace('paperheight=420mm,portrait,hmargin=6mm,top=7mm,bottom=7mm','paperheight=454.235294mm,portrait,hmargin=6mm,top=6.15mm,bottom=6mm')
a=s.index('% Retain the measured A3 composition:')
b=s.index('\\pgfpagesdeclarelayout',a)
s=s[:a]+'''% Keep the original 297 mm logical width and 6 mm horizontal margins.
% Logical canvas: 297 x 454.235294 mm. At the unchanged uniform scale
% 215.9/297 = 0.726936027, it maps to 215.9 x 330.2 mm (612 x 936 PDF pt).
% Center is the physical sheet center; there is no extra unmapped top/bottom
% band. Logical top=6.15 mm accounts for the title's visible glyph bearing;
% the visible target is the existing 6 mm horizontal margin x scale = 4.362 mm.
% Every page has its own measured spacing allocation below. No typography,
% graph dimensions, horizontal widths, or mathematical coordinates are scaled
% independently. Page-local groups retain all measured-cell dispatch overrides.
'''+s[b:]
s=s.replace('\\pgfpageslogicalpageoptions{1}{scale=0.726936027,','\\pgfpageslogicalpageoptions{1}{original width=297mm,original height=454.235294mm,\n    scale=0.726936027,')
start=s.index('% A-1 only:')
end=s.index('\\patchcmd{\\posterheader}',start)
s=s[:start]+'''% A-1 spacing budget: General notation and its measured logical rows;
% Sets/Number systems and notes; both Greek groups and constants; local gaps.
\\begingroup
'''+s[end:]
start=s.index('% A-2 only:')
end=s.index('% Heading gaps',start)
s=s[:start]+'''% A-2 spacing budget: function cells/graphs, synchronized reference rows,
% probability contexts, tall reference cells, and nested independence rows.
\\ifpgfphysicalpageempty\\else\\pgfshipoutphysicalpage\\fi
\\begingroup
\\patchcmd{\\posterheader}{\\vspace{2mm}}{\\vspace{2.3mm}}{}{}
\\patchcmd{\\posterheader}{\\vspace{3mm}}{\\vspace{3.5mm}}{}{}
'''+s[end:]
start=s.index('% B-1 only:')
end=s.index('\\posterheader{B-1',start)
s=s[:start]+'''% B-1 spacing budget: sequence and sum rows independently, contexts,
% stacked expansions, indexed-term labels, parallel worked panels, and footer.
\\patchcmd{\\posterheader}{\\vspace{2mm}}{\\vspace{2.5mm}}{}{}
\\patchcmd{\\posterheader}{\\vspace{3mm}}{\\vspace{3.5mm}}{}{}
'''+s[end:]
start=s.index('% Flush the held B-1 sheet')
end=s.index('\\selectposterpalette{B}',start)
s=s[:start]+'''% Flush B-1 before entering B-2's independent spacing group.
\\pgfshipoutphysicalpage
\\makeatletter\\global\\pgf@holdingphysicalpagefalse\\makeatother
\\begingroup
% B-2 spacing budget: limits paragraphs, differentiated table header/body
% padding, tall integral cells, picture captions, reference rows, and footer.
\\patchcmd{\\posterheader}{\\vspace{2mm}}{\\vspace{2.2mm}}{}{}
\\patchcmd{\\posterheader}{\\vspace{3mm}}{\\vspace{3.3mm}}{}{}
'''+s[end:]
s=s.replace('\\end{document}', '\\newpage\n\\pgfshipoutphysicalpage\n\\makeatletter\\global\\pgf@holdingphysicalpagefalse\\makeatother\n\\endgroup\n\\end{document}')
marks=['% PAGE A-1:', '% PAGE A-2:', '% PAGE B-1:', '% PAGE B-2:']
pos=[s.index(m) for m in marks]+[len(s)]
pre=s[:pos[0]]
pages=[s[pos[i]:pos[i+1]] for i in range(4)]
def replace(page,old,new,count=None):
    assert old in pages[page],(page,old)
    pages[page]=pages[page].replace(old,new) if count is None else pages[page].replace(old,new,count)

# A-1: preserve paired/triple measurement and apply both height and depth.
for old,new in [('vspace{2.5mm}','vspace{2.8mm}'),('vspace{3.5mm}','vspace{4mm}'),
                ('+0.22mm','+0.32mm'),('vspace{0.4mm}\\ExampleFont','vspace{0.65mm}\\ExampleFont'),
                ('#1\\par\\vspace{0.4mm}','#1\\par\\vspace{0.65mm}'),
                ('{\\vspace{1.1mm}}','{\\vspace{1.4mm}}'),
                ('{\\RowPadding}{1.4mm}','{\\RowPadding}{1.8mm}'),
                ('{\\RowPadding}{1.22mm}','{\\RowPadding}{1.57mm}'),
                ('{\\RowPadding}{1.74mm}','{\\RowPadding}{1.99mm}'),
                ('{\\RowPadding}{1.45mm}','{\\RowPadding}{1.8875mm}'),
                ('\\par\\vspace{1.4mm}','\\par\\vspace{1.8mm}'),
                ('}\\vspace{1.4mm}','}\\vspace{1.8mm}'),
                ('\\end{tabularx}\\par\\vspace{0.8mm}','\\end{tabularx}\\par\\vspace{1.2mm}')]:replace(0,old,new)
# A-2: row padding stays synchronized across each table's original columns.
for old,new in [('vspace{1.1mm}','vspace{1.3mm}'),
                ('{\\RowPadding}{0.45mm}','{\\RowPadding}{0.8mm}'),
                ('vspace{2.5mm}','vspace{3.1mm}'),
                ('{\\RowPadding}{0.15mm}','{\\RowPadding}{0.25mm}'),
                ('vspace{0.3mm}','vspace{0.6mm}'),
                ('vspace{0.8mm}','vspace{1.05mm}'),
                ('vspace{1.2mm}','vspace{1.5mm}'),
                ('{\\RowPadding}{0.50mm}','{\\RowPadding}{0.8mm}'),
                ('+0.65mm','+0.8mm'),
                ('{\\RowPadding}{0.25mm}\\centeredcell{#1}\\endgroup}\n\\newcommand{\\probabilityrow}',
                 '{\\RowPadding}{0.4mm}\\centeredcell{#1}\\endgroup}\n\\newcommand{\\probabilityrow}')]:replace(1,old,new)
# Introductory prose and all three graph cells inherit this local paragraph gap.
replace(1,'\\setlength{\\RowPadding}{0.8mm}\n\\renewcommand{\\arraystretch}{1}',
        '\\setlength{\\RowPadding}{0.8mm}\n\\setlength{\\parskip}{0.25mm}\n\\renewcommand{\\arraystretch}{1}',1)
# B-1: distinct sequence, partial-sum, and worked-example budgets.
for old,new in [('vspace{0.7mm}','vspace{0.9mm}'),
                ('vspace{1.1mm}','vspace{1.5mm}'),
                ('vspace{0.4mm}','vspace{0.7mm}'),
                ('vspace{0.5mm}','vspace{0.7mm}'),
                ('{\\RowPadding}{1.1mm}','{\\RowPadding}{1.6mm}'),
                ('{\\RowPadding}{1.2mm}','{\\RowPadding}{1.7mm}'),
                ('{\\RowPadding}{2mm}','{\\RowPadding}{2.4mm}'),
                ('vspace{3.8mm}','vspace{4.3mm}'),
                ('vspace{1.8mm}','vspace{2.1mm}'),
                ('\\[1.8mm]','\\[2.1mm]'),
                ('\\kern3.5pt','\\kern4.2pt'),('\\kern1.5pt','\\kern1.8pt'),
                ('vspace{0.6mm}','vspace{1mm}')]:replace(2,old,new)
# B-2: independent paragraph, body/header, bounds, panels and reference spacing.
for old,new in [('vspace{0.7mm}','vspace{0.8mm}'),('vspace{1.1mm}','vspace{1.3mm}'),
                ('vspace{0.6mm}','vspace{0.8mm}'),
                ('{\\RowPadding}{0.65mm}','{\\RowPadding}{0.8mm}'),
                ('{\\parskip}{0.3mm}','{\\parskip}{0.5mm}'),
                ('vspace{1mm}','vspace{1.2mm}'),
                ('vspace{1.5mm}','vspace{1.8mm}'),
                ('vspace{2.7mm}','vspace{3.1mm}'),
                ('\\calculusrowpadding{0.9mm}','\\calculusrowpadding{1.2mm}'),
                ('\\calculusrowpadding{1.5mm}','\\calculusrowpadding{1.8mm}'),
                ('\\calculusrowpadding{1mm}','\\calculusrowpadding{1.25mm}'),
                ('{\\parskip}{0.6mm}','{\\parskip}{0.8mm}'),
                ('{\\RowPadding}{1mm}\n% Reference-only','{\\RowPadding}{1.35mm}\n% Reference-only')]:replace(3,old,new)
# The limits table has its own padding, separate from calculus headers.
replace(3,'\\setlength{\\RowPadding}{0.8mm}\n\\renewcommand{\\paddedcell}',
        '\\setlength{\\RowPadding}{0.95mm}\n\\renewcommand{\\paddedcell}',1)
s=pre+''.join(pages)
target=root.parents[1]/'book/fundamentals/mathematics_notation_posters.tex'
with target.open('w',encoding='utf-8',newline='\n') as f:f.write(s)
print(target)
