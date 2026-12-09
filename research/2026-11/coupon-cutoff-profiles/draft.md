# Terminal coupon counts and candidate cutoff profiles

November 2026 research draft.

## 1. What does the entire terminal phase look like?

The Gumbel theorem describes the moment at which the *last* unfinished coupon type completes. But the process leading up to completion contains considerably more information.

Let $b=b_{n,m}$ solve

$$
nQ_m(b)=1,\qquad a=\frac{Q_m(b)}{f_m(b)},
$$

and define $D_n(x)$ to be the number of coupon types still missing their $m$\-th copy at Poissonized time $b+ax$.

The exact independence of coupon streams gives

$$
D_n(x)\sim\operatorname{Bin}
\left(n,Q_m(b+ax)\right).
$$

Since $nQ_m(b+ax)\to e^{-x}$,

$$
\boxed{D_n(x)\Rightarrow\operatorname{Pois}(e^{-x}).}
$$

This is stronger than the Gumbel law, which only concerns the event $D_n(x)=0$.

There is also a natural point-process strengthening. If $S_i$ is the time at which coupon $i$ receives its $m$\-th copy, consider

$$
\Xi_n=\sum_{i=1}^n
\delta_{(S_i-b)/a}.
$$

The expected limit is a Poisson point process on $\mathbb R$ with intensity

$$
\boxed{e^{-x}\,dx.}
$$

The first completion time, the second-to-last completion time, and all subsequent terminal order statistics then become parts of one limiting object.

For example, the time $T^{(k)}$ when at most $k$ coupon types remain unfinished should satisfy

$$
\Pr\left(
\frac{T^{(k)}-nb}{na}\le x
\right)
\longrightarrow
e^{-e^{-x}}
\sum_{j=0}^{k}\frac{e^{-jx}}{j!}.
$$

This follows fairly directly from the terminal-defect method and should extend to the discrete process by de-Poissonization.

**Why interesting:** It describes the entire final sequence of coupon completions and supplies explicit laws for partial completion thresholds. It is also a useful foundation for the sibling and coverage problems.

I would regard this as a natural extension, not claim novelty without comparing it with existing extreme-value point-process results.

## 2. How far behind are the last surviving coupon types?

This may be the most surprising question raised by the paper.

The Gumbel distribution is unchanged as $m$ grows, but **the internal structure of the last few unfinished coupon types undergoes a phase transition**.

At the cutoff center $b=b_{n,m}$, select a coupon type conditional on its being unfinished. Let

$$
R=m-N(b)
$$

be the number of additional copies it still needs, where $N(b)\sim\operatorname{Pois}(b)$.

Its conditional law is exactly

$$
\Pr(R=d\mid R\ge1)
=
\frac{e^{-b}b^{m-d}/(m-d)!}{Q_m(b)},
\qquad 1\le d\le m.
$$

Now consider three regimes.

**Regime A: $m=o(\log n)$**

$$
\boxed{\Pr(R=1\mid R\ge1)\to1.}
$$

Almost every surviving coupon type needs exactly one more copy.

---

**Regime B: $m/\log n\to\alpha\in(0,\infty)$**

Let $r>1$ solve $r-1-\log r=1/\alpha$. Then

$$
\boxed{
\Pr(R=d\mid R\ge1)
\longrightarrow
(1-r^{-1})r^{-(d-1)}.
}
$$

The remaining number of copies has a geometric distribution.

---

**Regime C: $m/\log n\to\infty$**

Put $s_{n,m}=\sqrt{m/(2\log n)}$. Then

$$
\boxed{
\frac{R}{s_{n,m}}
\ \Big|\ (R\ge1)
\Rightarrow\operatorname{Exp}(1).
}
$$

The last surviving coupon types can be missing a diverging number of copies.

These conclusions follow from ratios of consecutive Poisson probabilities, together with the Gamma-quantile asymptotics. They are not stated in Castro–Marinho's theorem.

They provide a probabilistic explanation for the increasing cutoff width:

$$
\text{remaining copies per laggard}
\quad\asymp\quad
\text{cutoff width in per-type time}.
$$

In the high-multiplicity regime, a surviving coupon needs approximately $\sqrt{m/(2\log n)}$ additional copies, rather than just one.

There is an appealing marked point-process theorem here: the unfinished coupon types form an asymptotically Poisson population, while their remaining workloads have a degenerate, geometric, or exponential law according to the growth regime.

This is a concrete strengthening worth investigating. I have not established that the marked formulation is absent from the existing extreme-value literature.

## 3. Is there a universal second-order Gumbel profile?

This could be the most useful analytic strengthening of the paper.

Both papers prove convergence to

$$
G(x)=e^{-e^{-x}},
$$

but neither gives a uniform expansion of the error across all growth rates of $m$.

Let

$$
h_m(t)=\frac{f_m(t)}{Q_m(t)},\qquad
a=\frac1{h_m(b)},
$$

and introduce the dimensionless curvature

$$
\kappa_{n,m}=a^2h_m'(b).
$$

There is an exact identity:

$$
\boxed{
\kappa_{n,m}
=1-a\left(1-\frac{m-1}{b}\right).
}
$$

A Taylor expansion of the Gamma log-tail suggests

$$
\log\bigl(nQ_m(b+ax)\bigr)
=-x-\frac12\kappa_{n,m}x^2
+\text{higher-order terms}.
$$

Consequently, the first correction to Gumbel should be

$$
\boxed{
\Pr\left(\frac{T_{n,m}-nb}{na}\le x\right)
=
G(x)\left[
1+\frac{\kappa_{n,m}}2x^2e^{-x}
+\text{smaller terms}
\right].
}
$$

The striking point is that $\kappa_{n,m}$ has different asymptotic sizes.

When $m/\log n\to\alpha$,

$$
(\log n)\kappa_{n,m}\longrightarrow K(\alpha),
$$

where the candidate limiting coefficient is

$$
\boxed{
K(\alpha)=
\begin{cases}
0,&\alpha=0,\\[2pt]
\displaystyle\frac1{\alpha(r_\alpha-1)^2},
&0<\alpha<\infty,\\[6pt]
\frac12,&\alpha=\infty,
\end{cases}
}
$$

with $r_\alpha-1-\log r_\alpha=1/\alpha$.



Illustrative values of the asymptotic coefficient; the formula, rather than the plotted numerical values, defines the proposed limit.

For fixed $m\ge2$, the curvature is much smaller:

$$
\kappa_{n,m}\sim\frac{m-1}{(\log n)^2}.
$$

For $m\gg\log n$,

$$
\kappa_{n,m}\sim\frac1{2\log n}.
$$

Thus there is a second-order phase diagram that is invisible at the level of ordinary Gumbel convergence.

**Research question:** Can one prove the expansion uniformly for arbitrary $m=m(n)$, with a remainder $o(1/\log n)$ on compact $x$\-intervals?

The leading calculations above support the conjecture; they do not yet constitute a proof of the uniform remainder. Establishing it would give explicit finite-size error estimates and improve the practical accuracy of every cutoff approximation in the paper.

## 4. Which non-Gumbel cutoff profiles can occur?

Uniform coupon probabilities give a universal Gumbel limit, but carefully tuned heterogeneous populations need not.

There is a surprisingly simple example.

Fix $0<\beta<1$. Construct two types of coupon populations:

- $n$ ordinary types, each with sampling weight $1$;
- $\lfloor n^\beta\rfloor$ rarer types, each with sampling weight $\beta$.

Normalize by

$$
H_n=n+\beta\lfloor n^\beta\rfloor.
$$

Consider the ordinary one-copy coupon collector. At time

$$
t=H_n(\log n+x),
$$

the two populations contribute expected missing-type counts tending to

$$
e^{-x}
\quad\text{and}\quad
e^{-\beta x},
$$

respectively.

Therefore,

$$
\boxed{
\Pr\left(
\frac{T_n}{H_n}-\log n\le x
\right)
\longrightarrow
\exp\left(-e^{-x}-e^{-\beta x}\right).
}
$$

This is **not a Gumbel distribution** when $0<\beta<1$.

The derivation is immediate from independent Poisson thinning; standard de-Poissonization applies because the window is order $n$.

The broader question is more interesting than the example:

> Which limiting cutoff profiles can be constructed by competing populations of coupon types with different frequencies and different required multiplicities?

For finitely many contributing populations, one might obtain

$$
F(x)=
\exp\left(
-\sum_{j=1}^{k}c_j e^{-\lambda_jx}
\right),
\qquad c_j,\lambda_j>0.
$$

Could arbitrary suitable mixtures

$$
F(x)=\exp\left(
-\int_0^\infty e^{-\lambda x}\,\mu(d\lambda)
\right)
$$

be realized as coupon-collection limits?

Your general unequal-probability terminal-defect theorem already provides a framework for sufficient conditions. What is missing is a classification or realization theory explaining the full range of possible profiles.

I would rate this direction highly because it changes the question from *why is the answer always Gumbel in the uniform model?* to *exactly which probability structures force Gumbel, and which produce something else?*
