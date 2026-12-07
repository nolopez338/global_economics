from pathlib import Path
root = Path(__file__).resolve().parents[2]
review = Path(__file__).resolve().parent
s = (root / 'book/fundamentals/mathematics_notation_posters.tex').read_text(encoding='utf-8')
for name in ('off', 'native', 'metrics'):
    (review/name).mkdir(exist_ok=True)
off = s.replace('\\PosterHighlightstrue', '\\PosterHighlightsfalse', 1)
(review/'off/posters-off.tex').write_text(off, encoding='utf-8')
# Same final content/layout, with only the two new overlay helpers replaced by
# native expressions. Exact rendering equality tests internal glyph positions.
native = off.replace('\\begin{document}', r'''
\renewcommand{\notationjuxtaposition}{}
\renewcommand{\notationroot}[2][]{\ifstrempty{#1}{\sqrt{#2}}{\sqrt[#1]{#2}}}
\begin{document}''', 1)
(review/'native/posters-native.tex').write_text(native, encoding='utf-8')
preamble = s.split('\\begin{document}', 1)[0]
fixture = [preamble, r'\input{' + (root/'.agents/skills/update-latex-complete/scripts/assert_math_metrics.tex').as_posix() + '}', r'\begin{document}']
cases = [('3x', r'3\notationjuxtaposition x'), ('2(4)', r'2\notationjuxtaposition(4)')]
for index, radicand in [('', 'a'), ('', '9'), ('3', 'a'), ('3', '-8'), ('n', 'a'), ('4', '16'), ('5', '-32')]:
    opt = f'[{index}]' if index else ''
    cases.append((rf'\sqrt{opt}{{{radicand}}}', rf'\notationroot{opt}{{{radicand}}}'))
for application in ['f(3)', 'f(-2)', 'g(9)', 'g(16)', r'\beta(3)', r'\beta(-1)']:
    cases.append((application, rf'\notationhighlight{{{application}}}'))
count = 0
for size in ['12.4', '12.8', '13', '14']:
    fixture.append(r'\fontsize{' + size + r'}{16}\selectfont')
    for toggle in ['true', 'false']:
        fixture.append('\\PosterHighlights' + toggle)
        for style in ['display', 'text', 'script', 'scriptscript']:
            for j, (plain, overlay) in enumerate(cases):
                for context, a, b in [('bare', plain, overlay), ('context', f'2+{plain}^2=4', f'2+{overlay}^2=4')]:
                    count += 1
                    fixture.append(r'\AssertMathMetrics{' + f'{size}-{toggle}-{style}-{j}-{context}' + '}' + '{$\\'+style+'style '+a+'$}' + '{$\\'+style+'style '+b+'$}')
            count += 1
            fixture.append(r'\AssertMathMetrics{' + f'{size}-{toggle}-{style}-signed-result-context' + '}' + '{$\\'+style+r'style 2(-1)+1=\notationhighlight{-1}$}' + '{$\\'+style+r'style 2(-1)+1=\ifPosterHighlights\mathpalette\highlightbackground{{}-1}\fi-1$}')
fixture += ['Metrics verified.', r'\end{document}']
(review/'metrics/metrics.tex').write_text('\n'.join(fixture), encoding='utf-8')
(review/'metrics/fail.tex').write_text(r'''\documentclass{article}
\input{''' + (root/'.agents/skills/update-latex-complete/scripts/assert_math_metrics.tex').as_posix() + r'''}
\begin{document}
\AssertMathMetrics{known-width-failure}{$x$}{$x\kern1pt$}
\end{document}
''', encoding='utf-8')
print(f'Prepared off/native variants and {count} exact metric assertions.')
