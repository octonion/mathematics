## 2. A corrected determinant targeting only $\zeta(7)$

Keep Lai’s rational function

$$
R_n(t)=
\frac{(6n)!^2}{(2n)!^3}
\frac{(t-2n)_{2n}^{\,3}}{(t)_{6n+1}^{\,2}}.
$$

The corrected functional is

$$
\boxed{
\mathcal T_n(P)
=
-\frac1{720}
\sum_{m=2n+1}^{\infty}(R_nP)^{(5)}(m).
}
$$

The starting point $2n+1$ is essential for the analytic transfer.

### Why the initial terms matter

Lai moves his contour to the line

$$
\Re z=2n+\frac12.
$$

His numerator has triple zeros at $1,\ldots,2n$. Consequently, the first and second derivatives vanish at those integers, allowing him to omit the initial terms of his sums. That is an explicit step in Lemma 6.1.

For our fifth derivative, the corresponding initial terms generally survive. Writing

$$
\mathcal U_n(P)
=
-\frac1{720}\sum_{m=1}^{\infty}(R_nP)^{(5)}(m),
$$

the exact difference is

$$
\mathcal U_n(P)-\mathcal T_n(P)
=
-\frac1{12}
\sum_{m=1}^{2n}
\left(
\frac{R_n(t)}{(t-m)^3}P(t)
\right)''_{t=m}.
$$

For example, an exact calculation gives

$$
\mathcal U_1(1)-\mathcal T_1(1)
=
\frac{8011069}{561971200}\ne0.
$$

We also obtained, and independently checked, the stronger asymptotic statement

$$
\mathcal U_n(1)
\sim
\frac{25}{3456}\frac{\log^2n}{n^5}.
$$

Thus the first moment of the full fifth-derivative sum has only polynomial decay. This prevents us from copying Lai’s entrywise exponential estimate into that full-sum construction. It does **not** by itself determine the asymptotic behavior of its determinant.

Starting the sum at $2n+1$ repairs the contour argument exactly.

### The unwanted $\zeta(6)$ still cancels

The repair preserves our exact isolation of $\zeta(7)$.

Set

$$
w_j=\binom{6n}{j}^{2}\binom{2n+j}{j}^{3},
\qquad
g_j=5H_j-3H_{2n+j}-2H_{6n-j}.
$$

Partial fractions give

$$
\mathcal T_n(P)
=
\sum_{j=0}^{6n}
w_j\left[
-\frac{H_{j+2n}^{(6)}}6P'(-j)
+
\left(
\zeta(7)-H_{j+2n}^{(7)}
-\frac{g_jH_{j+2n}^{(6)}}6
\right)P(-j)
\right].
$$

The $\zeta(6)$ term disappears because the sum of the simple-pole residues of $R_nP$ is zero.

Replacing $\zeta(7)$ by a formal variable $X$ defines a rational functional $\mathcal T_{n,X}$. Now put

$$
\boxed{
J_n(X)=
\frac{
\det\!\left[\mathcal T_{n,X}(t^{i+j})\right]_{0\le i,j<3n}
}{
\displaystyle\prod_{i=0}^{3n-1}(i!)^2
}.
}
$$

Then $J_n(X)\in\mathbb Q[X]$, and

$$
\deg J_n=3n.
$$

Indeed, the coefficient matrix of $X$ is the positive definite discrete Gram matrix

$$
\left[
\sum_{\ell=0}^{6n}w_\ell(-\ell)^{i+j}
\right]_{0\le i,j<3n}.
$$

This establishes the precise algebraic object to which the arithmetic and analytic estimates must apply.

## 3. Two rigorous results now hold for this corrected family

### A. It has the required strong real decay

The contour kernel for the fifth derivative is

$$
K_7(z)
=
-\frac1{720}\frac{d^5}{dz^5}\bigl(\pi\cot(\pi z)\bigr).
$$

Explicitly,

$$
K_7(z)=
\frac{\pi^6}{90}\csc^2(\pi z)
\left(
2+15\cot^2(\pi z)+15\cot^4(\pi z)
\right).
$$

The residue theorem gives

$$
\mathcal T_n(P)
=
\frac1{2\pi i}
\int_{2n+1/2-i\infty}^{2n+1/2+i\infty}
R_n(z)P(z)K_7(z)\,dz.
$$

On this vertical line,

$$
\cot(\pi z)=-i\tanh(\pi\operatorname{Im}z),
$$

and therefore

$$
|K_7(z)|
\le
\frac{4\pi^6}{45}
e^{-2\pi|\operatorname{Im}z|}.
$$

The exponential factor is the one required by Lai’s argument. His bound for $R_n$, followed by Heine’s identity and the hyperbolic-secant orthogonal-polynomial integral, now transfers with only a fixed prefactor. These are the ingredients of his Lemmas 6.2–6.5.

Our resulting estimate, with the normalization above, is

$$
\boxed{
|J_n(\zeta(7))|
\le
\left(\frac{8\pi^5}{9n}\right)^{3n}
\exp\!\left(-31.614437\ldots\,n^2\right).
}
$$

In particular,

$$
|J_n(\zeta(7))|
\le e^{-31.6n^2}
$$

for all sufficiently large $n$.

**This analytic transfer is proved for the corrected family.**

### B. Nonvanishing survives the correction

Fix a rational number $r$. Let

$$
q=9m+1
$$

be a sufficiently large prime that does not divide the denominator of $r$, and take $n=2m$. We proved

$$
\boxed{
v_q\!\left(J_{2m}(r)\right)=-36m.
}
$$

Thus $J_{2m}(r)\ne0$. Dirichlet’s theorem supplies infinitely many suitable primes.

The proof adapts the Hermite interpolation argument from Lai’s Section 3. After changing basis and rescaling, the matrix reduces modulo $q$ to blocks

$$
w_{q+k}
\begin{pmatrix}
-\frac43&\frac76\\[2mm]
\frac76&-1
\end{pmatrix},
$$

whose determinants are

$$
-\frac{w_{q+k}^{\,2}}{36}\in\mathbb Z_q^\times.
$$

The extra denominators introduced by the shifted harmonic numbers could have spoiled this argument. They do not: at the newly affected lower nodes, the binomial weight has valuation five, which makes their contributions vanish in the scaled reduction.

This result was checked independently, including exact specializations at $q=19,37$.

Consequently, under the assumption

$$
\zeta(7)=r\in\mathbb Q,
$$

we have an infinite sequence of **nonzero rational determinants** satisfying the strong real estimate above.

That is concrete progress. The remaining question is whether their denominators permit such small values.

## 4. The arithmetic estimate transfers, but the resulting bound is insufficient

The fifth derivative has an important favorable feature: after partial fractions, the local functional still involves only

$$
P(-j),\qquad P'(-j).
$$

So each pole still contributes rank at most two. The local rank does not increase to six.

What increases is the denominator cost of the harmonic numbers.

For primes $p>7$ with $p^2>8n$, define, for a nonempty residue class represented by $\rho$,

$$
f_\rho=
\left\lfloor\frac{6n-\rho}{p}\right\rfloor
$$

and

$$
\sigma_\rho=
2\left\lfloor\frac{6n}{p}\right\rfloor
-2\left\lfloor\frac{6n-\rho}{p}\right\rfloor
+3\left\lfloor\frac{2n+\rho}{p}\right\rfloor
-3\left\lfloor\frac{2n}{p}\right\rfloor.
$$

The latter is the common valuation of the binomial weights in that residue class.

Adapting Lai’s proof gives the following lower bound for every $a\times a$ minor of the local matrix:

$$
\boxed{
F_{\rho,T}(a)
=
a^2+(\sigma_\rho-8)a
+
6\,\mathbf1_{\rho+T<p}(a-2f_\rho)_+
+
\varepsilon_{\rho,T}(a),
}
$$

where $T=2n$ for our corrected family. The final term is a nonnegative singleton correction: it equals one when

$$
a=1,\qquad f_\rho=0,\qquad
p>2n+\rho,\qquad p>\rho+T,
$$

and is zero otherwise. The minor vanishes if

$$
a>2f_\rho+2.
$$

The determinant estimate follows by minimizing

$$
\sum_\rho F_{\rho,T}(a_\rho)
$$

subject to

$$
\sum_\rho a_\rho=3n,
\qquad
0\le a_\rho\le2f_\rho+2,
$$

and then accounting for the factorial normalization.

This is the direct counterpart of Lai’s all-minor argument. We audited the transfer independently.

### The resulting comparison

Summing the prime estimates gives the following constants. Each entry $C$ means a lower bound of the form

$$
\sum_{p\text{ in the indicated range}}
v_p(J_n(r))\log p
\ge -(C+o(1))n^2
$$

for a fixed rational specialization $r$.

| Prime range | Lai’s original construction | Corrected $\zeta(7)$ construction |
|---|---:|---:|
| $p\le n$ | $5.69$ | $14.69$ |
| $n<p\le3n$ | $9.39$ | $27.39$ |
| $3n<p\le6n$ | $15.75$ | $44.50$ |
| $6n<p\le8n$ | $0$ | $11.50$ |
| **Total** | **$30.83$** | **$98.08$** |

The original column is supplied by Lai’s Section 5. The weight-seven column is our derived estimate.

The small primes contribute $o(n^2)$ after the usual cutoff argument. A fixed rational denominator $r=a/b$ costs at most

$$
3n\log b=O_r(n),
$$

so it does not change the leading constant.

We therefore obtain the rigorous arithmetic statement

$$
\boxed{
|J_n(r)|
\ge
\exp\!\left(-(98.08+\varepsilon)n^2\right)
}
$$

for every $\varepsilon>0$, all sufficiently large $n$, and nonzero $J_n(r)$.

Combined with nonvanishing and analytic decay, the present comparison is

$$
\underbrace{e^{-(98.08+\varepsilon)n^2}}_{\text{arithmetic lower bound}}
\ \le\
|J_n(\zeta(7))|
\ \le\
\underbrace{e^{-31.6n^2}}_{\text{analytic upper bound}}.
$$

These inequalities are compatible. They do not produce a contradiction.

**The constant $98.08$ is a conservative proved bound, not the optimal arithmetic constant.** Even the exact minimizations used in some prime ranges are exact only for the local inequalities we supplied. They do not identify the actual valuation of the whole determinant.

Accordingly, this calculation does not prove that the family cannot work. Further cancellation, including cancellation after a rational specialization, could improve the arithmetic. It establishes that a direct transfer of the available estimates does not finish the proof.

## 5. Why multiplicity six is a meaningful design rule

The paper also reveals a connection between the analytic correction and the additional prime denominators.

Consider the more general rational function

$$
R_{K,M,d}(t)=
\frac{K!^2}{M!^d}
\frac{(t-M)_M^d}{(t)_{K+1}^2}.
$$

Its numerator zeros have multiplicity $d$. To target $\zeta(s)$, use derivative order $s-2$.

Two conditions then line up at

$$
\boxed{d=s-1.}
$$

### The analytic condition

For every polynomial $P$,

$$
d\ge s-1
\quad\Longrightarrow\quad
(R_{K,M,d}P)^{(s-2)}(m)=0
\qquad(1\le m\le M).
$$

Thus the full derivative sum equals the tail beginning at $M+1$.

For $s=7$, multiplicity six kills the fifth derivative at every initial numerator zero.

### The arithmetic condition

Now consider the extra primes introduced by that tail:

$$
K<p\le K+M,
\qquad M\le K.
$$

At an affected node $j\ge p-M$, the binomial weight has valuation $d$. The corresponding coefficients satisfy

$$
u_j
=
-\frac{p^{-(s-1)}}{s-1}+O(\mathbb Z_p)
$$

and

$$
v_j(X)
=
\left(\frac{d}{s-1}-1\right)p^{-s}
+
O\!\left(p^{-(s-1)}\mathbb Z_p[X]\right).
$$

At $d=s-1$, the leading term of $v_j$ cancels exactly. After multiplication by the binomial weight, both local coefficients are $p$-integral.

So multiplicity six also removes this extra outer-prime denominator problem for weight seven.

This explains a feature of Lai’s parameters: his cubic numerator is well matched to highest weight four. Moving from weight four to weight seven while retaining that cubic numerator breaks both alignments.

### The degree budget prevents a free improvement

Increasing the multiplicity consumes polynomial degree. For a determinant of size $h$, our usual decay and partial-fraction setup requires

$$
dM+2h\le2K+1.
$$

Keeping Lai’s $M=2n$, $K=6n$ and replacing $d=3$ by $d=6$ leaves no room for a growing determinant.

A viable alternative is

$$
d=6,\qquad M=n,\qquad K=6n,\qquad h=3n.
$$

For this family:

- The full fifth-derivative sum equals its tail.
- The extra primes beyond $K$ have the integrality just described.
- The same auxiliary-prime nonvanishing argument survives.

Its real decay constant must be recomputed because the rational function has changed.

We had already included small instances of this family in our earlier exact computations. Their primitive polynomial values remain unfavorable:

| $n$ | $\log|Q_n(\zeta(7))|$, with $Q_n$ primitive |
|---:|---:|
| $1$ | $38.1935$ |
| $2$ | $217.1432$ |
| $3$ | $493.5225$ |

These are finite computations, not an asymptotic obstruction. They do show that matching the multiplicity to the derivative is not, by itself, enough to obtain small integer-polynomial values.
