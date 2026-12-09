## 1. A decisive obstruction: real polynomial lifts cannot disprove FC or SFC

Let
$$
\mathcal L_n(x^\alpha)=\alpha!
$$
be the factorial functional. It has the integral representation
$$
\mathcal L_n(f)
=
\int_{[0,\infty)^n}
f(x)e^{-(x_1+\cdots+x_n)}\,dx.
$$

Consequently, for every nonzero $f\in\mathbb R[x_1,\dots,x_n]$,
$$
\boxed{\mathcal L_n(f^{2m})>0\qquad(m\ge1).}
\tag{1}
$$
Indeed, the integrand is nonnegative and strictly positive on some open subset of the positive orthant.

This immediately excludes a real polynomial from being an FC counterexample. It also excludes it from being an **SFC counterexample**. In the usual definition, SFC requires that every block of $\mathcal N(f)$ consecutive positive powers contain a nonzero factorial moment, where $\mathcal N(f)$ is the number of nonzero monomials. When $\mathcal N(f)\ge2$, every such block contains an even exponent; when $\mathcal N(f)=1$, every moment is nonzero.

Thus we have the elementary but useful conclusion
$$
\boxed{
0\ne f\in \lambda\,\mathbb R[x_1,\dots,x_n],
\quad \lambda\in\mathbb C^\times
\quad\Longrightarrow\quad
f\text{ satisfies both FC and SFC}.
}
\tag{2}
$$

**Increasing the dimension does not evade this obstruction.** Any homogenization, stabilization, substitution, or auxiliary-variable construction whose nonzero output still has real coefficients—or real coefficients up to a common complex scalar—remains excluded.

This does **not** rule out a genuinely complex-coefficient transfer. It tells us that such a transfer must introduce essential relative complex phases and prove the necessary cancellations, rather than merely preserve the geometric pathology of the starting example.

## 2. Lin’s explicit examples are particularly poor factorial-counterexample candidates

Lin’s family is
$$
G_n=x_1^2x_2+x_1x_3+x_4+\sum_{j=5}^n x_j^2.
$$
It has $U(G_n)=0$, a nowhere-vanishing gradient, and no nonzero constant translation direction.

But every coefficient is positive. Hence
$$
\mathcal L_n(G_n^m)>0
\qquad(m\ge1),
$$
not just for even $m$. For example,
$$
\mathcal L_n(G_n)=2n-4.
$$

### Even arbitrary complex reweighting of the four-variable support does not break FC

There is a stronger exclusion that follows by direct calculation. Consider
$$
f=a x_1^2x_2+b x_1x_3+c x_4,
\qquad a,b,c\in\mathbb C,
$$
not all zero. Expanding and applying the factorial functional gives
$$
\boxed{
\mathcal L_4(f^m)
=
m!\sum_{k+\ell+j=m}
(2k+\ell)!\,a^k b^\ell c^j.
}
\tag{3}
$$

When $a\ne0$,
$$
\boxed{
\frac{\mathcal L_4(f^m)}
{a^m\,m!\,(2m)!}\longrightarrow1.
}
\tag{4}
$$

Here is a quantitative justification. Put $s=m-k$, so $\ell+j=s$. Relative to the $k=m$ term, the remaining terms contain
$$
\frac{(2m-s-j)!}{(2m)!}
\left(\frac ba\right)^{s-j}
\left(\frac ca\right)^j.
$$
For $0\le j\le s\le m$, the factorial ratio is at most $m^{-s}$. With
$$
M=\max\{|b/a|,|c/a|\},
$$
the absolute error in (4) is bounded by
$$
\sum_{s=1}^m(s+1)(M/m)^s=O(m^{-1}).
$$

If $a=0$ and $b\ne0$, the corresponding calculation gives
$$
\frac{\mathcal L_4(f^m)}{b^m(m!)^2}\longrightarrow1.
$$
The remaining case is a monomial.

Therefore
$$
\boxed{
\text{Every nonzero complex polynomial on this three-monomial support
has eventually nonzero factorial moments.}
}
\tag{5}
$$

So simply changing Lin’s coefficients to complex numbers, including through diagonal complex rescaling of the variables, **cannot produce an FC counterexample**. This calculation does not establish SFC for every complex reweighting, because eventual nonvanishing does not exclude an earlier forbidden block.

### There is a genuine lift—but to the classical Hesse problem

Homogenizing $G_4$ gives
$$
\widetilde G
=
x_1^2x_2+x_0x_1x_3+x_0^2x_4.
\tag{6}
$$
This is a five-variable homogeneous cubic with singular Hessian and no nonzero constant translation direction.

To see the singularity, group the variables as $(x_0,x_1)$ and $(x_2,x_3,x_4)$. Its Hessian has block form
$$
\begin{pmatrix}
A&B\\
B^T&0_{3\times3}
\end{pmatrix},
$$
so its rank is at most four. Linear independence of its first derivatives follows directly by inspecting coefficients.

Thus Lin’s example lifts to a counterexample of the **classical homogeneous Hesse cone assertion**. It does not become a counterexample to the **Hessian Conjecture**, which requires a *nonzero constant* Hessian determinant. The distinction between these two problems is explicitly emphasized by Liu.
