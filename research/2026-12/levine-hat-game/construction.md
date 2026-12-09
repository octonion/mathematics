# Overlapping hat strategies and their exact winning counts

## 1. The strategy recurrence can be proved for every $n$

**Theorem.** For every positive integer $n$, there exist deterministic two-player strategies attaining exactly

$$
\boxed{
L_n=\frac{\lfloor (7/20)4^n\rfloor}{4^n}
=\frac7{20}-\frac{5+(-1)^n}{10\cdot4^n}.
}
$$

This proves your observed numerator pattern for an explicit family of strategies, without any computational search.

Bouquet et al. already describe a closely related construction for odd stack sizes in Theorem 26 of their April 2026 paper. Their description of the combining operation, however, is inconsistent about whether the blocks overlap. The proof below specifies the overlap explicitly, supplies a uniform proof for both parities, and makes the integer recurrence transparent.

### Overlapping composition lemma

Let $S$ be a strategy pair on $n$ hats and $T$ a strategy pair on $m$ hats. Suppose each player's strategy $S$ returns the same index on the two monochromatic inputs.

Construct a strategy on $n+m-1$ hats as follows:

- If the observed first $n$ hats are not monochromatic, apply $S$ to those hats.
- Otherwise, apply $T$ to hats $n,n+1,\ldots,n+m-1$.

The two blocks share exactly one hat.

The shared boundary hat preserves one independent fair bit when the first block is monochromatic.

Writing $w(S)$ for winning probability, the exact composition identity is

$$
\boxed{
w(S\star T)=w(S)+\frac{4w(T)-1}{4^n}.
}
$$

**Proof.** Partition the configurations according to the monochromatic status of the two initial blocks.

| Initial blocks | Probability | Effect of composition |
|--------|--------|--------|
| Neither monochromatic | $(1-2^{1-n})^2$ | Unchanged |
| Exactly one monochromatic | $2\cdot2^{1-n}(1-2^{1-n})$ | Conditional success remains $1/4$ |
| Both monochromatic | $4^{1-n}$ | Conditional success changes from $1/4$ to $w(T)$ |

For the mixed case, the monochromatic color must be black, with probability $1/2$. The other selected hat is black with conditional probability $1/2$, including when it is the shared boundary hat: a uniformly random nonmonochromatic string has balanced coordinate marginals.

When both initial blocks are monochromatic, their common colors are independent fair bits. Together with the new hats, these give exactly the ordinary $m$-hat problem.

Therefore,

$$
w(S\star T)-w(S)
=4^{1-n}\left(w(T)-\frac14\right).
$$

This proves the lemma. If both component strategies have color-independent choices on monochromatic inputs, the composition retains this property. $\square$

## 2. Explicit recursive strategy

In lexicographic order, with 0 denoting white and 1 denoting black, define the following symmetric three-hat strategy $T$:

| Observed hats | Selected index |
|--------|--------|
| 000 | 1 |
| 001 | 1 |
| 010 | 2 |
| 011 | 1 |
| 100 | 3 |
| 101 | 3 |
| 110 | 2 |
| 111 | 1 |

Direct enumeration gives exactly 22 winning configurations out of 64.

For the base cases, use:

$$
S_1=(1),\qquad S_2=(1,1,2,1).
$$

These attain $1/4$ and $5/16$, respectively.

Now recursively define

$$
\boxed{S_{n+2}=T\star S_n.}
$$

Operationally, both players examine successive overlapping triples, advancing by two positions whenever a triple is monochromatic. When fewer than three hats remain, they use the appropriate base strategy.

By the composition lemma,

$$
L_{n+2}
=\frac{11}{32}+\frac{4L_n-1}{64}
=\boxed{\frac{21}{64}+\frac{L_n}{16}}.
$$

Subtracting the fixed point $7/20$,

$$
L_{n+2}-\frac7{20}
=\frac1{16}\left(L_n-\frac7{20}\right).
$$

Solving this recurrence separately for the two parities proves the theorem:

$$
\boxed{
L_n=
\begin{cases}
\displaystyle\frac7{20}-\frac{2}{5\cdot4^n},&n\text{ odd},\\[6pt]
\displaystyle\frac7{20}-\frac{3}{5\cdot4^n},&n\text{ even}.
\end{cases}
}
$$

Thus your numerator recurrence is established for arbitrarily large stacks.

## 3. Optimality against arbitrary unilateral deviations

We can prove something stronger than mere attainability: **every strategy $S_n$ constructed above is its own optimal response.**

Use signed hats $X_i,Y_i\in\{-1,1\}$. Given the opponent's strategy $f$, an optimal response on observing $x$ selects a coordinate maximizing

$$
c_j(x)=\mathbb E[x_{f(Y)}Y_j].
$$

Suppose the first three coordinates of $x$ are mixed. The contribution from mixed opposing triples to the three head-coordinate scores is a permutation of

$$
\left(\frac12,0,-\frac12\right),
$$

and the prescribed coordinate attains $1/2$. The mixed-triple contribution to any tail-coordinate score is zero.

The monochromatic opposing event has probability $1/4$. Its contribution is identical for all three head coordinates, and the advantage it can confer on a tail coordinate relative to the prescribed head is at most

$$
\mathbb E\left[
\mathbf1_M|Y_j-Y_1|
\right]=\frac14.
$$

Consequently, the prescribed coordinate wins by a margin of at least $1/4$ over every tail coordinate.

If the observed initial triple is monochromatic, the mixed opposing event contributes zero to every score. The best-response calculation therefore reduces exactly to the residual game after identifying the three equal hats as one.

Induction from $S_1$ and $S_2$ proves the optimal-response assertion.

This establishes a Nash equilibrium for every finite stack size, with precisely the conjectured optimal winning count.

## 4. The resulting sharp lower bounds

Exact deficit of the constructed strategy from $7/20$ $logarithmic scale)

| Hats | Proven attainable winning count |
|--------|--------|
| 7 | 5,734 |
| 8 | 22,937 |
| 9 | 91,750 |
| 10 | 367,001 |
| 15 | 375,809,638 |
| 20 | 384,829,069,721 |
| 30 | 403,522,526,612,396,441 |

In particular, we have the exact-rate unconditional bound

$$
\boxed{V_{2,n}\geq\frac7{20}-O(4^{-n}).}
$$

This sharpens the near-optimal convergence-rate lower bound explicitly stated in Bouquet et al.'s Theorem 27.

## 5. What remains for global optimality

Let $M_n$ be the maximum winning count over *all* strategy pairs, rather than just the constructed ones.

The remaining target is the reverse recurrence

$$
\boxed{
M_{n+2}\leq21\cdot4^{n-1}+M_n.
}
$$

Together with our construction and the base cases, this would prove

$$
M_n=\left\lfloor\frac7{20}4^n\right\rfloor
$$

for every $n$, and therefore completely resolve Levine's conjecture.

A sufficient structural theorem would be that every maximizing strategy pair can be replaced, without loss, by one possessing a cyclic triple prefix with an arbitrary residual strategy.

There is already significant support for this approach: Section 8.3 of the new Hexagon paper establishes a cyclic capture argument whenever a selector is sufficiently close to such a physical cyclic rule, with mixed-input error at most $3/32$.

The missing step is proving that every minimal counterexample necessarily satisfies this structural condition. Mutual best-response optimality alone does not establish it.

## Status

| Result | Status |
|--------|--------|
| Numerator recurrence at the strategy level | Proven |
| Attainability for every finite stack size | Proven |
| Sharp $O(4^{-n})$ lower-bound rate | Proven |
| Mutual optimal-response property | Proven |
| Global upper-bound recurrence | Open |
| Exact infinite probability $7/20$ | Open |

The most promising next objective is the **cyclic-prefix compression theorem**. It would turn the strategy recurrence we have now established into a global optimality proof. I have not yet proved that compression theorem, so claiming the entire conjecture resolved would be premature.

Run [verify.py](verify.py) with Python 3 to enumerate the constructed strategies through eight hats and to check the prescribed best response for every observation.
