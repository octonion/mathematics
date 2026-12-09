# The October Narayana digit-frequency argument

## 1. The correction is governed by Narayana digits

Define

$$
A_0=1,\quad A_1=2,\quad A_2=3,
\qquad A_{j+3}=A_{j+2}+A_j.
$$

Thus

$$
1,2,3,4,6,9,13,19,28,41,60,\ldots
$$

Every nonnegative integer has a unique representation

$$
n=\sum_{j\in D(n)}A_j,
$$

where any two selected indices differ by at least three.

A known theorem identifies $H$ as a right shift in this numeration system:

$$
\boxed{H(n)=\sum_{j\in D(n)}A_{j-1}},
\qquad A_{-1}=1.
$$

For example,

$$
58=41+13+4
$$

and therefore

$$
H(58)=28+9+3=40.
$$

This representation was established in the earlier literature and is developed explicitly by Letouzey and Shallit.

Now put

$$
d_j=A_{j-1}-\alpha A_j.
$$

Then we have the exact identity

$$
\boxed{H(n)-\alpha n=\sum_{j\in D(n)}d_j.}
$$

This is precisely the separation you suggested.

Moreover, the individual remainders satisfy the remarkably simple recurrence

$$
\boxed{d_{j+2}=-\alpha^2d_{j+1}-\alpha d_j.}
$$

Its characteristic roots are complex conjugates of modulus $\sqrt{\alpha}\approx0.82603$. Hence

$$
d_j=2\operatorname{Re}(c\lambda^j),
\qquad |\lambda|=\sqrt{\alpha}<1.
$$

So the correction comes from **damped oscillations over the Narayana digit positions**. This is not ordinary periodicity: it is a substitutional, self-similar structure closely related to Rauzy fractals.

## 2. A potentially stronger consequence: the exact frequency of the correction

The binary sequence $\varepsilon(n)$ is recorded as [OEIS A082401](https://oeis.org/A082401). Its limiting frequency was conjectured to be approximately $0.53$, and Shallit's 2025 paper explicitly leaves its determination unresolved.

The Narayana-digit decomposition suggests that we can actually obtain an explicit algebraic answer:

$$
\boxed{
\lim_{N\to\infty}\frac1N\sum_{n=0}^{N-1}\varepsilon(n)
=\frac{1+4\alpha-\alpha^2}{6}
=0.54395666390588488\ldots
}
$$

I derived this by counting the frequency of each Narayana digit and summing its contribution to $H(n)-\alpha n$. The argument is sufficiently short to give below; I have not established whether this exact expression has appeared elsewhere.

## 3. Proof of the frequency formula

Write the canonical Narayana expansion as

$$
n=\sum_{j\ge0}\eta_j(n)A_j,
\qquad \eta_j(n)\in\{0,1\}.
$$

Then

$$
H(n)-\alpha n=\sum_{j\ge0}\eta_j(n)d_j.
$$

The first step is to determine the limiting frequency of each digit.

### Lemma 1 — Digit frequencies

Define

$$
B_0=B_1=B_2=1,\qquad
B_{j+3}=B_{j+2}+B_j.
$$

Then the frequency with which digit $j$ occurs is

$$
\boxed{p_j=B_j\alpha^{j+3}.}
$$

**Proof.** There are exactly $A_m$ admissible Narayana digit strings of length $m$.

To select digit $j$, all digits at distances one or two must vanish. The digits below it can be selected in $B_j$ ways; the digits above it can be selected in $A_{m-j-3}$ ways. Consequently, for $m\ge j+3$,

$$
\frac{\#\{n<A_m:\eta_j(n)=1\}}{A_m}
=\frac{B_jA_{m-j-3}}{A_m}.
$$

Since $A_m\sim c\alpha^{-m}$, the ratio tends to $B_j\alpha^{j+3}$.

The same limit holds over arbitrary initial intervals $[0,N)$: the greedy expansion of $N$ decomposes the interval into disjoint Narayana blocks. Blocks with bounded digit length have negligible total size, while the digit frequencies in all sufficiently long blocks approach the same limit. $\square$

### Lemma 2 — Mean remainder

Since $d_j$ decays geometrically, we may exchange the limiting average and the absolutely convergent sum. Therefore

$$
\begin{aligned}
L&=\lim_{N\to\infty}
\frac1N\sum_{n<N}(H(n)-\alpha n)\\
&=\sum_{j\ge0}p_jd_j\\
&=\alpha^3\sum_{j\ge0}B_j\alpha^j d_j.
\end{aligned}
$$

The generating functions are particularly simple:

$$
\sum_{j\ge0}B_jz^j=\frac1{1-z-z^3},
$$

and

$$
\sum_{j\ge0}d_jz^j
=\frac{\alpha^3+(\alpha^2-\alpha)z}
{1+\alpha^2z+\alpha z^2}.
$$

We can evaluate their weighted coefficientwise product algebraically. For completeness, put $t=\alpha^3$, $q_j=\alpha^jd_j$, and

$$
u=1-t^2,\qquad v=-1+t-t^2.
$$

Because $q_{j+2}=-t(q_{j+1}+q_j)$, decomposing $q_j$ over the two roots of $z^2+tz+t$ gives

$$
\sum_{j\ge0}B_jq_j
=
\frac{u q_0+v(-tq_0-q_1)}
{u^2-tuv+tv^2}.
$$

Here

$$
q_0=t,\qquad q_1=\alpha(1-2\alpha).
$$

Substitution and reduction using $\alpha^3=1-\alpha$ yield

$$
\boxed{L=\frac{4\alpha-\alpha^2-2}{6}.}
$$

Finally, from

$$
\varepsilon(n)=H(n)-\alpha n+\{\alpha n\},
$$

and the equidistribution of $\{\alpha n\}$, whose mean is $1/2$, we obtain

$$
\lim_{N\to\infty}\frac1N\sum_{n<N}\varepsilon(n)
=L+\frac12
=\boxed{\frac{1+4\alpha-\alpha^2}{6}}.
$$

This completes the argument.

## 4. Is the correction periodic?

We can also rule out eventual periodicity.

Suppose $\varepsilon(n)$ were eventually periodic with period $p$. Then

$$
H(n+1)-H(n)
=
\lfloor\alpha(n+1)\rfloor-\lfloor\alpha n\rfloor
+\varepsilon(n+1)-\varepsilon(n).
$$

The left side always belongs to $\{0,1\}$.

On any fixed residue class modulo $p$, the final difference is constant, while the first difference takes both values $0$ and $1$ infinitely often, since $\alpha p$ is irrational.

Hence the final difference must be zero on every residue class. Therefore $\varepsilon(n)$ would have to be eventually constant.

But at the Narayana numbers,

$$
H(A_j)-\alpha A_j=d_j.
$$

The $d_j$ tend to zero and satisfy

$$
d_{j+3}=d_{j+2}+d_j.
$$

They cannot eventually have a single sign: otherwise this recurrence would prevent their convergence to zero, since no $d_j$ vanishes. Thus both correction values occur infinitely often.

It follows that

$$
\boxed{\varepsilon(n)\text{ is not eventually periodic}.}
$$

So there really is an oscillatory correction, but it is more naturally described by an algebraic numeration system than by a fixed cycle.
