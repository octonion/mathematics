# A conditional seven-hat upper bound

The bound of 5,738 wins assumes the computational premises of the source paper. The checker in this directory covers the lower-bound construction and its best responses.

## 1. Exact compression inequality

Let $M_n$ denote the maximum number of winning configurations with $n$ hats per player, and write

$$
V_{2,n}=\frac{M_n}{4^n}.
$$

Our desired reverse recurrence is

$$
\boxed{M_{n+2}\le M_n+21\cdot4^{n-1}.}
$$

In probability normalization, this becomes

$$
V_{2,n+2}\le\frac{21}{64}+\frac{V_{2,n}}{16}.
$$

In signed-score normalization, with $s_n=4V_{2,n}-1$, it becomes

$$
\boxed{s_{n+2}\le\frac38+\frac{s_n}{16}.}
$$

Choose a triple of physical hat positions on each player. Condition on both triples being monochromatic. This event has probability $1/16$.

Collapsing each monochromatic triple to one hat produces a legal $n$-hat game, irrespective of the original strategies.

Thus the reverse recurrence follows whenever we can choose triples for which the signed-score contribution outside this monochromatic rectangle is at most $3/8$.

This identifies precisely the required compression inequality.

## 2. Proving compression from approximate cyclic structure

The cyclic capture argument in Section 8.3 of the Hexagon paper supplies an important sufficient condition: if either selector disagrees with a physical cyclic triple prescription on a mixed-input event of probability at most $3/32$, both strategies can be repaired to have compatible cyclic prefixes without decreasing their score.

For the repaired strategies, the score decomposes exactly:

| Rectangle | Signed-score contribution |
|--------|--------|
| Both triples mixed | $3/8$ |
| First mixed, second monochromatic | $0$ |
| First monochromatic, second mixed | $0$ |
| Both monochromatic | At most $s_n/16$ |

Consequently,

$$
s_{n+2}\le\frac38+\frac{s_n}{16}.
$$

This proves the desired reverse recurrence throughout the cyclic capture region, allowing arbitrary continuation strategies.

The question is whether every minimal counterexample can be forced into this region.

## 3. New ingredient: quantization of recursive regret

For seven hats, the finite input space provides an additional restriction absent from the general infinite-stack argument.

Use the paper's recursive-core potentials

$$
U=H+C,\qquad
\Phi=\frac12H+\frac23C.
$$

For a triangle continuation,

$$
\mathbb E\max_r\Phi(Y,r)=\frac{13}{2}.
$$

Define the regret

$$
\rho(Y)=\max_r\Phi(Y,r)-\Phi(Y,R(Y)).
$$

The head values differ by multiples of $16$, and the continuation values differ by multiples of $4$. Therefore,

$$
\rho(Y)\in\frac83\mathbb Z_{\ge0}.
$$

Since there are $128$ equally likely visible configurations, the average regret satisfies

$$
\boxed{\eta=\mathbb E\rho(Y)\in
\frac1{48}\mathbb Z_{\ge0}.}
$$

This discrete restriction is considerably stronger than treating the regret as an arbitrary real number.

### Eliminating the classified recursive configurations

Suppose the maximal complementary octet has score

$$
J\ge\frac{207}{32}=6.46875.
$$

The paper's four-dimensional classification applies because this exceeds $129/20=6.45$. Its nonrecursive cases are already bounded at the desired constant. The nontriangle recursive case is impossible because its potential maximum is at most $155/24$.

For a triangle continuation,

$$
\eta\le\frac{13}{2}-\frac{207}{32}
=\frac1{32}.
$$

Quantization therefore forces

$$
\eta\in\left\{0,\frac1{48}\right\}.
$$

In particular, **at most one of the 128 input configurations can have positive regret**.

On mixed inputs, a departure to another canonical cyclic row costs at least $8$, so such a departure is impossible with this regret budget.

If the single exceptional input instead selects a noncanonical row, assign that row to its correct cyclic class. This gives an exact three-class cyclic coarsening.

Appendix C's strengthened decoder now applies with class error $\delta=0$. For any hypothetical score $S>2/5$, its deficit satisfies

$$
D<\frac{13}{4}-8\frac25
=\frac1{20}<\frac1{16}.
$$

The decoder produces three physical outputs with mixed-input error less than

$$
\frac D2<\frac1{40}<\frac3{32}.
$$

The cyclic capture argument then proves the reverse recurrence for this strategy.

Thus every seven-hat counterexample above the existing classification threshold is eliminated.

## 4. The remaining seven-hat configurations

For seven physical outputs, quotient simultaneous sign reversal to obtain a six-dimensional character space.

Let $T$ be the total width, $A$ the maximal Fano-section score, and $J_1,\ldots,J_7$ the scores of its seven complementary cosets.

Then

$$
T=A+\sum_{i=1}^7J_i,
\qquad
A\le\frac{25}{4}.
$$

All these scores are integer multiples of $1/32$.

A counterexample to the conjectured seven-hat optimum must have at least 5,735 wins. Equivalently,

$$
T\ge\frac{1639}{32}.
$$

It follows that

$$
\max_i J_i
\ge\frac{1639-200}{32\cdot7}.
$$

By integrality,

$$
\max_i J_i\ge\frac{206}{32}.
$$

But Section 3 eliminates every counterexample with $J_i\ge207/32$. Hence any surviving counterexample necessarily satisfies

$$
\boxed{\max_i J_i=\frac{206}{32}.}
$$

Define integer deficits

$$
d_i=206-32J_i\ge0.
$$

The total-width inequality gives

$$
\begin{aligned}
\sum_{i=1}^7d_i
&\le32A+7\cdot206-1639\\
&=32A-197\\
&\le3.
\end{aligned}
$$

We have therefore reduced all remaining seven-hat counterexamples to the simultaneous conditions

$$
\boxed{
\begin{gathered}
197\le32A\le200,\\
\max_i J_i=\frac{103}{16},\\
\sum_{i=1}^7(206-32J_i)\le3.
\end{gathered}}
$$

At least four of the seven complementary cosets must attain exactly $103/16$.

This is a much more constrained problem than the original classification.

## 5. Improved seven-hat bound

Using the remaining possibilities,

$$
T\le\frac{200+7\cdot206}{32}
=\frac{1642}{32}.
$$

Converting back to winning counts yields

$$
\boxed{M_7\le5738.}
$$

Seven-hat probability bounds

Winning configurations out of 16,384. Upper bounds inherit the paper's computational premises.

| Bound | Probability |
|--------|--------|
| Attainable | 0.349975586 |
| Conjectured infinite optimum | 0.350000000 |
| New seven-hat upper bound | 0.350219727 |
| Hexagon unrestricted upper bound | 0.350781250 |

## 6. Remaining objective

The most promising next step is to prove a **simultaneous-coset rigidity lemma**: near-maximal Fano sections cannot support four or more complementary cosets of score $103/16$ unless the selector admits cyclic compression.

Unlike the individual-block inequalities, this would exploit compatibility among several character blocks and their shared physical output labels. It directly addresses the obstruction identified in Appendix D of the paper.

The full reverse recurrence remains open. The new finite reduction narrows the seven-hat problem to four potentially excessive integer winning counts, and the computational certificates inherited from the paper still require independent verification.
