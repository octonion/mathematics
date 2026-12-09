# An omnific factorial and local asymptotic corrections

November 2026 research draft addressing the integrality and asymptotic questions in [Harris, §§6.3 and 7](https://arxiv.org/html/2611.11591v1). The support and summability arguments require mathematical review. The accompanying finite calculation checks coefficients of the formal shift identity.

## 2. An omnific factorial with omnific binomial coefficients

Write $\mathbf{Oz}$ for the omnific integers. In Conway normal form, these are the surreals
$$
x=\sum_\gamma c_\gamma\omega^\gamma
$$
whose exponents are nonnegative and whose coefficient at exponent $0$ is an ordinary integer.

We can construct a function
$$
F:\mathbf{Oz}_{\ge0}\longrightarrow\mathbf{Oz}_{>0}
$$
with all the following properties:
$$
F(0)=1,\qquad F(x+1)=(x+1)F(x),
$$
$$
F(m)=m!\qquad(m\in\mathbb N),
$$
and, for positive infinite $x$,
$$
F(x)=\sqrt{2\pi x}\,(x/e)^x
\left(1+\frac1{12x}+O(x^{-2})\right).
$$

More significantly,
$$
\boxed{
\frac{F(n)}{F(k)F(n-k)}\in\mathbf{Oz}_{>0}
\qquad
(n,k\in\mathbf{Oz},\ 0\le k\le n).
}
$$

When both $k$ and $n-k$ are infinite, this binomial coefficient is actually **purely infinite**: every exponent in its normal form is positive.

### The construction

Let
$$
S(x)=\sqrt{2\pi x}\exp(x\log x-x)
$$
and introduce the formal Stirling correction
$$
C(z)=
\sum_{m\ge1}
\frac{B_{2m}}{2m(2m-1)}z^{2m-1}
=
\frac z{12}-\frac{z^3}{360}
+\frac{z^5}{1260}-\cdots.
$$

Define
$$
F(n)=n!
$$
for ordinary nonnegative integers, and define
$$
\boxed{
F(x)=S(x)\exp C(1/x)
}
$$
for positive infinite omnific integers.

At infinite $x$, the argument $1/x$ is infinitesimal, so $C(1/x)$ is a well-defined Hahn-series evaluation. Its divergence when interpreted as a numerical series at a real argument does not obstruct this formal surreal evaluation.

Surreal extensions of Gamma already exist; Costin–Ehrlich explicitly discuss Gamma and log-Gamma in their integration paper. The contribution of the argument here is the **omnific integrality of the factorial values and all the resulting binomial coefficients**. 

### Why the factorial recurrence holds exactly

The Bernoulli-number identities give the formal power-series identity
$$
C\!\left(\frac z{1+z}\right)-C(z)
=
1-\left(\frac1z+\frac12\right)\log(1+z).
\tag{1}
$$

Also,
$$
\log S(x+1)-\log S(x)-\log(x+1)
=
\left(x+\frac12\right)\log(1+1/x)-1.
$$

Substituting $z=1/x$ into (1), these two expressions cancel. Therefore
$$
F(x+1)=(x+1)F(x)
$$
exactly.

The finite and infinite definitions fit together because an omnific integer and its successor are either both finite or both infinite.

### Why the values are omnific

This is the useful structural observation.

Suppose $t$ is a positive infinite omnific integer with leading term
$$
t=c\omega^a(1+\varepsilon),
\qquad c>0,\quad a>0.
$$
Because $t$ has no negative normal-form exponents,
$$
\operatorname{supp}\varepsilon\subseteq[-a,0).
$$

Let
$$
H_a=
\left\{
u\in\mathbf{No}:
|u|\le ma\text{ for some ordinary }m\in\mathbb N
\right\}.
$$
This is the additive subgroup of exponents bounded by finite multiples of $a$.

We will show that the infinitesimal part of $\log F(t)$ has support in $H_a$. Indeed,
$$
\log F(t)
=
\left(t+\frac12\right)\log t-t
+\frac12\log(2\pi)+C(1/t),
$$
and
$$
\log t
=
\log c+\log(\omega^a)+\log(1+\varepsilon).
$$

Two standard facts about surreal exponentiation are crucial: logarithms of normal-form monomials are purely infinite, and exponentiation maps purely infinite surreals onto normal-form monomials. The exponential and logarithm of infinitesimals are evaluated by their formal series. 

Consequently:

- The terms involving $\log(\omega^a)$, $\log c$, and $t$ create no negative exponents outside the formal-series terms.
- Every exponent in
  $$
  \log(1+\varepsilon)
  =
  \sum_{j\ge1}\frac{(-1)^{j-1}}j\varepsilon^j
  $$
  belongs to $H_a$.
- Multiplication by $t+\tfrac12$, whose support lies in $[0,a]$, preserves membership in $H_a$.
- The geometric expansion of $1/t$, and hence $C(1/t)$, also has support in $H_a$.

Write
$$
\log F(t)=P+r+\delta,
$$
where $P$ is purely infinite, $r$ is real, and $\delta$ is infinitesimal. We have
$$
\operatorname{supp}\delta\subseteq H_a,
$$
so
$$
F(t)=e^r\omega^\sigma\exp\delta
$$
for some leading exponent $\sigma$, with
$$
\operatorname{supp}(\exp\delta)\subseteq H_a.
$$

Now Stirling growth gives
$$
F(t)\gg t^m
$$
for every ordinary finite $m$. Here $u\gg v$ means that $u/v$ is positive infinite. Comparing leading exponents yields
$$
\sigma>ma
\qquad\text{for every finite }m.
$$

Every exponent of $F(t)$ therefore belongs to
$$
\sigma+H_a,
$$
and every member of that coset is positive. Thus $F(t)$ is purely infinite and belongs to $\mathbf{Oz}$.

The argument separates two matters cleanly: the small correction terms have exponents bounded by finite multiples of $a$, while the leading exponent of the factorial lies above every such multiple.

### Why all binomial coefficients are omnific

Suppose first that
$$
n,\quad k,\quad \ell=n-k
$$
are all positive infinite omnific integers. Put
$$
B=\frac{F(n)}{F(k)F(\ell)}.
$$

Let $a$ be the leading exponent of $n$. Since $k,\ell\le n$, their leading exponents are at most $a$. The preceding calculation shows that the infinitesimal part of
$$
\log B=\log F(n)-\log F(k)-\log F(\ell)
$$
has support in $H_a$.

It remains to show that $B$ grows faster than every fixed power of $n$. Stirling gives
$$
B\sim
\sqrt{\frac{n}{2\pi k\ell}}\exp(E),
$$
where
$$
E=k\log(n/k)+\ell\log(n/\ell).
$$

Set $y=\min(k,\ell)$. Then $y$ is infinite and $y\le n/2$, so
$$
E\ge y\log(n/y).
$$

There are two cases.

If $y\le\sqrt n$, then
$$
\frac{E}{\log n}\ge\frac y2,
$$
which is infinite.

If $y>\sqrt n$, then
$$
\frac{E}{\log n}
\ge
\frac{\sqrt n\log2}{\log n},
$$
which is again infinite.

Moreover,
$$
\sqrt{\frac{n}{2\pi k\ell}}
\ge
\sqrt{\frac2\pi}\,n^{-1/2},
$$
because $k\ell\le n^2/4$. Hence
$$
B\gg n^M
\qquad\text{for every finite }M.
$$

The same support argument now applies: the leading exponent of $B$ dominates every finite multiple of $a$, while its logarithmic correction has support in $H_a$. Therefore all normal-form exponents of $B$ are positive.

If one lower argument is finite, say $k=m$, the exact recurrence gives
$$
B=\frac{n(n-1)\cdots(n-m+1)}{m!}.
$$
Write $n=n_\infty+n_0$, with $n_\infty$ purely infinite and $n_0\in\mathbb Z$. The constant coefficient of this expression is
$$
\binom{n_0}{m}\in\mathbb Z,
$$
including when $n_0$ is negative, and all other exponents are positive. Thus this case is omnific too.

This proves the theorem.

**This is the result I would prioritize.** It answers the stronger factorial-existence question with all-binomial integrality, and the proof uses a reusable principle about logarithmic support and growth. It does not assert uniqueness of the factorial under the recurrence and Stirling conditions.

---

## 3. The missing binomial regime: a Gaussian approximation with correction

We can also settle the first approximation question in the preprint.

The following calculation works for any positive factorial satisfying the recurrence and
$$
F(x)=S(x)\bigl(1+O(x^{-1})\bigr)
$$
at infinite omnific $x$, so it applies in particular to the construction above.

Let
$$
0<p<1,\qquad q=1-p,\qquad v=npq,
$$
where $p$ may be surreal and $v$ is positive infinite. For an omnific $k$, suppose
$$
z=\frac{k-np}{\sqrt v}
$$
is finite. Define the binomial weight
$$
b(k)=\frac{F(n)}{F(k)F(n-k)}p^kq^{n-k}.
$$

Then
$$
\boxed{
b(k)=
\frac{e^{-z^2/2}}{\sqrt{2\pi v}}
\left[
1+\frac{(q-p)(z^3-3z)}{6\sqrt v}
+O(v^{-1})
\right].
}
\tag{2}
$$

In particular,
$$
b(k)=
\frac{e^{-z^2/2}}{\sqrt{2\pi v}}
\left[1+O(v^{-1/2})\right].
$$

This includes the requested regime
$$
p\text{ infinitesimal},\qquad np\text{ infinite}.
$$

### The key scaling

Put
$$
u=\frac{k-np}{np}
=\frac{zq}{\sqrt v},
\qquad
w=-\frac{k-np}{nq}
=-\frac{zp}{\sqrt v}.
$$
Both are infinitesimal, even when $p$ or $q$ is infinitesimal. Also,
$$
k=np(1+u),\qquad n-k=nq(1+w).
$$

This scaling removes the apparent difficulty at very small $p$.

The factorial errors contribute
$$
1+O\!\left(\frac1n+\frac1k+\frac1{n-k}\right)
=
1+O(v^{-1}).
$$

The Stirling main terms yield
$$
b(k)=
\frac{e^{-nD(k/n\Vert p)}}{\sqrt{2\pi v}}\,
[(1+u)(1+w)]^{-1/2}
\bigl(1+O(v^{-1})\bigr),
$$
where $D$ is the Bernoulli relative entropy.

Using
$$
(1+t)\log(1+t)
=
t+\frac{t^2}{2}-\frac{t^3}{6}+O(t^4),
$$
the linear terms cancel and
$$
nD(k/n\Vert p)
=
\frac{z^2}{2}
-\frac{(q-p)z^3}{6\sqrt v}
+O(v^{-1}).
$$

The remainder remains controlled when $p$ is infinitesimal, because
$$
n\bigl(p|u|^4+q|w|^4\bigr)
=
\frac{z^4(p^3+q^3)}v
=
O(v^{-1}).
$$

Finally,
$$
[(1+u)(1+w)]^{-1/2}
=
1-\frac{(q-p)z}{2\sqrt v}+O(v^{-1}),
$$
which gives (2).

The bounded Taylor inequalities used here are statements in the real exponential field and transfer to the surreal exponential field by van den Dries–Ehrlich’s theorem. This does not require a transfer principle for the omnific integers themselves. 

For example, with
$$
n=\omega,\qquad p=\omega^{-1/2},
$$
the mean is $\omega^{1/2}$, the variance is asymptotic to $\omega^{1/2}$, and the leading relative error in a finite standardized window is of order $\omega^{-1/4}$.

---

## 4. The missing hypergeometric regime: a Poisson approximation with correction

Let $N,r,n$ be positive infinite omnific integers, with
$$
\lambda=\frac{rn}{N}
$$
positive finite. Here $N$ is the population size, $r$ the number of red chips, and $n$ the number of draws.

Put
$$
\eta=\frac1r+\frac1n.
$$
For every ordinary finite $k\ge0$, define
$$
h(k)=
\frac{\binom rk_F\binom{N-r}{n-k}_F}
{\binom Nn_F},
$$
using the factorial-defined binomial coefficients.

Then
$$
\boxed{
h(k)=
e^{-\lambda}\frac{\lambda^k}{k!}
\left[
1+
\left(
k\lambda-\frac{\lambda^2}{2}
-\frac{k(k-1)}2
\right)\eta
+O(\eta^2)
\right].
}
\tag{3}
$$

In particular,
$$
h(k)=
e^{-\lambda}\frac{\lambda^k}{k!}
\left[1+O(r^{-1}+n^{-1})\right].
$$

The statement allows $\lambda$ to be infinitesimal as well as appreciable and finite.

### Proof outline

Since
$$
\frac rN=\frac\lambda n,\qquad
\frac nN=\frac\lambda r,
$$
both sampling fractions are infinitesimal. Thus
$$
A=N-r-n
$$
is positive infinite and comparable to $N$.

Start with
$$
h(0)=\frac{F(N-r)F(N-n)}{F(N)F(A)}.
$$

The factorial errors contribute $O(N^{-1})$, which is already second order because
$$
\frac1N=\frac{\lambda}{rn}=O(\eta^2).
$$

For $g(t)=t\log t-t$, the relevant mixed difference is
$$
g(N-r)+g(N-n)-g(N)-g(N-r-n).
$$
Its expansion is
$$
-\lambda-\frac{\lambda^2}{2}\eta+O(\eta^2).
$$

A useful point is that the remainder must retain its mixed structure. Over the reals, the corresponding double-integral calculation bounds the remainder by
$$
\frac{rn(r+n)^2}{N^2(N-r-n)}
=
\frac{\lambda^3\eta^2}{1-\lambda\eta}.
$$
Transferring that inequality proves the required bound even when $r$ and $n$ have very different sizes.

The square-root Stirling prefactor contributes only $O(N^{-1})$. Therefore
$$
h(0)=
e^{-\lambda}
\left[
1-\frac{\lambda^2}{2}\eta+O(\eta^2)
\right].
$$

For finite $k$, the factorial recurrence gives exactly
$$
\frac{h(k)}{h(0)}
=
\frac{(r)_k(n)_k}
{k!(A+1)(A+2)\cdots(A+k)}.
$$
Expanding these finite products,
$$
\frac{h(k)}{h(0)}
=
\frac{\lambda^k}{k!}
\left[
1+
\left(k\lambda-\frac{k(k-1)}2\right)\eta
+O(\eta^2)
\right].
$$
Multiplication gives (3).

### What these approximation results establish

These are **local asymptotics of factorial-defined weights**. Under the general factorial hypothesis, the displayed $O$-constants are finite at each admissible tuple; stronger uniform statements require attention to the factorial choice.

The formulas do not by themselves construct a normalized probability space. A sampling interpretation still needs a specified collection of outcomes and a compatible rule for adding their probabilities. Omnific binomial integrality is a substantial algebraic step toward that interpretation.

---
