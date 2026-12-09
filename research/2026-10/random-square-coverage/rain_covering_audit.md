# Random square coverage of a discrete torus: audit and strengthened results

**Date:** 23 October 2026.  
**Status:** A derivation and audit note, not a claim of bibliographic novelty. The local two-corner identities were checked independently by finite inclusion–exclusion. The asymptotic proofs below do not use simulation.

## 1. Model and Poissonization

Put `N = n^2` and `M = N/r^2`. Each discrete drop chooses a uniformly random anchor and covers an axis-aligned `r x r` block on the discrete torus. Let `T` be the number of drops needed to cover the torus. Add independent, rate-one exponential interarrival times and let `tau` be the continuous cover time.

Conditional on `T`, `tau` is Gamma with shape `T` and rate one. Thus

\[
\mathbb E\tau=\mathbb ET,\qquad
\operatorname{Var}(\tau)=\operatorname{Var}(T)+\mathbb ET,
\qquad \mathbb E(\tau-T)^2=\mathbb ET.
\]

At normalized time `u=t/M`, the number of arrivals at each anchor is independent Poisson with mean
\[
\ell=u/r^2.
\]
After a common translation of anchor coordinates, the anchors covering cell `v` can be written
\[
A_v=v+\{0,\ldots,r-1\}^2.
\]
A cell is vacant exactly when every anchor in `A_v` has zero arrivals.

For a fixed number `m` of drops, disjoint anchor sets are NOT independent: for two disjoint sets of size `r^2`, joint avoidance has probability `(1-2r^2/N)^m`, rather than `(1-r^2/N)^(2m)`. This is the gap in the original dependency-graph argument.

## 2. Exact corner identities

Call a vacant cell a root when its immediate western and southern neighbors are covered. Write `C(u)` for the number of roots. Set
\[
g_k=1-e^{-\ell k},\qquad
\Lambda(u)=N e^{-u}g_r^2.
\]
The western and southern covering requirements use two disjoint strips of `r` anchors outside `A_v`. Consequently
\[
\mathbb EC(u)=\Lambda(u)
=N e^{-u}(1-e^{-u/r})^2. \tag{2.1}
\]

Assume `n>2r+2`, so local intersections do not have additional torus wraps. For `1 <= a,b <= r`, define
\[
D_{a,b}=r(a+b)-ab.
\]
Writing `I_v` for the root indicator, the exact two-root probabilities are
\[
\mathbb E[I_0 I_{(a,b)}]
=e^{-u-\ell D_{a,b}}g_r^2 g_a g_b, \tag{2.2}
\]
\[
\mathbb E[I_0 I_{(a,-b)}]
=e^{-u-\ell D_{a,b}}g_r^2
\left[g_a g_b+e^{-\ell(a+b-1)}(1-e^{-\ell})\right]. \tag{2.3}
\]
The other two quadrants follow by translation and exchange of the roots. If one coordinate of the nonzero displacement is zero and the other has absolute value at most `r`, the joint probability is zero.

For (2.2), conditional on both vacancy blocks being empty, two required strips still have length `r`, and the remaining two have lengths `a,b`; all four are disjoint. For (2.3), the short strips overlap in exactly one anchor. Their simultaneous occupancy probability is
\[
1-e^{-\ell a}-e^{-\ell b}+e^{-\ell(a+b-1)}
=g_a g_b+e^{-\ell(a+b-1)}(1-e^{-\ell}).
\]
This shared-anchor term must not be discarded.

### A uniform dependency bound

A root depends on anchors in a square of side `r+1`. Use the dependency neighborhood of displacements with both coordinates of absolute value at most `r`. The usual Chen–Stein sums satisfy
\[
b_1\le\frac{(2r+1)^2}{N}\Lambda^2
\le\frac{9\Lambda^2}{M}. \tag{2.4}
\]
From (2.2)–(2.3), `D_{a,b} >= r(a+b)/2`, `g_a g_b <= ell^2 ab`, and
\[
e^{-\ell(a+b-1)}(1-e^{-\ell})\le\ell,
\]
we obtain, with `h=u/r`, `q=e^{-h/2}`,
\[
b_2\le 4\Lambda\ell^2\left(\frac{q}{(1-q)^2}\right)^2
+2\Lambda\ell\left(\frac{q}{1-q}\right)^2.
\]
Since `ell=h^2/u`,
\[
\frac{h^4e^{-h}}{(1-e^{-h/2})^4}\le16,
\qquad
\frac{h^2e^{-h}}{(1-e^{-h/2})^2}\le4,
\]
so
\[
\boxed{b_2\le\Lambda\left(\frac8u+\frac{64}{u^2}\right).} \tag{2.5}
\]
The dependency-graph Poisson theorem gives
\[
\left|\mathbb P(C(u)=0)-e^{-\Lambda(u)}\right|
\le (1\wedge\Lambda^{-1})(b_1+b_2). \tag{2.6}
\]

### From roots to full coverage

If neither coordinate-zero axis contains a vacancy, any nonempty vacant set has a root: take the lexicographically first vacant cell. On a specified row, a nonempty proper vacant set has a horizontal start. The expected number of starts is `n e^{-u} g_r`. The probability that the entire row is vacant is `e^{-un/r}`. Therefore
\[
0\le \mathbb P(C(u)=0)-\mathbb P(\tau\le Mu)
\le 2n e^{-u}g_r+2e^{-un/r}.
\]
In particular,
\[
\boxed{
\begin{aligned}
\left|\mathbb P(\tau\le Mu)-e^{-\Lambda(u)}\right|
\le{}&(1\wedge\Lambda(u)^{-1})
\left[\frac{9\Lambda(u)^2}{M}
+\Lambda(u)\left(\frac8u+\frac{64}{u^2}\right)\right]\\
&+\frac{2\Lambda(u)}{n(1-e^{-u/r})}+2e^{-un/r}.
\end{aligned}} \tag{2.7}
\]
This bound is valid for every `u>0` and `n>2r+2`. Its constants are deliberately not optimized.

## 3. One Gumbel theorem for every r=o(n)

Assume `1<=r=o(n)`. Let `b=b(n,r)>2` be the larger solution of
\[
N e^{-b}(1-e^{-b/r})^2=1. \tag{3.1}
\]
It exists for all sufficiently large `n`. The left side is strictly decreasing for `b>2`. Moreover
\[
b\to\infty,\qquad b=\log M+O(\log\log M),\qquad M\to\infty.
\]
Indeed `1-e^{-z}` is comparable to `min(1,z)`, and (3.1) implies `e^b <= M b^2` and `e^b >= cM` for `b>=1`.

For fixed real `x`,
\[
\Lambda(b+x)=e^{-x}
\left(\frac{1-e^{-(b+x)/r}}{1-e^{-b/r}}\right)^2\longrightarrow e^{-x}.
\]
Here the logarithmic derivative of `1-e^{-u/r}` is at most `1/u`. Also
\[
n(1-e^{-b/r})\asymp n\min(1,b/r)\to\infty.
\]
Every term in (2.7) vanishes. Hence
\[
\frac\tau M-b\Rightarrow G,
\qquad \mathbb P(G\le x)=e^{-e^{-x}}. \tag{3.2}
\]
At each fixed `x`, the Poissonized distribution error relative to this Gumbel law is
\[
O_x\left(\frac1b+\frac1M+
\frac1{n(1-e^{-b/r})}+e^{-(b+x)n/r}\right).
\]

### An explicit centering

Put `L=log M`. Then
\[
\beta=L+2\log\bigl(r(1-e^{-L/r})\bigr) \tag{3.3}
\]
satisfies
\[
b-\beta=O\left(\frac{\log L}{L}\right)=o(1).
\]
To see this, write (3.1) as `b=log N+2 log(1-e^{-b/r})`. The derivative of the right-hand side is at most `2/b`, while `b-L=O(log L)`. Thus `beta` may replace `b` in every first-order limiting statement.

The familiar regimes are consequences, not separate theorems:

- If `r=o(log N)`, then `b=log N+o(1)`.
- If `r/log N -> c in (0,infinity)`, then `b=log N+2 log(1-e^{-1/c})+o(1)`.
- If `r/log M -> infinity`, then `b=log M+2 log log M+o(1)`.

The third line recovers the fixed-square case of the classical continuum covering normalization. No continuum theorem is used in the proof above.

## 4. Moments and de-Poissonization

Distributional convergence is not by itself sufficient for moment convergence. Here are the required bounds.

For the upper tail, noncoverage implies a root or a vacancy on a coordinate axis. Equation (2.7)'s elementary root/axis argument, without Poisson approximation, and concavity of `1-e^{-u/r}` give, uniformly for `y>=0` and large `n`,
\[
\mathbb P(\tau/M-b>y)\le C(1+y)^2e^{-y}. \tag{4.1}
\]

For the lower tail, at time `u>=1` choose test cells with spacing
\[
d=\max(1,\lceil r/u\rceil)
\]
in both coordinates, using `floor(n/d)` positions per coordinate. If `Z` counts vacant test cells, then
\[
\mu=\mathbb EZ\ge cN e^{-u}\min(1,u/r)^2\ge c\Lambda(u).
\]
For two dependent test cells at displacement `(a,b)`, their joint vacancy probability is at most
\[
e^{-u}\exp\left(-\frac{u}{2r}(|a|+|b|)\right).
\]
Since `ud/r>=1`, summing these geometric tails over the test grid shows `Var(Z)<=C mu`. Chebyshev gives
\[
\mathbb P(\tau\le Mu)\le C/\Lambda(u). \tag{4.2}
\]
For `0<=y<=b/2`, concavity gives `Lambda(b-y)>=e^y/4`, whence
\[
\mathbb P(\tau/M-b<-y)\le Ce^{-y}. \tag{4.3}
\]
For `b/2<y<=b`, monotonicity bounds this probability by `Ce^{-b/2}`. It is zero for `y>b`. Equations (4.1)–(4.3) give uniform integrability of every fixed power.

Consequently all centered moments in (3.2) converge. In particular
\[
\mathbb E\tau=M(b+\gamma+o(1)),\qquad
\operatorname{Var}(\tau)=M^2(\pi^2/6+o(1)).
\]
The Gamma coupling now gives
\[
\mathbb E\left|\frac{\tau-T}{M}\right|^2
=\frac{\mathbb ET}{M^2}=O(b/M)\to0.
\]
For any fixed `p>=2`, conditional Gamma central-moment bounds give
\[
\mathbb E|\tau-T|^p\le C_p\bigl(\mathbb ET^{p/2}+\mathbb ET\bigr).
\]
Jensen, conditional on `T`, gives `ET^q<=E tau^q` for `q>=1`; the preceding bounds therefore show `(tau-T)/M ->0` in every fixed `L^p`. Thus
\[
\boxed{T/M-b\Rightarrow G}
\]
with convergence of all centered moments, and
\[
\boxed{\mathbb ET=M(b+\gamma+o(1)),\qquad
\operatorname{Var}(T)=M^2(\pi^2/6+o(1)).}
\]

## 5. Fixed-r second-order expansion

Now fix an integer `r>=2`. Let
\[
a=1/r,\quad \varepsilon=N^{-1/r},\quad
\delta=(2r-1)/r^2>a.
\]
At `u=log N+x`,
\[
\Lambda(u)=e^{-x}(1-\varepsilon e^{-ax})^2.
\]
For distinct neighboring roots, both displacement coordinates must be nonzero, and the union of the two vacant blocks has size at least `r^2+2r-1`. Thus the sharper fixed-r estimates are
\[
b_1=O_r(Ne^{-2u}),\qquad
b_2=O_r(Ne^{-(1+\delta)u}). \tag{5.1}
\]

There is a sharper topological bound than the axis estimate, needed especially when `r=2`. If a nonempty vacant set has no root, each vacant vertex has a vacant western or southern predecessor. Following predecessors for `n-1` steps gives `n` distinct vertices. There are at most `N 2^{n-1}` such directed paths. Their union of covering-anchor sets contains at least `n` anchors. Hence
\[
\mathbb P(C(u)=0,\tau>Mu)
\le N2^{n-1}e^{-nu/r^2}. \tag{5.2}
\]

Equations (5.1)–(5.2) imply, on compact `x` intervals,
\[
\mathbb P(\tau/M-\log N\le x)
=e^{-e^{-x}}\left[1+2\varepsilon e^{-(1+a)x}\right]+o(\varepsilon). \tag{5.3}
\]
This expansion can be integrated against every fixed polynomial weight. For completeness, take the lower cutoff `-2 log log N`. On and above that cutoff, (5.1) has integrable error `O_r(N^{-delta} (log N)^A+N^{-1}(log N)^B)=o(epsilon)`, with suitable fixed exponents for each weight; (5.2) is much smaller. Below the cutoff, `floor(n/r)^2` cells have disjoint anchor sets, giving
\[
\mathbb P(\tau/M-\log N\le x)\le\exp(-c_r e^{-x}),
\]
so the omitted integral is smaller than every negative power of `N`. The Taylor remainder in (5.3) is also `o(epsilon)` in these weighted integrals.

It follows that
\[
\boxed{
\mathbb ET=M\left[\log N+\gamma
-2\Gamma(1+1/r)N^{-1/r}+o(N^{-1/r})\right].} \tag{5.4}
\]
Writing `psi` for the digamma function, a further consequence is
\[
\boxed{
\operatorname{Var}(T)=M^2\left[\frac{\pi^2}{6}
+4\Gamma(1+1/r)\bigl(\psi(1+1/r)+\gamma\bigr)N^{-1/r}
+o(N^{-1/r})\right]-\mathbb ET.} \tag{5.5}
\]
The subtraction `-ET` is exact de-Poissonization and matters numerically at small sizes. The derivation uses
\[
\int_{\mathbb R}e^{-e^{-x}}e^{-(1+a)x}\,dx=\Gamma(1+a),
\quad
\int_{\mathbb R}x e^{-e^{-x}}e^{-(1+a)x}\,dx=-\Gamma'(1+a).
\]
The CDF expansion (5.3) is stated for continuous time; no second-order discrete CDF transfer is being asserted. Formula (5.4) transfers by equality of means and (5.5) by the exact variance identity. The restriction `r>=2` is essential for this particular first-correction argument.

## 6. Exact sequential representation and finite formulas

Reveal anchors without replacement in a uniform random order, and let `K` be the number of distinct anchors required to cover. The discovery order is independent of the waiting times between successive new anchors. Therefore
\[
T\stackrel d=\sum_{k=0}^{K-1}G_k,
\qquad
G_k\sim\operatorname{Geom}((N-k)/N),
\]
where the geometric variables, with support `{1,2,...}`, are mutually independent and independent of `K`.

In particular
\[
\mathbb E(T\mid K)=N(H_N-H_{N-K}),
\]
\[
\operatorname{Var}(T\mid K)
=N^2(H_N^{(2)}-H_{N-K}^{(2)})-N(H_N-H_{N-K}).
\]
These provide a Rao–Blackwellized simulation method that separates spatial geometry from repeated anchors.

Let `i(j)` count `j`-element unseen-anchor subsets containing no complete `r x r` block, and put
\[
q_j=1-i(j)/\binom Nj=\mathbb P(K>N-j).
\]
Then
\[
\boxed{\mathbb ET=N\sum_{j=1}^N\frac{q_j}{j},}
\]
\[
\boxed{\operatorname{Var}(T)=
2N^2\sum_{j=1}^N\frac{q_j}{j}(H_N-H_{j-1})-(\mathbb ET)^2-\mathbb ET.}
\]
The expectation formula was inadvertently absent from the previous response.

For every `1<=r<=n`,
\[
\frac{N}{r^2}H_{\lfloor n/r\rfloor^2}\le\mathbb ET
\le\frac{N}{r^2}H_N.
\]
The lower bound uses disjoint anchor blocks. The upper bound follows because the covered-cell events are positively associated in the independent-anchor Poisson model, so `P(tau<=t)>=(1-e^{-r^2t/N})^N`.

## 7. Rectangles

On an `n1 x n2` torus, use `R x S` drops. Let `N=n1 n2`, `M=N/(RS)`, and assume `R=o(n1)`, `S=o(n2)`. The exact root intensity is
\[
\Lambda(u)=N e^{-u}(1-e^{-u/R})(1-e^{-u/S}).
\]
The pair calculation is identical with union increment `Sa+Rb-ab`. The same bounds `b1<=9 Lambda^2/M` and `b2<=Lambda(8/u+64/u^2)` hold. Axis errors become
\[
\frac{\Lambda}{n_2(1-e^{-u/S})}
+\frac{\Lambda}{n_1(1-e^{-u/R})}
+e^{-u n_1/R}+e^{-u n_2/S}.
\]
Thus the larger solution of `Lambda(b)=1` centers a Gumbel limit, with convergence of all centered moments. An explicit equivalent is, with `L=log M`,
\[
L+\log\bigl(R(1-e^{-L/R})\bigr)
+\log\bigl(S(1-e^{-L/S})\bigr).
\]
No bounded aspect-ratio hypothesis is needed under these assumptions.

## 8. The opposite endpoint: nearly full squares

Let `r=n-k`, where `1<=k=o(n)`. Every proper square misses a horizontal strip and a vertical strip of width `k`. Two proper squares never cover the torus: a horizontal missing strip of one crosses a vertical missing strip of the other. Thus `T>=3` deterministically.

Three drops cover precisely when their three missing horizontal intervals are pairwise disjoint and their three missing vertical intervals are pairwise disjoint. For `n>=3k`, cyclic spacing gives
\[
\boxed{\mathbb P(T=3)
=\left[\frac{(n-3k+2)(n-3k+1)}{n^2}\right]^2.}
\]
Consequently `T->3` in every fixed `L^p`. More precisely, with `a=(2k-1)/n`,
\[
\mathbb ET=3+6a+O(a^2),\qquad
\operatorname{Var}(T)=6a+O(a^2).
\]
Indeed the exact three-drop formula gives `P(T>3)=6a+O(a^2)`. For four drops, expand the intersection of their missing horizontal-or-vertical strips into 16 choices. A nonempty term requires either two independent pair overlaps or a triple overlap, so `P(T>4)<=14a^2+2a^3`. Subsequent independent three-drop blocks have failure probability `O(a)`, giving the stated first and second moment expansions.

This is different from `r=n`, for which `T=1` exactly.

## 9. Numerical audit performed for this note

- The exact two-root formulas were compared with independent inclusion–exclusion for 4,800 choices of square size, displacement, and Poisson parameter. Maximum absolute discrepancy: approximately `3.8e-16`.
- Exhaustive unseen-set enumeration and an independent full-state Markov recursion both give:
  - `n=3,r=2`: mean `5.607142857142858`, variance `3.6926020408163254`.
  - `n=4,r=2`: mean `11.930758130758134`, variance `19.940536860310374`.
- Fresh simulation for `n=8,r=2`, 200,000 samples, seed 20261023, gives a Rao–Blackwellized mean `72.37173` with standard error `0.04134`, and variance estimate `411.9342` with approximate standard error `1.5537`.
- The first-order mean approximation is `75.77758`; (5.4) gives `72.23267`. Formula (5.5), retaining the de-Poissonization term and substituting the corrected mean, gives variance `418.4874`.

Simulation is a check, not part of any proof. The earlier response's simulation runs are not used as evidence here.

## References and scope

1. R. Arratia, L. Goldstein, L. Gordon, *Poisson Approximation and the Chen–Stein Method*, Statistical Science 5 (1990), 403–434, especially Theorem 1 and the discussion of marked/compound Poisson approximations.
2. S. Janson, *Random coverings in several dimensions*, Acta Mathematica 156 (1986), 83–118, Theorem 1.1 and the fixed-cube example in Section 9.
3. The user's Math Stack Exchange answer, *How long does it take for rain drops cover a square?*, answer 5137187, for the original fixed-r statement and unseen-anchor counting formulation.

The all-scale square/rectangle derivation above is an improvement over the preceding conversation. It is not a completed priority search. Higher-dimensional and nonrectangular analogues require their own dependence estimates; an exact expected corner count alone is not a proof of those analogues.
