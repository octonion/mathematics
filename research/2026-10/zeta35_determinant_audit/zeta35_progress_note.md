# A higher-derivative determinant for 1, zeta(3), zeta(5)

## Status and scope

This note does **not** prove the rational linear independence of
\(1,\zeta(3),\zeta(5)\). It establishes period isolation, auxiliary-prime
nonvanishing, and an explicit local-minor estimate for a tail determinant. An
exact rational prime-sum certificate gives an arithmetic cost below
\(54.159n^2+o(n^2)\), whereas the inherited real decay is
\(\exp(-31.6n^2)\). These bounds are compatible, not contradictory.

The starting kernel and the analytic estimate are adapted from Li Lai,
*The linear independence of 1, zeta(3), and zeta(4)*, arXiv:2610.06838v1,
Sections 2-6. The other tested family is the aligned modification of the
functional in Aabir Fauzan, *zeta(5) is irrational*, supplied September 17,
2026 PDF. The extensions below are calculations from this conversation,
not assertions made in those source papers.

## 1. A rational matrix pencil

Set
\[
 R_n(t)=\frac{(6n)!^2}{(2n)!^3}
 \frac{\prod_{j=1}^{2n}(t-j)^3}{\prod_{k=0}^{6n}(t+k)^2},\qquad h=3n,
\]
and, for a fixed rational number \(c\), define the convergent tail functional
\[
 \mathcal L_{n,c}(P)=-\frac c2\sum_{m=2n+1}^{\infty}(R_nP)'(m)
 -\frac1{24}\sum_{m=2n+1}^{\infty}(R_nP)'''(m).
\]
Polynomials of degree at most \(6n-2\) suffice for all matrix entries.
Write \(H_k^{(s)}=\sum_{j=1}^k j^{-s}\), and put
\[
 b_k=\binom{6n}{k}^{2}\binom{2n+k}{k}^{3},\qquad
 g_k=5H_k^{(1)}-3H_{2n+k}^{(1)}-2H_{6n-k}^{(1)},
\]
\[
 U_k=-\frac c2H_{2n+k}^{(2)}-\frac14H_{2n+k}^{(4)},\qquad
 V_k(X)=g_kU_k+X-cH_{2n+k}^{(3)}-H_{2n+k}^{(5)}.
\]
Define a rational polynomial-valued functional
\[
 \Lambda_{n,c,X}(P)=\sum_{k=0}^{6n}b_k
 \bigl(U_kP'(-k)+V_k(X)P(-k)\bigr),
\]
and the determinant
\[
 J_n(c,X)=\frac{\det[\Lambda_{n,c,X}(t^{i+j})]_{0\le i,j<h}}
 {\prod_{j=0}^{h-1}j!^2}\in\mathbb Q[X].
\]
Its degree in \(X\) is exactly \(h\): the coefficient matrix of \(X\) is a
positive Gram matrix of monomials on \(6n+1\) distinct real nodes with positive
weights \(b_k\), and hence is nonsingular.

### Exact period identity

For \(\xi_c=\zeta(5)+c\zeta(3)\),
\[
 \Lambda_{n,c,\xi_c}(P)=\mathcal L_{n,c}(P).
\]
Indeed, the proper partial-fraction decomposition is
\[
 R_nP=\sum_{k=0}^{6n}\left(\frac{A_{1,k}}{t+k}
                          +\frac{A_{2,k}}{(t+k)^2}\right),
\quad A_{2,k}=b_kP(-k),\quad A_{1,k}=b_k(P'(-k)+g_kP(-k)).
\]
Since \(\deg(R_nP)\le-4\), one has \(\sum_kA_{1,k}=0\).
Differentiating once and three times and summing from \(2n+1\) gives the
stated identity. The unwanted \(\zeta(2)\) and \(\zeta(4)\) terms multiply
\(\sum_kA_{1,k}\) and vanish.

The tail is necessary to retain this particular cubic-zero kernel: its third
derivative need not vanish at the initial zeros \(1,\ldots,2n\).

## 2. Exact auxiliary-prime nonvanishing

**Proposition.** Suppose \(q\equiv1\pmod9\) is prime, put
\(m=(q-1)/9\), \(n=2m\), and suppose \(c,x\in\mathbb Q\cap\mathbb Z_q\).
Then
\[
                         v_q(J_n(c,x))=-12n.
\]
In particular, for every fixed rational pair \((c,x)\), these determinants
are nonzero along an unbounded subsequence.

**Proof.** Let \(F_\ell\), \(0\le\ell<3m\), be the Lagrange polynomials
at \(0,-1,\ldots,-(3m-1)\), and put
\[
 E_\ell=(1-2F_\ell'(-\ell)(t+\ell))F_\ell^2,\qquad
 H_\ell=(t+\ell)F_\ell^2.
\]
Their values and derivatives at these nodes are the cardinal Hermite data.
All coefficients are \(q\)-integral, and their confluent evaluation map is
unimodular. Use the basis
\[
                       P_\ell=q^3E_\ell,\qquad Q_\ell=q^2H_\ell.
\]
The determinant of this basis change has valuation \(15m\).

For \(k=q+\ell\), \(0\le\ell<3m\), factorial valuations show that
\(b_k\) is a unit. The harmonic sums have exactly one multiple of \(q\),
and
\[
 U_k=-\tfrac14q^{-4}+O(q^{-2}\mathbb Z_q),\qquad
 V_k(x)=-\tfrac32q^{-5}+O(q^{-4}\mathbb Z_q).
\]
Here \(g_k=2q^{-1}+O(\mathbb Z_q)\). Taylor expansion at \(-\ell\) gives
\[
 P_j(-q-\ell)=q^3\delta_{j\ell}+O(q^5),\quad P'_j(-q-\ell)=O(q^4),
\]
\[
 Q_j(-q-\ell)=-q^3\delta_{j\ell}+O(q^4),\quad
 Q'_j(-q-\ell)=q^2\delta_{j\ell}+O(q^3).
\]
For \(k<q\), one has \(v_q(b_kU_k)\ge0\),
\(v_q(b_kV_k(x))\ge-1\). To check the only additional tail case,
\(2n+k\ge q\) forces a carry in \(\binom{2n+k}{k}^3\), and also a
carry in \(\binom{6n}{k}^2\); these contribute five powers of \(q\).
Thus these lower-index terms disappear after dividing the new Gram matrix
by \(q\) and reducing modulo \(q\).

The resulting matrix is block diagonal, with blocks
\[
 \frac{b_{q+\ell}}4
 \begin{pmatrix}-6&5\\5&-4\end{pmatrix}.
\]
Each determinant is \(-b_{q+\ell}^2/16\ne0\). Consequently the Gram matrix
in the new basis has determinant valuation \(6m\). Undoing the basis
change gives \(6m-2(15m)=-24m=-12n\). The factorials in the definition of
\(J_n\) are units because \(3n=6m<q\). This proves the assertion.
Infinitely many suitable primes follow from Dirichlet's theorem. \(\square\)

## 3. Real estimate

Let \(g(z)=\pi\cot(\pi z)\). Closing a vertical contour to the right gives
\[
 \mathcal L_{n,c}(P)=\frac1{2\pi i}
 \int_{2n+1/2-i\infty}^{2n+1/2+i\infty}R_n(z)P(z)K_c(z)\,dz,
\]
where
\[
 K_c(z)=-\frac c2g'(z)-\frac1{24}g'''(z)
 =\left(\frac{c\pi^2}{2}-\frac{\pi^4}{6}\right)\csc^2(\pi z)
  +\frac{\pi^4}{4}\csc^4(\pi z).
\]
On the indicated line, \(|K_c(z)|\le C_c e^{-2\pi|\operatorname{Im}z|}\).
The constant depends on fixed \(c\), not on \(n\).

The kernel \(R_n\), matrix dimension, and factorial normalization are
unchanged from Lai's contour estimate. His bound on \(R_n\) and the same
Heine integral therefore give
\[
 |J_n(c,\xi_c)|\le \exp(-31.6n^2)
\]
for all sufficiently large \(n\), with the threshold allowed to depend on
\(c\). More explicitly the available limiting decay constant is
\[
 9\log(2c_2/\pi)-3c_1=31.614437\ldots,
\quad c_1=G(4/5)-(4/5)G'(4/5),\quad c_2=2\pi-G'(4/5),
\]
with the function \(G\) defined in Lai, Equation (6.3). Changing the fixed
kernel prefactor affects only terms of order \(n\), not \(n^2\).

## 4. Local-minor bound

Fix a prime \(p\ge5\) with \(p^2>8n\), and regard \(c,X\) as locally
integral parameters (the same argument holds coefficientwise for
indeterminates). For an active residue \(0\le\rho\le\min(p-1,6n)\), set
\[
 \ell_\rho=\left\lfloor\frac{6n-\rho}{p}\right\rfloor,
\]
\[
 s_\rho=2\left\lfloor\frac{6n}{p}\right\rfloor
 -2\ell_\rho+3\left\lfloor\frac{2n+\rho}{p}\right\rfloor
 -3\left\lfloor\frac{2n}{p}\right\rfloor,
\]
\[
 \eta_\rho=\mathbf1_{2n+\rho<p},\qquad
 \epsilon_\rho=\mathbf1_{2n+\rho<p}\mathbf1_{6n-\rho<p}.
\]
Every \(r\)-minor of the residue-class pairing has valuation at least
\[
 F_\rho(r)=r^2+(s_\rho-6)r
 +4\eta_\rho(r-2\ell_\rho)_+
 +\epsilon_\rho\mathbf1_{r=1},
\qquad 0\le r\le2\ell_\rho+2.
\]
Larger minors vanish.

**Proof.** Shift to monomials in \(t+\rho\). Each pole
\(k=\rho+jp\), \(j\ge1\), contributes a pairing of rank at most two,
whose \((a,b)\)-entry has valuation at least
\(a+b+s_\rho-5\). The aggregate of these poles has rank at most
\(2\ell_\rho\). At \(j=0\), the same bound holds in general. If
\(2n+\rho<p\), both tail harmonic sums in \(U_\rho\) are integral and
\(V_\rho\) loses at most one power; the entry bound improves by four.
If also \(6n-\rho<p\), the whole base-pole pairing is integral after
removing \(b_\rho\), giving the stated extra improvement for a 1-minor.

Expand minors by choosing columns from the base and remaining parts.
At least \((r-2\ell_\rho)_+\) columns must come from the base part.
Distinct row and column indices contribute at least \(r(r-1)\), yielding
the displayed formula. A unitriangular change of basis and Cauchy--Binet
transfer the bounds back to the monomial basis. \(\square\)

Expanding the full determinant across residue classes now gives
\[
 v_p(J_n)\ge
 \min_{\substack{\sum r_\rho=3n\\0\le r_\rho\le2\ell_\rho+2}}
       \sum_\rho F_\rho(r_\rho)
 -2\sum_{j=0}^{3n-1}\left\lfloor\frac jp\right\rfloor.
\]
This is a bound on all coefficients, not just on the leading coefficient.

At all primes the binomial basis gives the coarse estimate
\[
 v_p(J_n(c,x))\ge-15n\lfloor\log_p(8n)\rfloor-O_{c,x}(n).
\]
The parameter-dependent term is supported on a fixed finite set of primes.
All other primes greater than \(8n\) are integral.

## 5. Exact prime-sum certificate

For \(x=p/n\), the numbers of residue classes of each type are affine
functions of \(x\), up to bounded errors on a fixed compact interval.
The increments \(F_\rho(r)-F_\rho(r-1)\) are nondecreasing integers.
The continuous allocation minimum is consequently obtained by filling
these increments in increasing order. It is a relaxation of the integer
allocation problem, and thus gives a valid lower bound.

On \([1/100,8]\), the complete integrated lower bound is calculated by
`tail_certificate.py`. The first breakpoints are the numbers
\(6/j,2/j,8/j,3/j\) in this interval. Additional breakpoints occur where
a cumulative supply of increments reaches total dimension 3; these too
are rational. The program integrates the resulting affine functions on
1,202 rational intervals, using no floating-point quadrature.

Primes below \(n/100\) contribute at most \((15/100)n^2+o(n^2)\) to the
coarse denominator cost; primes below \(\sqrt{8n}\) contribute only
\(o(n^2)\). The prime number theorem then gives the exact certified upper
cost
\[
 C_{1/100}=54.158067240873\ldots<54.159.
\]
The exact rational value and every affine piece are stored in
`tail_arithmetic_certificate.json`.
Thus, for every fixed rational \(c,x\), along nonzero determinants,
\[
 \liminf_{n\to\infty}n^{-2}\log|J_n(c,x)|\ge-C_{1/100}.
\]
Equivalently, a coefficientwise rational normalization has logarithmic
cost at most \(C_{1/100}n^2+o(n^2)\), with fixed rational parameter
specializations costing only \(O_{c,x}(n)\) further.

A useful check on the new prime range is \(6n<p\le8n\). Bad poles are
\(p-2n\le k\le6n\). There the binomial factor contributes three powers
of \(p\), while the highest harmonic order is five; the value coefficient
has depth two. The local bound is
\[
                     v_p(J_n)\ge-2(8n-p+1).
\]
The first-layer rank is exactly \(8n-p+1\), since the corresponding nodes
are distinct and their scaled value coefficients are units. Exact
coefficientwise checks in `tail_exact.py` attain this determinant bound
at the displayed small examples. First-layer rank alone is not asserted
to prove sharpness at every scale.

## 6. What is missing for linear independence

If \(\xi_c\) were rational, the determinants would be rational and
nonzero along the auxiliary-prime subsequence. The bounds available here
are
\[
 \exp(-(54.159+o(1))n^2)\le |J_n(c,\xi_c)|
 \le\exp(-31.6n^2),
\]
which are compatible. No contradiction follows.

A sufficient stronger theorem would be a normalization of these same
nonzero pairings with logarithmic cost strictly below \(31.6n^2\) for
each fixed rational \(c\), or a sufficiently stronger real estimate.
The present local calculation does not supply that theorem.

## 7. Certified finite primitive values

An explicit normalizer may be wasteful, so it is also useful to compute
the actual primitive polynomial at finite scales. For a nonsingular
coefficient matrix \(C\), the primitive normalization of
\(\det(A+XC)\) is the primitive normalization of the characteristic
polynomial of \(-C^{-1}A\). This eliminates all common rational content,
not just the factors predicted by a valuation estimate.

Let \(P\) have positive leading coefficient, and put
\(\xi=\zeta(5)+\zeta(3)\). Exact rational coefficient calculations and
outward-rounded integer evaluation certify:

| Family | Parameters | Degree | Certified absolute value |
|---|---|---:|---|
| Aligned Fauzan, numerator power 6 | K=40, N=3 | 37 | 10^45 < abs(P(xi)) < 10^46 |
| Aligned Fauzan, numerator power 4 | K=40, N=3 | 37 | 10^21 < abs(P(xi)) < 10^22 |
| Higher-derivative tail | n=4 | 12 | 10^146 < abs(P(xi)) < 10^147 |

The signs are negative in these positive-leading-coefficient conventions;
only the absolute values matter. The program `certify_values.py` obtains
zeta intervals using Euler--Maclaurin with N=4000, m=1000 and 3,000 decimal
places of integer outward rounding. The remainder after terms through
B_(2m-2) is bounded by
\[
 \frac{|B_{2m}|(s)_{2m-1}}{(2m)!N^{s+2m-1}}.
\]
Horner evaluation propagates interval bounds by integer arithmetic. These
are finite exact certificates, not floating-point observations. They do
not establish asymptotic growth or rule out a different family.

## Conclusion

The sources and calculations do not supply the requested linear
independence proof. The concrete additions are an exact nonvanishing
valuation, a proved local-minor formula with a reproducible prime-sum
certificate, and finite tests of the actual primitive normalization.
The separate script `audit_local_bounds.py` checks 47 exact coefficientwise
valuations against the local-minor bound; all tested inequalities hold. These
checks supplement, rather than replace, the proof of the local-minor lemma.
No inference from individual irrationality to joint linear independence
is made.
