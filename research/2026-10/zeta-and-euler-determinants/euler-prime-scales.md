## 2. What our earlier work tells us to preserve

I recovered our related Gamma/Stokes audit. It explicitly identified two unresolved points: normalized moment constructions could lose the Gamma factor being studied, and numerical vanishing of a Stokes expression had not been lifted to the required arithmetic relation. Those cautions apply directly here.

### Differentiating a normalized construction can erase $\gamma$

Consider
$$
m_k(a)=\Gamma(a+k)=\Gamma(a)(a)_k.
$$
After normalization,
$$
\frac{m_k(a)}{m_0(a)}=(a)_k,
$$
and therefore
$$
\left.\frac{d}{da}(a)_k\right|_{a=1}=k!H_k.
$$
There is no $\gamma$ left.

By contrast,
$$
\Gamma'(k+1)=k!(H_k-\gamma).
$$

Thus differentiating a construction *after* removing $\Gamma(a)$ does not recover the desired constant. A successful derivative construction must preserve the missing normalization datum.

This is also why I would not dismiss the approach merely because elementary Gamma moments contain factorials. A suitable basis can remove those factorials from the entries while retaining $\gamma$, as we will see below.

### The compact integral and the tail must remain in the same arithmetic argument

Define
$$
A(z)=\operatorname{Ein}(z)
=\sum_{n\ge1}\frac{(-1)^{n+1}z^n}{n\,n!},
$$
and, for $z>0$,
$$
D(z)=e^zE_1(z)
=\int_0^\infty\frac{e^{-t}}{z+t}\,dt.
$$
Write
$$
\delta=D(1)
$$
for the Euler–Gompertz constant. Then
$$
A(z)=\gamma+\log z+e^{-z}D(z),
$$
so
$$
\boxed{\gamma=A(1)-e^{-1}\delta.}
$$

Equivalently,
$$
\gamma=
\int_{[0,1]^2}e^{-xy}\,dx\,dy
-
\int_{[1,\infty)^2}e^{-xy}\,dx\,dy.
$$

The first term is compact; the second carries the tail at infinity. Controlling the first term alone does not control their arithmetic cancellation.

The geometric interpretation is already well developed: Fresán–Jossen construct the exponential motive associated with $\gamma$, prove that the relevant extension is nontrivial, and derive transcendence consequences **conditional on an exponential period conjecture**. Consequently, proving geometric nontriviality again would not supply the missing arithmetic comparison.

## 3. A successful transfer from the Catalan argument

Here is a particularly simple matrix containing only rational numbers and $\gamma$.

Let $L_i(x)$ be the ordinary Laguerre polynomials, with
$$
\int_0^\infty e^{-x}L_i(x)L_j(x)\,dx=\delta_{ij}.
$$
For $0\le i,j<N$, define
$$
C_N(X)_{ij}=
\begin{cases}
H_i-X,&i=j,\\[2mm]
-\dfrac1{|i-j|},&i\ne j,
\end{cases}
\qquad H_0=0.
$$

A direct calculation gives
$$
\boxed{
C_N(\gamma)_{ij}
=
\int_0^\infty e^{-x}L_i(x)L_j(x)\log x\,dx.
}
$$

To verify this, differentiate generalized Laguerre orthogonality at parameter $0$, using
$$
\left.\partial_\alpha L_i^{(\alpha)}(x)\right|_{\alpha=0}
=
\sum_{k<i}\frac{L_k(x)}{i-k}.
$$
The diagonal derivative is $H_i-\gamma$, and the off-diagonal derivative gives $-1/|i-j|$.

Two useful features are immediate:

1. The coefficient of $\gamma$ is $-I_N$, so it has full rank.
2. The factorials have disappeared from the entries.

### A complete prime-scale nonvanishing lemma

**Lemma.** For any rational number $a/b$ and any odd prime $p\nmid b$,
$$
\boxed{
v_p\!\left(\det C_{2p}(a/b)\right)=-2p.
}
$$
In particular, the determinant is nonzero.

**Proof.** The entries of $pC_{2p}(a/b)$ are $p$-integral. Write
$$
i=Ip+r,\qquad I\in\{0,1\},\quad 0\le r<p.
$$
Modulo $p$,
$$
p(H_i-a/b)\equiv I.
$$
For an off-diagonal entry,
$$
-\frac{p}{|i-j|}
$$
vanishes modulo $p$ except when $|i-j|=p$, when it equals $-1$.

Ordering the indices in pairs $r,r+p$, the reduction becomes a direct sum of $p$ copies of
$$
\begin{pmatrix}
0&-1\\
-1&1
\end{pmatrix}.
$$
Each block has determinant $-1$. Hence $\det(pC_{2p})$ is a $p$-adic unit, proving the valuation formula. $\square$

This is precisely the kind of independent nonvanishing certificate suggested by the Catalan manuscript, with a $2\times2$ certificate.

### A denominator bound with an explicit constant

Let
$$
\Delta_N=\det C_N(\gamma).
$$
Under the hypothesis $\gamma\in\mathbb Q$, whenever $\Delta_N\ne0$, the same prime analysis gives
$$
\boxed{
\log|\Delta_N|
\ge-\left(\frac34+o(1)\right)N^2.
}
$$

Here is where the constant comes from.

For $\sqrt N<p\le N/2$, the elementary estimate is
$$
v_p(\Delta_N)\ge-N.
$$
For $N/2<p<N$, the reduction of $pC_N$ has rank $2(N-p)$, yielding the sharper bound
$$
v_p(\Delta_N)\ge-2(N-p).
$$
The aggregate contribution of smaller primes and the fixed denominator of $\gamma$ is $o(N^2)$. The prime number theorem then gives contributions
$$
\frac12N^2+o(N^2)
\quad\text{and}\quad
\frac14N^2+o(N^2)
$$
from the two large-prime ranges.

Therefore, an analytic estimate
$$
\log|\Delta_{2p}|
\le-\left(\frac34+\varepsilon\right)(2p)^2
$$
along unbounded primes would prove irrationality.

**We do not have that estimate.** Numerical calculations of the plain Laguerre determinant instead give:

| $N$ | $\log|\det C_N(\gamma)|$, approximately |
|---:|---:|
| 20 | $14.59$ |
| 100 | $118.68$ |
| 500 | $782.60$ |
| 1000 | $1699.20$ |

These are diagnostic computations, not a proved asymptotic. But they give no support for the required negative quadratic exponent.

There is also a structural reason for caution. The off-diagonal part $B_N$ satisfies
$$
\|B_N\|_F^2
=
2\sum_{k=1}^{N-1}\frac{N-k}{k^2}
\le\frac{\pi^2}{3}N.
$$
A min–max argument shows that most eigenvalues of $C_N(\gamma)$ are at least a constant times $\log N$. A determinant as small as $e^{-cN^2}$ would therefore require exceptionally small remaining eigenvalues. The moment identity does not itself produce them.

**What transfers successfully is the arithmetic and nonvanishing argument. The matrix still needs a substantially different analytic construction.**

## 4. A successful transfer from the $\zeta(5)$ argument—and an exact failure test

The most literal transfer begins with the positive functional
$$
\mu(R)=
\int_0^\infty
R(y^2)\frac{2y}{e^{2\pi y}-1}\,dy.
$$
Its polynomial moments are rational:
$$
\mu(t^e)=\frac{(-1)^eB_{2e+2}}{2e+2}.
$$
Binet’s formula gives
$$
\boxed{
\mu\!\left(\frac1{t+j^2}\right)
=
\gamma+\log j-H_j+\frac1{2j}.
}
$$
The extra $\log j$ is the central difference from the pole functional used for $\zeta(5)$.

### Why the literal positive full-grid construction loses rank

Take
$$
D_K(t)=\prod_{j=1}^K(t+j^2)
$$
and a square numerator
$$
\frac{S(t)^2P(t)^2}{D_K(t)}.
$$
Its residue at $-j^2$ is
$$
c_j=
\frac{S(-j^2)^2P(-j^2)^2}{D_K'(-j^2)},
$$
whose sign, when nonzero, is $(-1)^{j-1}$.

Formal cancellation of all prime logarithms requires
$$
\sum_{j=1}^K v_\ell(j)c_j=0
\qquad\text{for every prime }\ell.
$$

For $\ell=2$, every nonzero summand has negative sign, so all even-node residues must vanish. The remaining odd-node residues are nonnegative; the equations for odd primes then force every residue with $j\ge2$ to vanish.

Only the pole $j=1$ survives.

For a whole Gram matrix, this means the coefficient matrix of $\gamma$ has rank at most one. The high-degree mechanism has collapsed.

This is a genuine obstruction, but its scope matters: it concerns this **full-grid, square-numerator construction with formally canceled logarithms**. It does not rule out other positive constructions.

### An explicit escape: pair multiplicatively related poles

For an integer $a\ge2$, put
$$
R_a(t)=\frac2{t+a^2}-\frac1{t+a^4}.
$$
Then
$$
R_a(t)=
\frac{t+2a^4-a^2}{(t+a^2)(t+a^4)}>0
\qquad(t\ge0),
$$
while
$$
2\log a-\log(a^2)=0.
$$
Consequently,
$$
\boxed{
\mu(R_a)
=
\gamma-2H_a+H_{a^2}
+\frac1a-\frac1{2a^2}.
}
$$

This cancels the unwanted logarithm and retains one copy of $\gamma$.

Now choose $a_1,\dots,a_n$ such that all $2n$ numbers $a_i,a_i^2$ are distinct, and set
$$
R(t)=\sum_{i=1}^nR_{a_i}(t)>0.
$$
Choose rational interpolation polynomials $P_i$, of degree below $2n$, satisfying
$$
P_i(-a_j^2)=P_i(-a_j^4)=\delta_{ij}.
$$
Define
$$
G_{ij}(\gamma)=\mu(RP_iP_j).
$$

For $i\ne j$, all pole residues vanish. On the diagonal, the only surviving residues are $2,-1$ at the corresponding pair. The polynomial quotient contributes only rational moments. Therefore
$$
\boxed{
G(X)=A+XI_n,\qquad A\in M_n(\mathbb Q).
}
$$
Moreover, $G(\gamma)$ is positive definite because it is a Gram matrix for a positive measure and linearly independent polynomials.

Thus
$$
\det G(X)\in\mathbb Q[X]
$$
is monic of degree $n$, and
$$
\boxed{\det G(\gamma)>0.}
$$

This meets two difficult requirements simultaneously: complete logarithm cancellation and a full-rank occurrence of $\gamma$.

### What happens after optimal denominator clearing?

I tested
$$
a_i=n+i,\qquad 1\le i\le n,
$$
using exact rational arithmetic for every matrix entry and polynomial coefficient. The computation includes the full polynomial quotient, not just the pole residues.

Let
$$
Q_n(X)=c_n\det G(X)
$$
be the primitive integer polynomial with positive leading coefficient. Since $\det G(X)$ is monic, $c_n$ is its exact least denominator clearing.

The resulting natural logarithms are:

| $n$ | Raw $\log\det G(\gamma)$ | Arithmetic cost $\log c_n$ | Normalized $\log Q_n(\gamma)$ |
|---:|---:|---:|---:|
| 1 | $-3.337$ | $3.178$ | $-0.159$ |
| 2 | $-13.581$ | $49.145$ | $35.564$ |
| 4 | $-59.549$ | $397.040$ | $337.491$ |
| 6 | $-137.567$ | $1263.145$ | $1125.579$ |
| 8 | $-247.459$ | $2743.564$ | $2496.105$ |

The symbolic arithmetic is exact; the displayed logarithms are high-precision numerical evaluations, independently rechecked.

The first polynomial is simply
$$
Q_1(X)=24X-13.
$$
By $n=8$, the raw determinant is extremely small, but its primitive integer value is approximately $e^{2496}$.

This is an informative failure. It cannot be repaired by discovering a smaller common denominator for the same polynomial: the normalization is already minimal. Nor can an invertible rational change of basis repair it, because such a change only multiplies the determinant by a rational square and leaves its primitive integer polynomial unchanged.

The square pairing introduces harmonic numbers with indices of order $n^2$. That is a plausible source of the excessive arithmetic growth, although eight terms do not prove an asymptotic impossibility theorem.

**The construction shows that positivity, logarithm cancellation, and growing degree are achievable. Its current arithmetic cost is prohibitive.**
