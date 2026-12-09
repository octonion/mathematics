# Generating function for even Dirichlet L-values

Direct corollary of Çağdaş Uzunoğlu, [*Shifted sums and some conjectural series of Z.-W. Sun: three proofs and several partial evaluations*](https://hexagonmath.org/2612.00076v1), section 3.

## 1. An immediate strengthening: an infinite family of identities

The proof of Conjecture 3.9 gives substantially more than the particular conjectured identity.

Define
$$
e_n=\frac{(-27)^{n-1}}
{n^3\binom{2n}{n}^{2}\binom{3n}{n}},
$$
and
$$
A_j(n)=9^jH_{3n-1}^{(2j)}
-(4^j+1)H_{n-1}^{(2j)}.
$$

The generating function used in Section 3 of the paper implies
$$
\boxed{
\begin{aligned}
&\sum_{n=1}^{\infty}e_n
\left(15n-4-\frac{18h}{3n-1}\right)\\
&\qquad\times
\exp\left(\sum_{j=1}^{\infty}
\frac{A_j(n)}{j}h^j\right)
=\sum_{r=0}^{\infty}9^r L_{-3}(2r+2)h^r.
\end{aligned}}
$$
This holds for $|h|<1/9$, with local uniform convergence following from the product representation and exponential decay of $e_n$.

Sun's Conjecture 3.9 corresponds to $r=1$.

Taking $r=2$ immediately gives the stronger identity
$$
\boxed{
\begin{aligned}
81L_{-3}(6)=\sum_{n=1}^{\infty}e_n
\bigg[&
\frac{15n-4}{2}
\left(A_1(n)^2+A_2(n)\right)\\
&-\frac{18A_1(n)}{3n-1}
\bigg],
\end{aligned}}
$$
where
$$
\begin{aligned}
A_1(n)&=9H_{3n-1}^{(2)}-5H_{n-1}^{(2)},\\
A_2(n)&=81H_{3n-1}^{(4)}-17H_{n-1}^{(4)}.
\end{aligned}
$$

Complete Bell polynomials then give explicit formulas for every even positive integer argument of $L_{-3}$.

This is a direct corollary of the existing parametric identity rather than a fundamentally new summation theorem, but it illustrates how to systematically strengthen the results.
