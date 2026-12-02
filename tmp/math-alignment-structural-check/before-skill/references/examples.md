# Examples and behavioral validation

These illustrative values and contexts are fixtures, not defaults for future work. Each before/after pair preserves its mathematical content. LaTeX snippets use `amsmath`; case 5 also uses `array`. Retain the host document's typography and numbering. Apply these decisions through native math capabilities in other formats.

## 1. Short calculation chain

Before:

```latex
\[
\begin{aligned}
p &= \frac38+\frac18\\
  &= \frac48\\
  &= \frac12\\
  &\approx 0.500
\end{aligned}
\]
```

After, when the whole chain fits comfortably:

```latex
\[
p=\frac38+\frac18=\frac48=\frac12\approx0.500
\]
```

Decision: one rendered row preserves the explicit sum, intermediate fraction, exact result, approximation sign, and rounding. A separate calculation next to it remains a separate procedure.

## 2. Corresponding multiplicative factors

Before:

```latex
\[
\begin{aligned}
K &= \frac12\cdot m\cdot v^2\\
  &= \frac12\cdot4\cdot(3)^2=18
\end{aligned}
\]
```

After:

```latex
\[
\begin{alignedat}{4}
K &{}={}& \frac12 &{}\cdot{}& m &{}\cdot{}& v^2 &\\
  &{}={}& \frac12 &{}\cdot{}& 4 &{}\cdot{}& (3)^2 &{}=18
\end{alignedat}
\]
```

Decision: the half, mass, and powered factor have genuine counterparts. Keep each powered factor intact; align factors and operators locally. The final result follows the substituted expression, without becoming a factor under the exponent.

## 3. Corresponding additive terms

Before:

```latex
\[
\begin{aligned}
s(t) &= s_0+v_0t+\frac12at^2\\
s(2) &= 1+3\cdot2+\frac12\cdot4\cdot2^2=15
\end{aligned}
\]
```

After:

```latex
\[
\begin{alignedat}{4}
s(t) &{}={}& s_0 &{}+{}& v_0t &{}+{}& \frac12at^2 &\\
s(2) &{}={}& 1 &{}+{}& 3\cdot2 &{}+{}& \frac12\cdot4\cdot2^2 &{}=15
\end{alignedat}
\]
```

Decision: align whole additive terms, allowing different internal structures. Do not split the final term into an unrelated set of character-position columns. The wider numerical terms determine the grid's width.

## 4. Product collapsing to one result

Before:

```latex
\[
\begin{aligned}
w &= \frac13\cdot\frac35\\
  &= \frac15
\end{aligned}
\]
```

After for a requested vertical evaluation pair, retain the same local group:

```latex
\[
\begin{aligned}
w &= \frac13\cdot\frac35\\
  &= \frac15
\end{aligned}
\]
```

Decision: the entire product corresponds to the single evaluated result. Ordinary relation alignment already aligns that expression group correctly. A factor grid with the result under one factor would be misleading. For consolidation alone, a single chain is also valid if width permits; preserve the requested vertical correspondence when both operations are requested and it aids reading.

## 5. Coordinated wrapping in a narrow region

Before, inside a narrow host region:

```latex
\[
\begin{aligned}
F(u,v) &= \alpha u^2+\beta v^2+\gamma uv\\
F(12,15) &= 4\cdot12^2+3\cdot15^2+2\cdot12\cdot15\\
  &= 576+675+360\\
  &= 1611
\end{aligned}
\]
```

After, when the full term grid is too wide but the following construction fits the actual region:

```latex
\[
\begin{array}{@{}>{\displaystyle}l@{}>{\displaystyle}l@{}
                  >{\displaystyle}r@{}>{\displaystyle}l@{}
                  >{\displaystyle}r@{}}
F(u,v) &{}={}& \alpha u^2 &{}+{}& \beta v^2\\
&&\multicolumn{3}{@{}l@{}}{\displaystyle{}+\gamma uv}\\
F(12,15) &{}={}& 4\cdot12^2 &{}+{}& 3\cdot15^2\\
&&\multicolumn{3}{@{}l@{}}{\displaystyle{}+2\cdot12\cdot15}\\
&{}={}&\multicolumn{3}{@{}l@{}}{\displaystyle576+675+360}\\
&{}={}&\multicolumn{3}{@{}l@{}}{\displaystyle1611}
\end{array}
\]
```

Decision: corresponding forms wrap at the same additive boundary. The two continuation terms share a group anchor. Keep complete expressions in reading order rather than interleaving a numerical continuation into a symbolic expression. The later evaluated sum spans the term columns; forcing it into one factor column would unnecessarily widen the whole grid. More rows are justified by local width. Empty leading cells here continue the expression under its existing left-hand side and relation, not under imaginary missing factors.

## 6. Piecewise width includes conditions

Before:

```latex
\[
f(x)=\begin{cases}
\begin{aligned}x^2+2x+1,&\\-2\le x<0,&\end{aligned}\\
\begin{aligned}\displaystyle\frac{1}{1+x^2},&\\0\le x\le3.&\end{aligned}
\end{cases}
\]
```

After, only when the complete construction fits:

```latex
\[
f(x)=\begin{cases}
x^2+2x+1, & -2\le x<0,\\
\displaystyle\frac{1}{1+x^2}, & 0\le x\le3.
\end{cases}
\]
```

Decision: restore each expression/condition pair to a branch row while retaining signs, endpoints, punctuation, and fraction style. The function name, relation, brace, widest expression, condition column, and gap all contribute to the width. In a narrower host, keep a coherent branch-local wrap instead. These are separate branches, not substitution counterparts.

## 7. Counterexample: ordinary algebraic derivation

Before and after:

```latex
\[
\begin{aligned}
2(x+3) &= 10\\
2x+6 &= 10\\
2x &= 4\\
x &= 2
\end{aligned}
\]
```

Decision: these are rearrangements of an equation. Keep ordinary relation alignment; do not grid `2`, `x`, `6`, and `4` as if one row substituted values into another. Do not connect all right and left sides with equality signs to obtain a shorter but false chain. The same exclusion applies to ordinary differentiation, inequality manipulation, and width-only continuation.

## Repeatable behavioral check

Copy the snippets into an isolated temporary document with `amsmath` and `array`, retaining native source before and after. Render both versions in a normal-width host, and test case 5 in a deliberately narrower host. Measure the full and wrapped constructions first: the chosen narrow test region must reject the full grid and comfortably accommodate the wrapped version in the test font. Repeat with a changed local width or a longer component to test decisions rather than memorized outputs. Retain a negative control: a deliberately overwide unwrapped block should fail the width/visual review, and a false factor mapping in case 7 should fail the semantic review even if it fits.

For an independent forward test, give an agent only the skill, a realistic request, and raw before material in the temporary workspace. Do not supply the desired after snippets or suspected problems as the task's answer. Use the examples afterward as a review oracle, allowing alternative faithful layouts.

Assess observable outcomes:

- Compare every mathematical token and reasoning stage, allowing only layout syntax differences; inspect structured source manually rather than stripping nested macros with a broad regex. Check units, approximations, conditions, labels, references, prose, and boundaries as well as results.
- Open every affected rendered page or slide. Verify actual term anchors, intercell operator spacing, exponent attachment, fraction size, coherent wrapping, branch conditions, readability, and absence of clipping/collisions. Expand inspection when reflow affects subsequent pages.
- Measure complete blocks against their host as a supplemental check. Include a case whose widest shared columns come from different rows; each row fitting separately must not be treated as evidence that the grid fits.
- Confirm the product collapse stays grouped and the ordinary derivation stays outside fine-grained substitution alignment. A visually neat but semantically false grid fails.
- Check preserved navigation and typography after building enough passes for references. A source-only trial should report that it was not rendered.

Do not treat the literal after code, a particular row count, or a clean compilation log as the acceptance criterion. A different arrangement passes if it preserves the mathematics and makes the intended relationships readable within the actual host.
