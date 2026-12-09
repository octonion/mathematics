# Prime valuations in the Catalan period family

This proof draft accompanies the original exact-rational verifier in this directory.

The first calculation produces a useful result: **we can give an explicit finite binomial formula for the coefficient of $G$ throughout Eskandari's three-parameter family.** It yields exact prime-by-prime valuations, and proves that the $G$\-coefficient has no odd-prime denominators.

The coefficient of $1$ behaves differently. Odd-prime denominators occur there, so the full arithmetic problem naturally separates into a relatively simple residue calculation and a more difficult extension-class calculation.

## 1\. The exact coefficient theorem

Following Eskandari, set

$$
\begin{aligned}
f&=x^2y^2,\\
g&=1-x^2-y^2,\\
h&=g^2-4f,
\end{aligned}
$$

and let

$$
\Delta=\{x,y\ge0:x+y\le1\}.
$$

The normalized period family is

$$
I_\varepsilon(s,m,n)
=
4^s\int_\Delta
\frac{f^{n+s}h^m}
{g^{2s+2m+\varepsilon}}\,dx\,dy,
$$

where $\varepsilon\in\{0,1\}$\. Eskandari proves that the convergent members belong to $\mathbb Q+\mathbb QG$, and establishes Pascal and pole-reduction recurrences.

Write its motivically defined coefficients as

$$
I_\varepsilon(s,m,n)
=a_\varepsilon(s,m,n)
+b_\varepsilon(s,m,n)G.
$$

### Theorem A — Explicit residue coefficient

For $s,m,n\ge0$,

$$
\boxed{
\begin{aligned}
b_\varepsilon(s,m,n)
={}&(-1)^{1-\varepsilon}4^s
\sum_{j=0}^{m}
\binom mj(-4)^j\\
&\quad\cdot
\binom{2(n+s+j)}{2(s+j)+\varepsilon-1}
\frac{\binom{2(n+s+j)}{n+s+j}}{16^{n+s+j}}.
\end{aligned}
}
\tag{A}
$$

Here a binomial coefficient with negative lower index is zero.

In particular,

$$
\boxed{
2^{4n+2s+2m}\,
b_\varepsilon(s,m,n)\in\mathbb Z.
}
\tag{B}
$$

Consequently, for every odd prime $p$,

$$
\boxed{v_p(b_\varepsilon(s,m,n))\ge0}
$$

whenever the coefficient is nonzero.

This applies to all nonnegative parameter triples, not just Eskandari's special hypergeometric slices.

### Proof

Use polar coordinates

$$
x=r\cos\theta,\qquad y=r\sin\theta
$$

and introduce the local normal coordinate $v=1-r^2=g$\.

Then

$$
f=(1-v)^2\cos^2\theta\sin^2\theta
$$

and

$$
h=v^2-4(1-v)^2\cos^2\theta\sin^2\theta.
$$

The coefficient of $G$ is determined by the logarithmic residue along the smooth divisor $g=0$, as in Eskandari–Murty–Nemoto's residue construction.

For a pole of order $2s+2m+\varepsilon$, extract the coefficient of $v^{2s+2m+\varepsilon-1}$ from the numerator. Expanding $h^m$ gives

$$
4^s\sum_{j=0}^m
\binom mj(-4)^j
v^{2(m-j)}
(1-v)^{2(n+s+j)}
(\cos^2\theta\sin^2\theta)^{n+s+j}.
$$

The required coefficient of the remaining power of $1-v$ is

$$
(-1)^{\varepsilon-1}
\binom{2(n+s+j)}
{2(s+j)+\varepsilon-1}.
$$

Finally, the normalized angular average is

$$
\frac1{2\pi}\int_0^{2\pi}
(\cos^2\theta\sin^2\theta)^N\,d\theta
=\frac{\binom{2N}{N}}{16^N}.
$$

This proves (A). Collecting the powers of $2$ proves (B). $\square$

## 2\. Exact local valuations on an infinite subfamily

For the subfamily $m=0$, the binomial sum has one term\:

$$
\boxed{
b_1(s,0,n)
=
\frac{
\binom{2(n+s)}{2s}
\binom{2(n+s)}{n+s}
}{2^{4n+2s}}.
}
$$

Let $s_2(k)$ denote the number of ones in the binary expansion of $k$\.

Kummer's theorem now gives the exact formula

$$
\boxed{
v_2(b_1(s,0,n))
=s_2(n)+s_2(s)-4n-2s.
}
\tag{C}
$$

For every odd prime $p$,

$$
\boxed{
v_p(b_1(s,0,n))
=
v_p\binom{2(n+s)}{2s}
+
v_p\binom{2(n+s)}{n+s}.
}
\tag{D}
$$

Both terms on the right are exactly computable by counting carries in base $p$\.

For $s\ge1$, the even-pole companion satisfies

$$
\boxed{
v_2(b_0(s,0,n))
=
s_2(n)+s_2(s)+1+v_2(s)-4n-2s.
}
\tag{E}
$$

These are exact valuations, not merely denominator upper bounds.

For example,

$$
I_1(0,0,n)
=
a_n+\frac{\binom{2n}{n}}{16^n}G.
$$

The reduced denominator of its $G$\-coefficient is exactly

$$
\boxed{2^{4n-s_2(n)}}.
$$

This refines the general degree-based denominator estimate and gives the full local arithmetic of one coefficient on an infinite family.

For the general case $m>0$, formula (A) gives a finite integer sum whose $p$\-adic valuation is exact once its cancellations are evaluated. It does not yet give a closed carry-count expression for all parameters.

## 3\. A sharper theorem: the entire 2-adic denominator is determined

The residue formula admits a stronger result than (B).

Write $s_2(r)$ for the binary digit sum and $v_2(r)$ for the exponent of $2$ dividing a positive integer $r$\.

### Theorem B — Exact 2-adic denominator theorem

For all nonnegative $s,m,n$,

$$
\boxed{
v_2\bigl(b_1(s,m,n)\bigr)
=
s_2(n)+s_2(s+m)-4n-2s-2m.
}
\tag{F}
$$

When $s+m\ge1$,

$$
\boxed{
\begin{aligned}
v_2\bigl(b_0(s,m,n)\bigr)
={}&s_2(n)+s_2(s+m)\\
&+1+v_2(s+m)-4n-2s-2m.
\end{aligned}
}
\tag{G}
$$

For $s=m=0$, the even-pole coefficient is zero.

In particular, the entire reduced denominator of each nonzero $G$\-coefficient is an explicitly known power of two.

### Proof

Multiply formula (A) by

$$
2^{4n+2s+2m}.
$$

For $\varepsilon=1$, the absolute value of its $j$\-th integer summand is

$$
T_j=
4^{m-j}\binom mj
\binom{2(n+s+j)}{2(s+j)}
\binom{2(n+s+j)}{n+s+j}.
$$

Kummer's theorem gives

$$
v_2(T_j)
=
2(m-j)+v_2\binom mj
+s_2(n)+s_2(s+j).
$$

Put $k=m-j$\. Comparing the $j$\-th term with the final term $j=m$ yields

$$
\begin{aligned}
v_2(T_j)-v_2(T_m)
={}&2k+v_2\binom mj\\
&+s_2(s+j)-s_2(s+m).
\end{aligned}
$$

Since

$$
s_2(s+m)\le s_2(s+j)+s_2(k),
$$

we obtain

$$
v_2(T_j)-v_2(T_m)
\ge 2k-s_2(k)>0
$$

for every $j<m$\.

Thus the final summand has strictly smaller 2-adic valuation than all the other summands. No cancellation can affect its valuation. This proves (F).

For $\varepsilon=0$, use

$$
v_2\binom{2N}{2t-1}
=
v_2\binom Nt+1+v_2(t),
\qquad t\ge1,
$$

where $N=n+t$\.

With $t=s+j$, comparison with the final summand gives

$$
\begin{aligned}
v_2(T_j)-v_2(T_m)
={}&2k-s_2(k)+v_2\binom mj\\
&+v_2\binom{t+k-1}{t-1}>0.
\end{aligned}
$$

Again, the last summand is uniquely dominant. Formula (G) follows. $\square$

**This is an exact local noncancellation theorem.** It holds uniformly throughout the nonnegative-parameter part of the three-parameter family and does not require numerical experimentation or a conjectural $p$\-adic estimate.

It is also a useful illustration of the arithmetic advantage of the binomial presentation: a complicated alternating sum has a distinguished term at the prime $2$\.

For odd primes, the whole sum is integral, but its numerator may have nontrivial divisibility. That requires a separate analysis.

## 4\. The rational coefficient: exact computation and genuine odd-prime losses

The coefficient $a_\varepsilon(s,m,n)$ is more difficult because it records the extension part of the period, not just its logarithmic residue.

Using the explicit boundary integrals of Eskandari–Murty–Nemoto, we can nevertheless compute it exactly.

Let

$$
I_\varepsilon(0,m,n)=A_{\varepsilon,m,n}
+B_{\varepsilon,m,n}G.
$$

The starting values are

$$
A_{0,0,n}=\frac{((2n)!)^2}{(4n+2)!},
$$

and $A_{1,0,n}$ is given by the finite factorial sums obtained from their Lemmas 8.2.1 and 8.2.3.

A point requiring care is the first boundary transition\:

$$
\boxed{
\begin{aligned}
A_{0,1,n}
={}&A_{0,0,n}
-\frac{((2n+1)!)^2}{(4n+3)!}\\
&+8(n+1)A_{1,0,n+1}.
\end{aligned}
}
\tag{H}
$$

The factorial term comes from Stokes' theorem on the slanted edge of the simplex. It must not be omitted by extending Eskandari's pole-reduction recurrence outside its stated range $m\ge1$\.

Thereafter the published recurrences give, for $m\ge1$,

$$
\begin{aligned}
(2m+1)A_{0,m+1,n}
={}&(4m+1)A_{0,m,n}\\
&-2mA_{0,m-1,n}
+8(n+1)A_{1,m,n+1},
\end{aligned}
\tag{I}
$$

and

$$
\boxed{
A_{1,m,n}
=A_{1,m-1,n}
-\frac{2n+1}{2m}A_{0,m,n}.
}
\tag{J}
$$

The Pascal identity extends these calculations to $s>0$\:

$$
\boxed{
a_\varepsilon(s,m,n)=
\sum_{j=0}^{s}(-1)^j\binom sj
A_{\varepsilon,m+j,n}.
}
\tag{K}
$$

Together, (H)–(K) and the finite factorial sums give an exact algorithm for every prime valuation of the rational coefficient.

### First exact computations

On the diagonal $I_1(0,n,n)$, the reduced denominators are\:

| $n$ | $v_2(a)$ | Odd part of denominator of $a$ | $v_2(b)$ |
|--------|--------|--------|--------|
| 1 | −5 | 1 | −4 |
| 2 | −11 | $3^2$ | −10 |
| 3 | −15 | $3^2 5^2$ | −14 |
| 4 | −23 | $3^2 5^2 7^2$ | −22 |
| 5 | −27 | $3^4 5^2 7^2$ | −26 |
| 6 | −33 | $3^4 5^2 7^2 11^2$ | −32 |
| 7 | −37 | $3^4 5^2 7^2 11^2 13^2$ | −36 |
| 8 | −47 | $3^4 5^2 7\,11^2 13^2$ | −46 |

Several things stand out.

First, the denominators of $b$ are exclusively powers of $2$, exactly as Theorem B predicts.

Second, the odd-prime denominators of $a$ often attain the square of the odd part of $\operatorname{lcm}(1,\ldots,2n-1)$\. But this pattern is not universal: at $n=8$, one factor of $7$ cancels.

Third, throughout this tested range,

$$
v_2(a)=v_2(b)-1.
$$

The same relationship appears throughout a much larger finite computation, apart from a low-degree exceptional case. **I regard that as a possible further congruence theorem, not yet a proof.**

The cancellation at $n=8$ is particularly relevant. It shows that exact prime-by-prime arithmetic can improve a generic common-denominator bound, but also that the improvement is irregular. A theorem about the distribution of these exceptional cancellations would be substantially more useful than extrapolating the initial pattern.

## 5\. Exact local arithmetic of the motivic–hypergeometric comparison factor

There is a second source of denominators that we can analyze completely.

Eskandari's Theorem 2.1 identifies two slices of the motivic family with hypergeometric integrals, multiplied by

$$
\mathcal A_\varepsilon(m,n)=
2^{-2n-3}
\frac{
\Gamma(n+\frac12)\Gamma(n+\frac32-\varepsilon)
}{
\Gamma(2n-m+\frac32-\varepsilon)
\Gamma(m+\frac12)
}.
$$

Define

$$
H(k)=\frac{(2k)!}{k!}.
$$

For the allowed range $0\le m\le2n+1-\varepsilon$,

$$
\boxed{
\mathcal A_\varepsilon(m,n)
=
2^{-2n-3}
\frac{H(n)H(n+1-\varepsilon)}
{H(2n-m+1-\varepsilon)H(m)}.
}
\tag{L}
$$

### Theorem C — Complete valuation formula for the comparison factor

For every allowed $m,n,\varepsilon$,

$$
\boxed{
v_2(\mathcal A_\varepsilon(m,n))=-2n-3.
}
\tag{M}
$$

For every odd prime $p$,

$$
\boxed{
\begin{aligned}
v_p(\mathcal A_\varepsilon(m,n))
={}&V_p(n)+V_p(n+1-\varepsilon)\\
&-V_p(2n-m+1-\varepsilon)-V_p(m),
\end{aligned}
}
\tag{N}
$$

where

$$
V_p(k)=\sum_{r\ge1}
\left(
\left\lfloor\frac{2k}{p^r}\right\rfloor
-\left\lfloor\frac{k}{p^r}\right\rfloor
\right).
$$

This follows directly from Legendre's factorial valuation formula.

The striking feature is (M): **the power of $2$ in the comparison factor is completely independent of $m$ and $\varepsilon$\.**

For example,

$$
\mathcal A_1(1,4)=\frac{35}{878592},
$$

with

$$
v_2=-11,\qquad v_3=-1,\qquad
v_{11}=v_{13}=-1.
$$

On the diagonal $m=n$, both comparison factors simplify to

$$
\boxed{\mathcal A_\varepsilon(n,n)=2^{-2n-3}.}
$$

The formulas are exact at every prime.

An important distinction: this is the valuation of the rational comparison factor, not automatically a denominator saving in the final period. The normalized hypergeometric integral may introduce offsetting arithmetic factors. We must analyze the full product before claiming any improvement.

## 6\. The octahedral symmetry gives an integral action at odd primes

The six points

$$
\mathcal S=\{0,\infty,1,-1,i,-i\}
$$

form an octahedral configuration on $\mathbb P^1$\.

Consider

$$
R(z)=iz,\qquad T(z)=\frac{1-z}{1+z}.
$$

Their permutations of the six points are

$$
R=(1\ i\ {-1}\ {-i}),
$$

$$
T=(0\ 1)(-1\ \infty)(i\ {-i}).
$$

A direct calculation gives

$$
R^4=T^2=(TR)^3=1,
$$

and the resulting permutation group has order $24$\. Hence

$$
\boxed{\langle R,T\rangle\cong S_4.}
$$

This produces a useful local theorem.

### Theorem D — Odd-prime integrality of the octahedral action

Let

$$
U=\mathbb P^1_{\mathbb Q(i)}\setminus\mathcal S
$$

and let $\Lambda_{\log}$ be the integral logarithmic de Rham lattice generated by

$$
\omega_a=\frac{dz}{z-a},
\qquad a\in\{0,1,-1,i,-i\}.
$$

Then $R$ and $T$ act by integral unimodular matrices on $\Lambda_{\log}$\.

In particular, for every odd prime $p$, their action preserves the corresponding lattice over $\mathbb Z_p[i]$\.

**Proof.** We have

$$
R^*\omega_a=\omega_{a/i}.
$$

For $a\ne-1$,

$$
\boxed{
T^*\omega_a=\omega_{T(a)}-\omega_{-1},
}
$$

while

$$
T^*\omega_{-1}=-\omega_{-1}.
$$

Thus every matrix entry is integral. Since both transformations are invertible and their inverses have the same property, the matrices are unimodular.

The six punctures remain disjoint over $\mathbb Z[i,1/2]$\. Therefore the action extends to the logarithmic lattice at every odd prime. $\square$

There is also an explicit invariant differential\:

$$
\boxed{
T^*\left(\frac{dz}{1+z^2}\right)
=-\frac{dz}{1+z^2}.
}
$$

This is exactly the symmetry underlying our earlier Catalan integral identities.

### What this buys us

This is a genuine arithmetic symmetry, not just a formal functional equation.

However, its implications are precise\:

- At odd primes, the $S_4$\-action on logarithmic cohomology is integral and cannot itself introduce denominators.
- For $p\ge5$, averaging projectors involving division by $|S_4|=24$ are also $p$\-integral.
- At $p=2,3$, such averaging requires additional care.

Most importantly, this does **not** mean that the $S_4$\-action preserves the entire original two-dimensional Catalan motive. The relative boundary and integration cycle matter. Eskandari–Murty–Nemoto already warn that even their quarter-turn automorphism does not preserve the original relative pair.

We therefore have a rigorous integral symmetry on the punctured curve, but the desired symmetry on the full framed period lattice remains to be constructed.

## 7\. The decisive prime-by-prime problem

The computations reveal where an actual improvement in the irrationality measure could come from.

Our formula for the $G$\-coefficient gives an exact dyadic denominator. Along proportional parameter rays, its exponential growth is already essentially determined.

The unresolved arithmetic is concentrated in the coefficient of $1$ and in possible cancellations between different hypergeometric presentations.

Suppose we can establish several denominator bounds $D_{\sigma,N}$ for the *same* period form $L_N$\. Then

$$
D_N^{\mathrm{orb}}=\gcd_\sigma D_{\sigma,N}
$$

is again a valid common denominator.

The quantity to study is

$$
\boxed{
\delta_{\mathrm{orb}}
=
\limsup_{N\to\infty}
\frac1N
\sum_p
\min_\sigma v_p(D_{\sigma,N})\log p.
}
$$

The goal is to show that this is strictly smaller than the presently available denominator-growth rate.

In particular, a bounded number of isolated cancellations cannot improve the leading exponential rate. We need savings at sufficiently many primes.

A concrete sufficient mechanism would be a uniform reduction of at least one unit of valuation for a positive proportion of the primes in an interval

$$
\alpha N<p<\beta N.
$$

If this reduction holds on a set whose sum of $\log p$ is at least $cN+o(N)$, it gives an exponential denominator saving of $e^{cN+o(N)}$\.

That is the prime-window theorem I would pursue next.

The likely inputs are finite-field hypergeometric congruences, the existing $S_5$ transformation identities, and the integral octahedral action. A compatibility theorem relating those transformations to the same rational linear forms is still necessary.

## 8\. Reproducible exact computations

I prepared a Python program that evaluates both rational coefficients using exact fractions, computes local valuations, and independently checks the binomial residue formula against the recurrence calculation.

**Catalan prime-valuation computations**

Python · standard library only · exact rational arithmetic

Download the script

For example\:

```bash
python catalan_prime_valuations.py \
  --eps 1 --s 0 --m 4 --n 4
```

It evaluates

$$
\begin{aligned}
I_1(0,4,4)
={}&-\frac{210854706467}{92484403200}\\
&+\frac{10439881}{4194304}G,
\end{aligned}
$$

and reports

$$
\begin{array}{c|rrrr}
p&2&3&5&7\\ \hline
v_p(a)&-23&-2&-2&-2\\
v_p(b)&-22&0&0&0
\end{array}
$$

The script's exact-arithmetic cross-checks passed over a grid of parameter values, including the exceptional boundary transition. This is computational verification of the formulas, not a formal Lean proof.

---

## Current status

| Result | Status |
|--------|--------|
| Explicit $G$\-coefficient for the three-parameter family | Proved |
| Exact 2-adic valuations of every $G$\-coefficient | Proved |
| Absence of odd-prime denominators in $G$\-coefficients | Proved |
| Exact arithmetic algorithm for the rational coefficient | Derived and checked |
| Prime valuations of the motivic–hypergeometric Gamma factor | Proved |
| Integral $S_4$\-action on punctured-curve logarithmic cohomology at odd primes | Proved |
| Full symmetry action on the framed Catalan period lattice | Open |
| Uniform exponential denominator saving from the transformation orbit | Open |
| Balanced forms implying $\mu(G)=2$ | Open |

**The most important finding is the separation of the arithmetic problem.** The $G$\-coefficient is now controlled exactly at every denominator prime. The remaining potential exponential savings must come from the rational extension coefficient, the arithmetic normalization of the full period, or the compatibility of multiple presentations.

I would next concentrate specifically on the odd primes $p\asymp N$, beginning with the diagonal hypergeometric family and Nesterenko's denominator formulas. We can use the exact computations above to identify congruence patterns, then test whether the $S_5$ transformations and the octahedral action explain a positive-density family of cancellations.

That is a concrete route toward a stronger irrationality measure. It does not yet establish exponent $2$, but it replaces the broad quantitative-fibre conjecture with a sharply defined local arithmetic problem.
