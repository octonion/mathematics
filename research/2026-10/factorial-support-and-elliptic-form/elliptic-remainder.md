## 5. The strongest EIT connection: Liu’s elliptic obstruction has an explicit holomorphic remainder

Liu’s final exclusion argument produces
$$
E=K(r,w),\qquad r^3+3rw^2=4c,\qquad c\ne0,
$$
and an element $g$ in a finite algebraic differential extension $L/E$ satisfying
$$
\partial_rg=w.
$$
He rules this out by a rational-function pole calculation, followed by normalized field trace.

There is a simpler reduction, which I derived and checked directly:
$$
\boxed{
w\,dr=\frac12\,d(rw)+c\,\frac{dr}{rw}.
}
\tag{1}
$$

Indeed, differentiating the curve equation gives
$$
dw=-\frac{r^2+w^2}{2rw}\,dr,
$$
and substitution verifies (1).

Now put
$$
X=\frac1r,\qquad Y=\frac wr.
$$
The curve becomes
$$
3Y^2=4cX^3-1,
$$
and
$$
\frac{dr}{rw}=-\frac{dX}{Y}.
$$

For $c\ne0$, this is a nonsingular genus-one curve, and $dX/Y$ is a nonzero holomorphic differential on its smooth projective model. Therefore
$$
\boxed{
[w\,dr]=c\left[\frac{dr}{rw}\right]\ne0.
}
\tag{2}
$$

A nonzero holomorphic differential cannot be the differential of a rational function on a smooth projective curve: a pole of the function would create a pole of its differential, while a rational function without poles is constant.

This proves Liu’s non-exactness lemma without the local pole bookkeeping.

### Why finite algebraic extensions do not help

If $dg=w\,dr$ in a finite extension $L/E$, then
$$
d\!\left(\frac{\operatorname{Tr}_{L/E}g}{[L:E]}\right)=w\,dr,
$$
contradicting (2). This is the trace step already used by Liu, now attached to an explicit holomorphic obstruction.

The structural pattern is
$$
\text{hypothetical geometric configuration}
\Longrightarrow
\text{algebraic primitive after finite cover}
\Longrightarrow
\text{nonzero holomorphic differential is exact},
$$
which is impossible.

### What this contributes to our FC(3) and EIT work

This is more specific than a general suggestion to use elliptic periods. It supplies an exact decomposition with its boundary term retained:
$$
\boxed{
\int_\gamma w\,dr
=
\frac12[rw]_{\partial\gamma}
+
c\int_\gamma\frac{dr}{rw}.
}
\tag{3}
$$

For a closed cycle, the first term disappears. For a relative chain, it does not.

That distinction is directly relevant to our fixed-face and boundary-system difficulties. Equation (3) is the kind of calculation we need: an explicit primitive part plus a demonstrably nonzero compact cohomology class, rather than an abstract assertion that some elliptic factor survives.

It does **not** yet show that a particular factorial scalar functional detects that class, or that different boundary contributions cannot cancel. Those remain additional statements.

There is another useful feature of the calculation. After an algebraic extension of constants, the curve becomes
$$
Y^2=X^3-1.
$$
Thus this obstruction comes from a special, isotrivial $j=0$ elliptic family, not from generic elliptic monodromy. Its force is algebraic non-exactness; it does not require a generic monodromy or transcendence theorem.
