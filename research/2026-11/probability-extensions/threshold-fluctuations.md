# Threshold counts and quarter-power fluctuations

November 2026 research draft.

Their [proof](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/pomerance-sarkozy-fluctuations/PROOF.md) first approximates shifted arithmetic counts by independent Poisson variables and then studies how many cross their respective thresholds.

There is a clean general theorem underlying that step.

### The threshold-count identity

Let $Z$ be a nonnegative integer-valued random variable with finite mean. For independent copies $Z_0,Z_1,\ldots$, put

$$
S=\sum_{h\ge0}\mathbf1_{\{Z_h>h\}}.
$$

Then

$$
\boxed{\mathbb ES=\mathbb EZ},
\qquad
\boxed{\operatorname{Var}(S)=\frac12\mathbb E|Z-Z'|},
\tag{13}
$$

where $Z'$ is an independent copy.

The first formula is the integer tail-sum identity. For the second, use

$$
|Z-Z'|=
\sum_{h\ge0}
\left|
\mathbf1_{\{Z>h\}}-
\mathbf1_{\{Z'>h\}}
\right|.
$$

Taking expectations gives twice the sum of the Bernoulli variances.

Now suppose

$$
\frac{Z_N-\mu_N}{s_N}\Longrightarrow Z_\infty,
\qquad
\mu_N=\mathbb EZ_N,\qquad s_N\to\infty,
$$

with uniform integrability of the normalized variables. If

$$
c=\frac12\mathbb E|Z_\infty-Z_\infty'|>0,
$$

then

$$
\boxed{
\operatorname{Var}(S_N)\sim cs_N,
\qquad
\frac{S_N-\mu_N}{\sqrt{s_N}}
\Longrightarrow N(0,c).
}
\tag{14}
$$

The second step is simply a triangular-array CLT for independent bounded Bernoulli variables.

For $Z_N\sim\operatorname{Pois}(\lambda)$, $s_N=\sqrt\lambda$ and $c=1/\sqrt\pi$. Thus the threshold operation changes a square-root fluctuation width into a quarter-power fluctuation scale.

**Exact-mean centering is essential.** An approximation to $\mu_N$ good on the $s_N$ scale need not be good on the smaller $\sqrt{s_N}$ scale.

### A broader arithmetic theorem

The same proof extends from $\omega$ to bounded nonnegative integer weights on primes.

Let

$$
f(n)=\sum_{p\mid n}a_p,
\qquad 0\le a_p\le A,
$$

where the $a_p$ are fixed integers. Define

$$
M(t)=\sum_{p\le t}\frac{a_p}{p},
\qquad
V(t)=\sum_{p\le t}\frac{a_p^2}{p},
$$

and assume

$$
V(X)\sim v\log\log X,
\qquad v>0.
$$

For

$$
g_f(n)=\#\{m\le n:m+f(m)>n\},
$$

we obtain, with $n$ uniform up to $X$,

$$
\boxed{
\frac{g_f(n)-M(n)}{V(n)^{1/4}}
\Longrightarrow N(0,\pi^{-1/2}).
}
\tag{15}
$$

The corresponding second moment satisfies

$$
\frac1X\sum_{n\le X}(g_f(n)-M(n))^2
\sim\frac{\sqrt{V(X)}}{\sqrt\pi}.
\tag{16}
$$

The modifications are controlled:

1. Since $f\le A\omega$, the relevant shift window still has length $O_A(\log\log X)$.
2. Their Chinese-remainder incidence comparison remains unchanged.
3. The independent surrogate becomes a compound-Poisson variable
   $$
   Z_h=\sum_{y<p\le z}a_p\,\operatorname{Pois}(1/p).
   $$
4. Bounded jumps give its normal limit; (13) then gives the threshold variance.
5. The omitted-prime contribution is $O(\log\log\log X)$, negligible on the quarter-power scale.
6. Their second-moment transfer argument handles (16).

This is a meaningful application of our transfer viewpoint: it isolates a reusable probabilistic theorem and broadens the arithmetic result.

There is also a quantitative improvement available for their original theorem. Writing $L=\log\log X$, their existing estimates can be sharpened to a Kolmogorov error

$$
O\!\left(\frac{\log L}{L^{1/4}}\right).
$$

The main change is to use Chernoff concentration for their independent near-threshold error count instead of Markov’s inequality, followed by Berry–Esseen for the threshold sum. I would not claim this rate is sharp.
