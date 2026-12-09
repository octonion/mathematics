# Coupling the two sampling conventions

This follow-up identifies the earlier model and separates the sampling conventions. Recovered from the October discussion “Asymptotic Analysis Addition”.

## 1. They study almost exactly your model

Your sequence is

$$
F_{n+1}=F_n+F_{I_n},
\qquad I_n\sim\operatorname{Unif}\{1,\ldots,n-1\}.
$$

In the inclusive convention, equation (7) of the source discussed in October, with $\gamma=1$, is

$$
X_n=X_{n-1}+X_{Q_n},
\qquad Q_n\sim\operatorname{Unif}\{0,\ldots,n-1\}.
$$

The distinction is important: **your recurrence excludes the immediately preceding term from the random selection; theirs includes it.**

Their §2.1, *Uniform $P(q)$*, derives a Laguerre-polynomial expression for the mean, while your solution involves an associated Laguerre polynomial with parameter $-1$.

| Property | Your sequence | Austin–Rodgers |
|--------|--------|--------|
| Random choice | Excludes latest term | Includes latest term |
| Mean | $2L_{n-2}^{(-1)}(-1)$ | $L_n(-1)$, with their indexing |
| Polynomial prefactor | $n^{-3/4}$ | $n^{-1/4}$ |
| Exponential factor | $e^{2\sqrt n}$ | $e^{2\sqrt n}$ |

Thus the two processes have the same dominant stretched-exponential scale, but different polynomial prefactors.

Their §2.1 also calculates the second-moment growth exponent, which is particularly relevant to our new calculations.

## 2. The second-moment exponent was already discovered

More importantly, the earlier paper by I. Krasikov, G. J. Rodgers, and C. E. Tripp, [Growing Random Sequences (2004)](https://bura.brunel.ac.uk/bitstream/2438/419/1/Growing%20Random%20Sequences.pdf), derives the second-moment growth exponent

$$
\boxed{
\delta=\sqrt{2(5+\sqrt{17})}
=4.271558410\ldots
}
$$

for their inclusive model.

The moment calculation for the exclusive model in [the companion note](moments.md) gives the same exponent. Their equation (17), on page 4, gives it explicitly.

Consequently, I should withdraw the suggestion that the algebraic second-moment exponent is a new discovery. The exact recurrence and rigorous Perron-matrix proof for your particular model remain useful, but the principal exponent has a clear precedent.

There is an even earlier source:

[Ben-Naim and Krapivsky, Growth and Structure of Stochastic Sequences (2002)](https://arxiv.org/abs/cond-mat/0208072).

They studied the inclusive model and numerically estimated the typical growth as

$$
X_n\asymp\exp(\beta\sqrt n),
\qquad \beta\approx1.889,
$$

distinct from the mean's exponent $2$. They also reported approximately Gaussian fluctuations of $\log X_n$, on a scale of order $n^{1/4}$. Those are numerical findings, not proofs of an almost-sure limit or central limit theorem.

These references significantly change the research picture. They do not resolve the exact asymptotics of your model, but they provide a well-developed nearby theory and a concrete candidate for its typical growth exponent.

## 3. A coupling that transfers their results to your model

There is a useful additional observation: despite the different sampling rules, the two processes can be coupled so that their logarithms differ by only $O(\log n)$ almost surely.

**Proposition.** Let $F_n$ be your sequence, and let $X_n$ be the Austin–Rodgers sequence, shifted so that $X_2=1$, $X_3=2$. There exists a coupling under which

$$
\boxed{
0\le\log X_n-\log F_n
\le(\log2+o(1))\log n
\quad\text{a.s.}
}
$$

**Proof.** At step $n\ge3$, couple the random choices as follows:

- With probability $1-1/(n-1)$, choose the same index uniformly from $\{2,\ldots,n-1\}$ in both processes.
- With probability $1/(n-1)$, choose index $1$ for $F$ and index $n$ for $X$.

These give precisely the required marginal distributions: uniform on $\{1,\ldots,n-1\}$ for $F$, and uniform on $\{2,\ldots,n\}$ for $X$.

Let $R_n$ count the exceptional choices before step $n$. Monotonicity and induction give

$$
F_n\le X_n\le2^{R_n}F_n.
$$

The exceptional events are independent, with probabilities $1/(n-1)$. The strong law yields

$$
\frac{R_n}{\log n}\longrightarrow1
\quad\text{almost surely}.
$$

Taking logarithms proves the proposition.

### Consequences

This coupling establishes that

$$
\liminf\frac{\log F_n}{\sqrt n}
=
\liminf\frac{\log X_n}{\sqrt n},
$$

and likewise for the limsup, almost surely.

In particular, if one proves

$$
\frac{\log X_n}{\sqrt n}\longrightarrow\beta
$$

for the older process, the identical result follows immediately for yours.

Even more, the difference $O(\log n)$ is negligible on the proposed $n^{1/4}$ fluctuation scale. Thus any distributional central limit theorem for the centered logarithm of one process transfers to the other.

This is a stronger relationship than merely observing equal leading moment exponents.
