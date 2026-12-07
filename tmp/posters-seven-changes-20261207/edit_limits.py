from pathlib import Path
p = Path('book/fundamentals/mathematics_notation_posters.tex')
s = p.read_text(encoding='utf-8')
start = s.index('% --- Limits and approaching values:')
end = s.index('% --- Change and derivatives ---', start)
s = s[:start] + r'''% --- Limits and approaching values: left table, then right table ---
\sectionheading{Limits and approaching values}
\begingroup
\calculusrowpadding{0.7mm}
\renewcommand{\SymbolColumnFraction}{.22}
\renewcommand{\MeaningColumnFraction}{.36}
\noindent\begin{minipage}[t]{.49\linewidth}\vspace{0pt}
\notationtable{
\notationrow
  {x\mathrel{\notationhighlight{\mathord{\to}}}a}
  {\conceptmeaning{Approaching a finite input}{\meaningexplanation{Inputs get arbitrarily close to $a$; different from $x=a$.}}}
  {$x\mathrel{\notationhighlight{\mathord{\to}}}2$: $x$ approaches $2$.\par $x=2$: exactly $2$.}
\notationrow
  {\begin{gathered}x\to a^{\notationhighlight{-}}\\x\to a^{\notationhighlight{+}}\end{gathered}}
  {\conceptmeaning{Left and right approach}{\meaningexplanation{Left: $x<a$; right: $x>a$. Superscripts show the approach side, not the sign of $f(x)$.}}}
  {$x\to2^{\notationhighlight{-}}$: use $x<2$.\par $x\to2^{\notationhighlight{+}}$: use $x>2$.}
\notationrow
  {\begin{gathered}\mathop{\notationhighlight{\mathord{\lim}}}\limits_{x\to a}f(x)\\{}=L\end{gathered}}
  {\conceptmeaning{Finite limit}{\meaningexplanation{Nearby domain inputs $x\ne a$ give outputs approaching $L\in\mathbb R$. Both one-sided limits must equal $L$. The value $f(a)$ may differ from $L$ or be undefined.}}}
  {\examplemath[l]{\lim_{x\to2^-}x^2=4=\lim_{x\to2^+}x^2;\\\mathop{\notationhighlight{\mathord{\lim}}}_{x\to2}x^2=4.}\par
   $\lim_{x\to1}\frac{x^2-1}{x-1}=2$:\par
   quotient $=x+1$ for $x\ne1$; undefined at $x=1$.}
}
\end{minipage}\hfill
\begin{minipage}[t]{.49\linewidth}\vspace{0pt}
\notationtable{
\notationrow
  {\begin{gathered}\lim_{x\to a^-}f(x)\\{}\ne\lim_{x\to a^+}f(x)\\\notationhighlight{\text{DNE}}\end{gathered}}
  {\conceptmeaning{Unequal one-sided limits}{\meaningexplanation{The two-sided limit does not exist (DNE).}}}
  {For $g(x)=|x|/x$, $x\ne0$:\par
   \examplemath[l]{\lim_{x\to0^-}g(x)=-1;\\\lim_{x\to0^+}g(x)=1.}\par
   $-1\ne1$: two-sided limit DNE.}
\notationrow
  {\begin{gathered}x\to\notationhighlight{+\infty}\\x\to\notationhighlight{-\infty}\end{gathered}}
  {\conceptmeaning{Inputs without bound}{\meaningexplanation{Inputs grow without bound in the positive or negative direction; no finite target $a$.}}}
  {\examplemath[l]{\lim_{x\to+\infty}\frac1x=0;\\\lim_{x\to-\infty}\frac1x=0.}}
\notationrow
  {\begin{gathered}f(x)\to\notationhighlight{+\infty}\\f(x)\to\notationhighlight{-\infty}\end{gathered}}
  {\conceptmeaning{Outputs without bound}{\meaningexplanation{Outputs grow without bound in the positive or negative direction. An infinite-limit statement is not a finite real limit.}}}
  {\examplemath[l]{\lim_{x\to a}\frac1{(x-a)^2}=+\infty;\\\lim_{x\to0^+}\frac1x=+\infty;\\\lim_{x\to0^-}\frac1x=-\infty.}}
}
\end{minipage}\par
\endgroup
\vspace{3.1mm}
''' + s[end:]
s = s.replace('PropertyNONEXISTENT', '')
s = s.replace('$p(x)$ is a property or condition: true or false for each eligible $x$. ``Binary\'\' means two truth values, not two inputs. An element belongs exactly when $p(x)$ is true. For $p(x):x\\leq2$ in $U$, true for $2$, false for $3$.',
              'Property $p(x)$ is true or false for each eligible $x$ (binary truth, not two inputs). Membership means $p(x)$ is true. In $U$, $p(x):x\\leq2$ holds for $2$, but not $3$.')
p.write_text(s, encoding='utf-8')
