# Superstar Moran fixation times: exact finite-fitness reduction and a strong-selection limit theorem

**Working research note, 23 October 2026.** These are the claims established in this note. The main remaining open case is the full fixation-time distribution for a fixed advantageous fitness `1 < r < infinity` with growing branch/reservoir sizes. A Gumbel strong-selection limit is not a solution of that fixed-fitness problem.

## The model and clock convention

There are `B` branches, each with `L` reservoir vertices and a directed stem of `H >= 1` vertices, plus one central hub. The arrows run hub -> each of the `n=BL` reservoir vertices, each reservoir -> the first stem vertex in its branch, the successive stem vertices in order, and final stem vertex -> hub. Hence `N=B(L+H)+1` vertices.

Moran birth-death updating chooses a parent in proportion to fitness (`r` for mutants, `1` for residents), then selects one outgoing neighbor uniformly. In *scaled continuous time*, every mutant has an independent reproduction clock of rate `1` and every resident a clock of rate `1/r`. The sequence of update events is exactly the standard discrete Moran chain. All results start with a **single mutant reservoir vertex**. At `r=infinity`, residents never reproduce.

## Theorem A: exact exchangeability reduction for all finite r

Let `n_{k,s}` be the number of branches with `k` mutant reservoir vertices and stem bit pattern `s in {0,1}^H` (1 means mutant). Set `h in {0,1}` for the hub. Then the state `(h,(n_{k,s}))` is a continuous-time Markov chain, for every `B,L,H,r`. The number of formal lumped states is at most

`2 * binomial(B+(L+1)*2^H -1, (L+1)*2^H -1)`.

Write `c=n_{k,s}`, `n=BL`, and `s_j` for the `j`th stem bit. Each transition below has an extra factor `c` when it changes a branch of type `(k,s)`:

1. Hub -> reservoir: if `h=1` and `k<L`, `k -> k+1` at rate `c*(L-k)/n`; if `h=0` and `k>0`, `k -> k-1` at rate `c*k/(r*n)`.
2. Reservoir -> stem 1: if `s_1=0`, `s_1 -> 1` at rate `c*k`; if `s_1=1`, `s_1 ->0` at rate `c*(L-k)/r`.
3. Stem `j` -> stem `j+1`: when their types differ, the latter adopts the former at rate `c` for `s_j=1`, and `c/r` for `s_j=0`.
4. Final stem -> hub: if `h=0`, the hub becomes mutant at rate `sum_{k,s} n_{k,s} s_H`; if `h=1`, it becomes resident at rate `(1/r)*sum_{k,s}n_{k,s}(1-s_H)`.

All other transitions are inert phenotype updates. The generator therefore tracks full within-stem correlations, not merely the number of mutant stem cells. This gives an exact finite-dimensional algorithm and resolvent description of the **entire conditional fixation-time distribution**, but not an asymptotic closed-form limit when `B,L` grow at fixed `r`.

For the transient generator `Q` and the rate vector `c_+` into the all-mutant state, set `A=-Q` and `h=A^{-1}c_+`. Then

`E[e^{-sT};fixation] = [(sI+A)^{-1} c_+]_{initial}`,

and the transform conditional on fixation is obtained by dividing by `h_initial`. Weighted moments satisfy `A m_1 = h` and `A m_{k+1}=(k+1)m_k`, hence `E[T^k|fix]=m_{k,initial}/h_initial`.

### Independent verification

`exact_superstar.py` implements the lumped rates, while `verify_full.py` independently constructs the labeled `2^N` birth-death process. They agree on fixation probability, conditional mean, and conditional variance for `B=2`, `L=1 or 2`, `H=1 or 2`, and `r=2,10,infinity`, with discrepancies below `2e-13` (double precision). This validates the generator implementation for these examples; it is not a substitute for proof of the asymptotics.

## Theorem B: Gumbel fixation time at infinite fitness

Let `n=BL -> infinity`, and let the stem length and branch number vary subject to

`H+log B = o(n)`.

Denote the scaled continuous-time fixation time at `r=infinity` by `T_inf`. Then, writing `G` for a standard Gumbel random variable (`P(G <=x)=exp(-exp(-x))`),

`(T_inf - n log n)/n ==> G`.

Furthermore,

`E[T_inf] = n H_{n-1} + O(H+log B)`,

`Var(T_inf)/n^2 -> pi^2/6`.

The asymptotic law follows with an explicit `L^1` sandwich error of order `(H+log B)/n`, before the ordinary coupon-collector-to-Gumbel approximation.

### Proof

Before the hub first becomes mutant, no other branch can be infected. The initial mutant reservoir infects its stem, and infection traverses the `H` stem vertices to the hub via `H+1` successive independent rate-one clocks. Consequently the first-hub infection time `U` has distribution `Gamma(H+1,1)`.

After `U`, the mutant hub remains mutant forever. Its rate-one reproduction clock is thinned independently among its `n` reservoir neighbors, so the `n-1` reservoir vertices other than the initial mutant are infected after independent `Exp(1/n)` times `tau_i`. Let `C=max_i tau_i`. Then

`P(C<=t)=(1-exp(-t/n))^(n-1)`

and `(C-n log n)/n ==> G`.

For each other branch, once its first reservoir is infected, the stem becomes entirely mutant in a time stochastically bounded by an independent `Gamma(H,1)` variable, because the first mutant reservoir never becomes resident and the directed stem is an infection chain. It follows that there is a coupling such that

`U+C <= T_inf <= U+C+max_{1<=b<=B} Z_b`, with `Z_b ~ Gamma(H,1)`.

By the exponential moment bound `E exp(Z_b/2)=2^H`,

`E max_b Z_b <= 2(H log 2 + log B +1)`.

Thus `E[T_inf-(U+C)] = O(H+log B)` and, by similar second-moment estimates, the difference divided by `n` tends to zero in `L^2` under the stated condition. The results follow from the exact moments of `C`: `E C=n H_{n-1}`, `Var C = n^2 sum_{j=1}^{n-1}j^{-2}`.

## Theorem C: update-count Gumbel law

Let `J_inf` be the number of **standard Moran update attempts**, including attempts that leave types unchanged, until fixation at infinite fitness. In addition to the assumptions of Theorem B, assume

`H log n / L -> 0`.

Then

`(J_inf - n^2(log n-1))/n^2 ==> G`.

Indeed, in scaled continuous time the total reproduction-attempt rate is the number `M(t)` of mutant vertices. Thus the update counter has the decomposition

`J_inf = integral_0^{T_inf} M(t) dt + martingale`

where the martingale variance is `E integral M(t)dt = O(N n log n)`; the martingale divided by `n^2` vanishes in `L^2` under these hypotheses.

Between first hub infection and the time `C` when all reservoirs are mutants, the integral of the *number of resident reservoir vertices* is exactly `sum_{i=1}^{n-1} tau_i`. Its mean is `n(n-1)` and variance is `n^2(n-1)`, so this term divided by `n^2` tends to 1 in `L^2`. The contribution from resident stem vertices is at most `BH*C`, which is `o_P(n^2)` under `H log n/L ->0`. The contributions before first hub infection and after the reservoirs are complete are `o_P(n^2)` by the Gamma bounds. Finally `N/n=1+H/L+1/n`, so replacing `N*C` by `n*C` produces an `o_P(n^2)` error. Therefore

`J_inf = n C - sum_i tau_i +o_P(n^2)`

and the stated Gumbel limit follows. The mean is `n^2(log n+gamma-1)+o(n^2)` and the variance is asymptotic to `(pi^2/6)*n^4`.

The `-1` shift matters: counting Moran updates is **not** the same as reading time from the mutant-rate-one continuous-time clock.

## Theorem D: quantitative finite-fitness coupling

Use the same scaled-clock representation with mutant rate one and resident rate `1/r`. Couple the finite-fitness chain to the infinite-fitness process by sharing all mutant Poisson clocks and adding the independent resident clocks. Before the infinite-fitness process fixes, the total rate of resident reproduction is at most `N/r`. Thus the probability of *any* resident reproduction before the infinite-fitness fixation time is bounded by

`delta <= (N/r) E T_inf <= (N/r) [n H_{n-1}+C(H+log B)]`.

On the complement of this event, **the entire paths and update-event counts agree**, and the finite-fitness path necessarily fixes. Therefore the conditioned finite-fitness fixation-time law and the infinite-fitness law have total-variation distance at most `O(delta)` (indeed at most `2delta` if `delta<1/2`). In particular, if

`r_N / (N(n log n+H+log B)) -> infinity`, 

the Gumbel conclusion of Theorem B applies to finite `r_N`; under the hypotheses of Theorem C, its update-count conclusion also transfers.

This is a rigorous *strong-selection* regime, not the main fixed-fitness superstar problem.

## What remains open

1. Fixed `r>1`, with `B,L -> infinity`, `H` fixed: asymptotic conditional fixation-time law and its skew. The 2015 train analysis treats correlations necessary for fixation probability, but does not supply a global fixation-time distribution.
2. Uniform strong amplification when `H=H_N -> infinity`, `r` fixed, with the relevant `B,L,H` scaling. Need global occupation-time and mixing bounds for branching mutant trains and resident reversions.
3. Joint transition `r-1 ->0` with `H,B,L` growing. Need a principled boundary-layer/averaging theorem with quantified errors.
4. Critical crossover between reservoir coupon collection and stem completion when `H` is so long that the maximum stem-propagation delay is comparable to `n log n`.

The most useful next step is an exact **first-reservoir-event Markov renewal kernel**: hold the reservoir counts fixed and integrate the full fast stem/hub generator until the next reservoir change, retaining the fast state at that change. A scalar birth-death approximation discards necessary stem-train correlations. The resolvent of the fast generator is the proper kernel; estimates of its mixing/carry-over dependence are the remaining hard theorem.

## Literature context

- Hathcock & Strogatz, *Fitness dependence of the fixation-time distribution for evolutionary dynamics on graphs* (2019), https://doi.org/10.1103/PhysRevE.100.012408 . Superstar fixation-time distribution is explicitly identified as future work in Hathcock's 2022 dissertation.
- Jamieson-Lane & Hauert, *Fixation probabilities on superstars, revisited and revised* (2015), https://arxiv.org/abs/1312.6333 . Their correlated mutant trains correct an earlier incorrect independent-stem heuristic.
- Brewster, Nowak & Tkadlec, *Fixation times on directed graphs* (2024), https://doi.org/10.1371/journal.pcbi.1012299 . Their Theorem 4 establishes a polynomial mean bound for all balanced graphs (which include superstars), not a limiting fixation-time distribution.
- Ottino-Löffler, Scott & Strogatz, *Evolutionary dynamics of incubation periods* (2017), https://pmc.ncbi.nlm.nih.gov/articles/PMC5739548/ . Includes infinite-fitness Gumbel fixation laws for the star; the superstar theorem here is an analogous extension, with the normalizations and conditions stated above.
