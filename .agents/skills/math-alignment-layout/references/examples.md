# Examples and behavioral validation

These illustrative values and contexts are fixtures, not defaults for future work. Each before/after pair preserves its mathematical content. LaTeX snippets use `amsmath`; case 5 also uses `array`. Retain the host document's typography and numbering. Consolidation, structural alignment, and substitution alignment are independently selectable; the examples illustrate their coordination, not a requirement to apply all three. Apply these decisions through native math capabilities in other formats.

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

Decision: the entire product corresponds to the single evaluated result. Structural relation alignment already aligns that expression group correctly. A factor grid with the result under one factor would be misleading. For consolidation alone, a single chain is also valid if width permits; when consolidation is combined with either alignment operation, preserve useful requested vertical correspondence.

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

Decision: corresponding forms wrap at the same additive boundary. The primary equalities retain a structural anchor; the two continuation terms share an expression-group anchor. Keep complete expressions in reading order rather than interleaving a numerical continuation into a symbolic expression. The later evaluated sum and collapsed result span the term columns; forcing either into one factor column would unnecessarily widen the whole grid. More rows are justified by the actual column or minipage width, including any highlights and enclosing structures. Empty leading cells here continue the expression under its existing left-hand side and relation, not under imaginary missing factors.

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

## 7. Structural alignment alone: ordinary algebraic derivation

Before:

```latex
\[
\begin{gathered}
2(x+3) = 10\\
2x+6 = 10\\
2x = 4\\
x = 2
\end{gathered}
\]
```

After:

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

Decision: these are rearrangements of an equation. Align the primary equalities structurally; do not grid `2`, `x`, `6`, and `4` as if one row substituted values into another. Do not connect all right and left sides with equality signs to obtain a shorter but false chain. Ordinary simplification, multiplication, linearity of expectation, differentiation, inequality manipulation, and width-only continuation may similarly benefit from structural relation alignment without substitution columns. Retain the original relation types, including equivalences or inequalities where present.

## 8. Related separate displays with different widths and existing term columns

Before, both pairs already have appropriate local substitution columns:

```latex
\[
\begin{alignedat}{2}
q_0(p) &{}={}& (1-p)^2 &\\
q_0(0.2) &{}={}& (1-0.2)^2 &{}=0.64
\end{alignedat}
\]
\[
\begin{alignedat}{4}
q_1(p) &{}={}& 2 &{}\cdot{}& p &{}\cdot{}& (1-p) &\\
q_1(0.2) &{}={}& 2 &{}\cdot{}& 0.2 &{}\cdot{}& (1-0.2) &{}=0.32
\end{alignedat}
\]
```

After, retaining the separate displays and each pair's internal columns:

```latex
\begingroup
% Widest left-hand side in this fixture; measure the actual listing in use.
\setbox0=\hbox{$\displaystyle q_0(0.2)$}
\edef\ListingLeft{\the\wd0}
\newcommand{\ListingLabel}[1]{%
  \makebox[\ListingLeft][r]{$\displaystyle#1$}}
\[
\makebox[\linewidth][l]{$\displaystyle
\begin{alignedat}{2}
\ListingLabel{q_0(p)} &{}={}& (1-p)^2 &\\
\ListingLabel{q_0(0.2)} &{}={}& (1-0.2)^2 &{}=0.64
\end{alignedat}$}
\]
\[
\makebox[\linewidth][l]{$\displaystyle
\begin{alignedat}{4}
\ListingLabel{q_1(p)} &{}={}& 2 &{}\cdot{}& p &{}\cdot{}& (1-p) &\\
\ListingLabel{q_1(0.2)} &{}={}& 2 &{}\cdot{}& 0.2 &{}\cdot{}& (1-0.2) &{}=0.32
\end{alignedat}$}
\]
\endgroup
```

Decision: the family shares a first-equality anchor, while the powered-factor pair and the three-factor pair keep their own columns. The before code has the same left-hand-side widths in both blocks, but independent centering shifts their first equalities because their total widths differ. The after code supplies a common local origin as well as a common measured left-hand region. It introduces no visible mathematics. The displays remain separate, allowing a page break between calculations; the scoped helper does not affect neighboring procedures or the shared preamble.

This unnumbered example deliberately uses the full local width for placement. Measure the natural-width inner blocks after imposing the shared left region; the outer boxes do not enforce fit. In a narrower host, retain that primary anchor while wrapping each pair at corresponding logical stages, following case 5. Do not put all factors from both pairs into one common grid, shrink the font, or discard existing term alignment. Preserve numbering and labels when adapting the technique to a numbered host.

## 9. Unrelated procedures remain separate

Before and after for an alignment-only request:

```latex
\[
\begin{aligned}
A &= \pi r^2\\
  &= \pi\cdot3^2=9\pi
\end{aligned}
\]
\[
\begin{aligned}
2x+6 &= 10\\
2x &= 4\\
x &= 2
\end{aligned}
\]
```

Decision: a geometric evaluation and an unrelated equation-solving procedure do not form a coherent family. Keep their native groups and primary anchors independent even if they share a page. Each may use structural alignment internally; the geometric evaluation may preserve its whole-expression correspondence. Do not add a symbolic row, duplicate the product, or grid the equation-solving steps to manufacture common factor columns.

## Repeatable behavioral check

Copy the snippets into an isolated temporary document with `amsmath` and `array`, retaining native source before and after. Reuse suitable existing build, render, and diagnostic tools. Render both versions in a normal-width host, and test case 5 in a deliberately narrower column or minipage. Measure the full and wrapped constructions first: the chosen narrow test region must reject the full grid and comfortably accommodate the wrapped version in the test font. Repeat with a changed local width or a longer component, including highlights or an enclosure where used, to test decisions rather than memorized outputs.

For case 8, measure actual rendered first-equality positions in all four rows, before and after. Retain the independently centered before displays as a negative control: their matching left-hand widths and internal `&` syntax must not pass the structural check when the signs visibly drift. The after version must share the primary relation anchor **and** preserve coefficient, powered-factor, other factor, and evaluated-result correspondence locally. Test a narrower host that requires coherent wrapping; keep separate calculation boundaries and page-break opportunities, and do not impose the first pair's factor columns on the second.

Also retain a deliberately overwide unwrapped block that must fail width/visual review, and a false factor mapping in case 7 that must fail semantic review even if it fits. Case 9 must remain independently grouped. Exercise structural alignment alone with case 7, substitution alignment with cases 2–4, consolidation alone with case 1, and combinations with cases 5 and 8. For a combined request, check that consolidation does not undo useful established alignment. An unchanged correctly aligned block is a valid outcome.

For an independent forward test, give an agent only the skill, a realistic request, and raw before material in the temporary workspace. Do not supply the desired after snippets or suspected problems as the task's answer. Use the examples afterward as a review oracle, allowing alternative faithful layouts.

Assess observable outcomes:

- Compare every mathematical token and reasoning stage, allowing only layout syntax differences; inspect structured source manually rather than stripping nested macros with a broad regex. Check units, approximations, conditions, labels, references, prose, and boundaries as well as results.
- Open every affected rendered page or slide. Verify actual primary relation positions across related displays as well as term anchors within substitution pairs, intercell operator spacing, exponent attachment, fraction size, coherent wrapping, branch conditions, readability, and absence of clipping/collisions. Expand inspection when reflow affects subsequent pages. For equal glyphs, compare their rendered horizontal positions; for different relations, inspect the intended native relation-cell anchor as well as the glyphs.
- Measure complete blocks against their host as a supplemental check, including combined shared structural columns, local substitution columns, highlights, and enclosing material. Include a case whose widest shared columns come from different rows; each row fitting separately must not be treated as evidence that the grid fits. A full-width placement wrapper must not hide an overwide inner block.
- Confirm the product collapse stays grouped, ordinary derivations have relation alignment without false factor columns, and unrelated procedures remain separate. Sharing a primary anchor within a family must not erase calculation boundaries, local substitution stages, or page-break flexibility. A visually neat but semantically false grid fails.
- Check preserved navigation and typography after building enough passes for references. A source-only trial should report that it was not rendered.

Do not treat the literal after code, a particular row count, or a clean compilation log as the acceptance criterion. A different arrangement passes if it preserves the mathematics and makes the intended relationships readable within the actual host.
