# Alternating-path and digit expansions for the discrepancy

## 1. An exact alternating path formula

Recall the remainder identity we derived:

$$
\boxed{
E(n)=\alpha^3-\alpha^2E(n-1)
-\alpha E(H(n-1))
-E(H^2(n-1)).
}
\tag{1}
$$

We can expand this recurrence completely.

Construct a directed graph on the positive integers. From each vertex $m\ge1$, draw three labeled edges:

| Edge | Destination | Weight |
|--------|--------|--------|
| Type 1 | $m-1$ | $\alpha^2$ |
| Type 2 | $H(m-1)$ | $\alpha$ |
| Type 3 | $H^2(m-1)$ | $1$ |

Keep only edges whose destination is positive. Distinct labeled edges count separately even when they have the same destination.

Let $\mathcal P(n)$ be the set of all directed paths starting at $n$, including the empty path. For a path $P$, write $r(P)$ for its length and $c_1(P),c_2(P)$ for its counts of type 1 and type 2 edges.

Then

$$
\boxed{
E(n)=\alpha^3
\sum_{P\in\mathcal P(n)}
(-1)^{r(P)}
\alpha^{2c_1(P)+c_2(P)}.
}
\tag{2}
$$

**Proof.** Expand (1) recursively. Each time we descend along an edge, we acquire its weight and a minus sign. Every positive vertex contributes the constant term $\alpha^3$. Because every edge decreases the index, all paths are finite, and the expansion terminates. $\square$

This has precisely the form you anticipated:

$$
\sum_P(-1)^{a(P)}b(P),
$$

where $a(P)$ is combinatorial and $b(P)$ is a monomial.

It is a genuine identity derived directly from Hofstadter's recurrence. Its limitation is that the graph still depends on $H$, so it does not yet give an independent formula for computing $H(n)$.

## 2. A floor-based signed expansion with no nested recursion

This is closer to what you proposed.

Let

$$
A_0=1,\quad A_1=2,\quad A_2=3,
\qquad A_{j+3}=A_{j+2}+A_j,
$$

and set $A_{-1}=1$.

These numbers have the elementary combinatorial formula

$$
\boxed{
A_j=\sum_{k=0}^{\lfloor(j+2)/3\rfloor}
\binom{j-2k+2}{k}.
}
\tag{3}
$$

Indeed, the summand counts the $k$\-element subsets of $\{1,\ldots,j\}$ whose successive elements differ by at least three. The total is $A_j$.

Write the canonical Narayana expansion of $n$ as

$$
n=\sum_{j\ge0}\eta_j(n)A_j,
\qquad \eta_j(n)\in\{0,1\}.
$$

No two selected indices differ by less than three. The established digit-shift theorem says

$$
H(n)=\sum_j\eta_j(n)A_{j-1}.
$$



Now define

$$
f_j=\{\alpha A_j\},\qquad
s_j=A_{j-1}-\lfloor\alpha A_j\rfloor.
$$

Since $|A_{j-1}-\alpha A_j|<1$, we have $s_j\in\{0,1\}$. Consequently,

$$
A_{j-1}-\alpha A_j=s_j-f_j.
$$

Its sign is completely determined by $s_j$. More precisely, define

$$
a(j)=1-s_j
$$

and

$$
b(j)=s_j(1-f_j)+(1-s_j)f_j>0.
$$

Then

$$
\boxed{
H(n)-\alpha n
=
\sum_{\substack{j\ge0\\\eta_j(n)=1}}
(-1)^{a(j)}b(j).
}
\tag{4}
$$

This is an exact finite signed sum of the form you anticipated. The signs are determined by floors, while the magnitudes are piecewise affine expressions in $\alpha$.

### An even simpler carry formula

Let

$$
\varepsilon(n)=H(n)-\lfloor\alpha n\rfloor.
$$

Taking integer and fractional parts gives

$$
\boxed{
\varepsilon(n)=
\sum_j\eta_j(n)s_j
-
\left\lfloor
\sum_j\eta_j(n)f_j
\right\rfloor.
}
\tag{5}
$$

This has a purely combinatorial interpretation:

- The first sum counts the selected digits whose individual contributions round upward.
- The second counts the carries produced when their fractional parts are added.

For example, $58=41+13+4=A_9+A_6+A_3$. We have $s_9=s_6=s_3=1$, and

$$
f_9+f_6+f_3=2.575012622\ldots
$$

so

$$
\varepsilon(58)=3-\lfloor2.575012622\ldots\rfloor=1.
$$

In particular, the sharp discrepancy theorem can be restated as a **carry-counting theorem**:

$$
\boxed{
\sum_{j\in D}s_j-1
\ \le\
\left\lfloor\sum_{j\in D}f_j\right\rfloor
\ \le\
\sum_{j\in D}s_j
}
\tag{6}
$$

for every nonempty admissible set $D$ of Narayana indices.

This is a promising alternative target for an elementary proof. Instead of bounding complex oscillations, we could try to pair the local roundings with fractional carries.

## 3. An exact alternating binomial-polynomial expansion

We can also eliminate the fractional-part functions from the individual remainders.

Define

$$
C_{-1}(x)=0
$$

and, for $j\ge0$,

$$
\boxed{
C_j(x)=
\sum_{r=0}^{\lfloor j/2\rfloor}
(-1)^{j-r}\binom{j-r}{r}x^{2j-3r}.
}
\tag{7}
$$

The first few are

$$
\begin{aligned}
C_0(x)&=1,\\
C_1(x)&=-x^2,\\
C_2(x)&=x^4-x,\\
C_3(x)&=-x^6+2x^3,\\
C_4(x)&=x^8-3x^5+x^2.
\end{aligned}
$$

These polynomials enumerate compositions into parts 1 and 2, with one minus sign per part.

### Proposition

For every $j\ge0$,

$$
\boxed{
A_{j-1}-\alpha A_j
=
\alpha^3\bigl(C_j(\alpha)-\alpha C_{j-1}(\alpha)\bigr).
}
\tag{8}
$$

**Proof.** The generating function of the $C_j(\alpha)$ is

$$
\sum_{j\ge0}C_j(\alpha)z^j
=\frac1{1+\alpha^2z+\alpha z^2}.
$$

The digit discrepancies $d_j=A_{j-1}-\alpha A_j$ satisfy

$$
d_{j+2}=-\alpha^2d_{j+1}-\alpha d_j,
$$

with

$$
d_0=\alpha^3,\qquad d_1=-\alpha^3(\alpha+\alpha^2).
$$

Thus

$$
\sum_{j\ge0}d_jz^j
=
\frac{\alpha^3(1-\alpha z)}
{1+\alpha^2z+\alpha z^2},
$$

which proves (8) by comparing coefficients. $\square$

We therefore obtain a second exact formula:

$$
\boxed{
H(n)-\alpha n
=
\alpha^3\sum_j\eta_j(n)
\bigl(C_j(\alpha)-\alpha C_{j-1}(\alpha)\bigr).
}
\tag{9}
$$

Every summand is now an explicit finite alternating polynomial with binomial coefficients. No nested $H$ evaluations, irrational-angle calculations, or complex roots are necessary.

## 4. The research opportunity

These descriptions suggest two complementary approaches.

The **alternating tiling expansion** may permit a sign-reversing involution that cancels most contributions and leaves a small positive remainder. This is analogous in spirit to the combinatorial cancellation method we explored for the Hofstadter–Conway sequence.

The **carry representation** may be even more useful. If we can prove (6) directly from the spacing condition on Narayana digits, we obtain the sharp bound

$$
-1<H(n)-\alpha n<1
$$

without the absolute-value estimates of our preceding proof.

The identities above are exact, but they still use the known digit-shift theorem to connect the combinatorics to $H$. I have not established that these specific formulations are new.

**I would pursue the carry-counting formulation first.** It turns the analytic-looking discrepancy inequality into an integer combinatorial assertion: for every admissible digit selection, the number of fractional carries must equal the number of upward roundings, or be exactly one less.
