# A rank-43 nonunimodal permutation interval

November 2026 refinement of the [original interval decomposition](https://github.com/1337isnot1337/solved-conjectures/blob/70284563116996653b0b7f3638e3360ff80e7782/results/mcnamara-steingrimsson-rank-unimodality/PROOF.md). The checker verifies the three coefficients using exact polynomial arithmetic.

### We can make their counterexample much smaller

A bounded search over structured seeds, followed by independent exact coefficient checks, produced:

| Quantity | Repository witness | Our smaller witness |
|---|---:|---:|
| Lower endpoint length | 109,051 | **1,314** |
| Upper endpoint length | 109,118 | **1,357** |
| Interval rank | 67 | **43** |
| Ranks exhibiting the dip | 44, 45, 46 | **27, 28, 29** |

The new rank sizes are
$$
\boxed{
54\,474\,455
>
54\,388\,194
<
54\,390\,650.
}
$$

This follows from the same interval-decomposition argument. It is an exact refinement of their construction; I make no minimality or priority claim, and this smaller witness has not been formalized in Lean.

Here is a reproducible description.

Let $L(v)$ be the layered permutation obtained by taking a direct sum of decreasing permutations with lengths given by the composition $v$. Put
$$
u=(1^6,2,1^6,2,1^7),\qquad
w=(2)^{21},
$$
and define
$$
\alpha=1\ominus L(u),\qquad
\pi=1\ominus L(w).
$$
Then
$$
|\alpha|=24,\qquad|\pi|=43.
$$

Take
$$
\sigma=\alpha\oplus\pi^{\oplus30},
\qquad
\tau=\alpha\oplus\pi^{\oplus31}.
$$

The coordinatewise interval between the pointed layered seeds has rank polynomial
$$
R_{\alpha,\pi}(x)=(1+x)^{19}.
$$
The repository’s decomposition therefore gives
$$
R_{\sigma,\tau}(x)
=
31F_\pi(x)
+
\bigl(F_\alpha(x)-x^{24}\bigr)(1+x)^{19}
-31-30x^{43},
$$
where
$$
F_\rho(x)=\sum_{\eta\le\rho}x^{|\eta|}
$$
includes the empty pattern.

For a direct coefficient calculation, write
$$
B_j(x)=1+x+\cdots+x^j.
$$
The distinct generalized subwords of $u$ are counted by
$$
D_u(x)
=
B_{21}(x)
+x^2\!\left(B_6(x)B_{14}(x)+x^7B_6(x)B_7(x)\right)
+x^4B_6(x)^2B_7(x).
$$

The three terms count subwords containing zero, one, or two letters $2$. Then
$$
F_\alpha=(1+x)D_u-x-x^2,
$$
and
$$
F_\pi=(1+x)\sum_{j=0}^{21}(x+x^2)^j-x-x^2.
$$

With
$$
G=(F_\alpha-x^{24})(1+x)^{19},
$$
the relevant coefficients are:

| Relative rank $r$ | $[x^r]F_\pi$ | $[x^r]G$ | $[x^r]R_{\sigma,\tau}$ |
|---:|---:|---:|---:|
| 27 | 467,301 | 39,988,124 | **54,474,455** |
| 28 | 672,959 | 33,526,465 | **54,388,194** |
| 29 | 895,103 | 26,642,457 | **54,390,650** |

I checked the subword polynomial both by this direct run count and by a separate greedy-subword recurrence. The interval argument applies because the pointed seeds are sum-indecomposable, $\alpha$ contains $312$, and the underlying layered hosts avoid $312$, exactly as required in their proof.

The disproof concerns arbitrary intervals. It leaves the principal-downset unimodality question outside its scope. [Scope audit](https://github.com/1337isnot1337/solved-conjectures/blob/70284563116996653b0b7f3638e3360ff80e7782/results/mcnamara-steingrimsson-rank-unimodality/AUDIT.md)
