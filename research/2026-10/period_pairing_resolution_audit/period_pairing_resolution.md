# Global estimates for separate-pole period pairings, and a filtered nilpotent extension

Working mathematical note, 10 October 2026. The arguments below supply a complete (non-optimal) global arithmetic estimate and a matching mixed-contour estimate for one nonvanishing regime of the previously defined separate-pole family. They do not prove the Q-linear independence of 1, zeta(3), and pi^3. The nilpotent results are local algebraic/analytic statements, not the stronger global separated-weight interpolation theorem sought in the conceptual branch. No historical priority is asserted.

## 1. Construction and normalization

Fix rho in Q. Put u=(1+rho)/2, v=(1-rho)/2, and

\[
\theta_\rho=28\zeta(3)+\rho\pi^3=u\zeta(3,1/4)+v\zeta(3,3/4).
\]

Take an integer B>=2 and, throughout this note, set

\[
h=B-1,\qquad A=3B-2=h+2B-1.
\]

Use shared poles C={0,...,h-1}, row-private poles U={h,...,h+B-1}, and column-private poles V={h+B,...,h+2B-1}. Set

\[
q_a(t)=\prod_{j=0}^{B-1}(t-j-a),\quad
c_k^{(a)}=\frac{\prod_{j\in U}(j-k)}{q_a(-k)},\quad
d_k^{(a)}=\frac{\prod_{j\in V}(j-k)}{q_a(-k)}.
\]

The functions are

\[
f_k^{(a)}(t)=\frac{c_k^{(a)}q_a(t)}{(t+k)\prod_{j\in U}(t+j)},\qquad
g_k^{(a)}(t)=\frac{d_k^{(a)}q_a(t)}{(t+k)\prod_{j\in V}(t+j)}.
\]

Their residue matrices F_a,G_a on all poles 0,...,A satisfy F_a^T G_a=I_h. The ambient rational matrix is

\[
(A_a)_{kk}=-H_k^{(3)}(a),\qquad
(A_a)_{kl}=\frac{H_l^{(2)}(a)-H_k^{(2)}(a)}{2(l-k)}\quad(k\ne l),
\quad H_k^{(s)}(a)=\sum_{j=0}^{k-1}(j+a)^{-s}.
\]

Define

\[
T_a=F_a^T A_aG_a,\qquad
J_B(\rho,X)=\det(XI_h+uT_{1/4}+vT_{3/4}).
\tag{1.1}
\]

This is a monic rational polynomial of degree h. Partial fractions give the exact period interpretation

\[
\mathcal B_a(f,g)=-\tfrac12\sum_{m\ge0}(fg)'(m+a),\qquad
[\mathcal B_a(f_k^{(a)},g_l^{(a)})]_{k,l}=\zeta(3,a)I_h+T_a.
\]

The weight-two Hurwitz coefficient vanishes because each product is O(t^-2), so its simple-pole coefficients sum to zero. The only double pole is the shared pole when k=l, with coefficient one. The first B sampling points are double zeros of the product, so moving the contour past them creates no omitted terms.

This construction is from the supplied `pi3_new_directions.md`, Sections 3--5. That note proved nonvanishing in this regime but explicitly left the global estimates open. We use its construction, not the constants of a different earlier family.

## 2. The global arithmetic theorem

There are explicit positive integers M_{B,rho} with

\[
M_{B,\rho}J_B(\rho,X)\in\mathbb Z[X],\qquad
\limsup_{B\to\infty}B^{-2}\log M_{B,\rho}\le C,
\tag{2.1}
\]

where the exact rational number C produced by the accompanying script satisfies

\[
31.93066066879229<C<31.93066066879230<31.931.
\tag{2.2}
\]

This is the cost of an explicit normalization, not the optimal primitive normalization.

### 2.1 Column denominators of the residue matrices

For a=1/4,3/4 put

\[
b_a(k)=\frac{(k+a)_B}{B!}.
\]

These numbers have denominators that are powers of 2. Let D_k be the least common multiple of their positive numerators in lowest terms. D_k is odd.

For a private pole j=h+r in U, its residue in the k-th row function is, up to sign,

\[
\binom{h+r-k-1}{r}\binom{h+B-k-1}{B-1-r}\frac{b_a(j)}{b_a(k)}.
\tag{2.3}
\]

The corresponding expression for V is obtained by shifting h to h+B. In particular, multiplying column k of either residue matrix by D_k makes it integral at every odd prime. All residue matrices are already 2-integral: the binomial prefactors are integers, and the 2-adic valuations of b_a(j) and b_a(k) agree.

Write Delta=diag(D_k). For odd p, Delta times the compressed pencil on both sides therefore permits integral Cauchy--Binet estimates on the ambient matrix.

### 2.2 The inner range

For every odd p, the ambient entries have valuation at least

\[
-3\lfloor\log_p(4A)\rfloor.
\]

Indeed the cubic harmonics lose at most three powers per prime-power level. The off-diagonal expression loses at most two powers from a quadratic harmonic and one from a pole difference. Consequently, for p<=A,

\[
v_p^{\mathrm G}J_B(\rho,X)\ge
-3h\lfloor\log_p(4A)\rfloor-2\sum_{k=0}^{h-1}v_p(D_k)-h v_p(d_\rho),
\tag{2.4}
\]

where d_rho is the least common multiple of the denominators of u,v, and v_p^G means minimum coefficient valuation.

At p=2, diagonal ambient entries have valuation at least 6, and off-diagonal entries have valuation at least 3-floor(log_2 A). Therefore

\[
v_2^{\mathrm G}J_B\ge-h\max(0,\lfloor\log_2 A\rfloor-3)-h v_2(d_\rho).
\tag{2.5}
\]

There is no quadratic-scale conductor-prime cost in this residue normalization.

### 2.3 The refined outer range

Now assume p>A and the fixed coefficients are p-integral. Let

\[
r=p\bmod4\in\{1,3\},\qquad s=(p-r)/4.
\]

The first nonintegral harmonic is in channel a=r/4 and occurs at nodes strictly larger than s. Define E_p as follows:

\[
E_p=\begin{cases}
3h,&s<h,\\
3h-2\ell+\min(h,2\ell),&h\le s\le h+B-1,
\quad\ell=\max(0,\min(h,s-B+1)),\\
2\min(h,(A-s)_+),&s>h+B-1.
\end{cases}
\tag{2.6}
\]

Then

\[
v_p^{\mathrm G}J_B(\rho,X)\ge-E_p.
\tag{2.7}
\]

Here are the details needed to account for both denominator layers and both channels.

* If s<h, exactly s+1 shared-pole normalizations contain p. Scale these rows and columns by p. All private nodes lie on the bad side of the harmonic cut. In the scaled pencil, the good--good and good--bad blocks have entry valuations at least -1. The bad--bad block has valuations at least -3. The possible second harmonic cut, at an odd multiple 3p in the other channel, affects only private column nodes and does not worsen those bounds. Assign weight -1/2 to a good shared index and -3/2 to a bad shared index. Undoing the row and column scaling gives total cost 3h.

* If h<=s<=h+B-1, the cut lies in U. There are ell shared normalizations that are units, and h-ell divisible by p. After scaling the latter, the residues on good private row nodes are divisible by p, because q_a(-j) vanishes there modulo p. The scaled pencil has valuation at least -2 in every entry and at least -1 in the block whose two indices belong to the h-ell scaled indices. In a determinant term, at most min(h,2ell) entries can touch the complementary ell indices. Thus its cost is at most h+min(h,2ell). Undoing scaling contributes 2(h-ell), giving (2.6). A second-cut contribution in the other channel can occur in this case only at the endpoint s=h, p=4B-3. Then every shared index is scaled by p, that other channel has integral residue normalizations, and its off-diagonal p^-2 terms become integral; its private diagonal p^-3 terms vanish because the private supports are disjoint. Thus it does not worsen the bounds.

* If s>h+B-1, all row residues are on the good side, the normalizations are units, and the only nonintegral contribution is p^-2 times a matrix of rank at most A-s. This gives the last line of (2.6), and is the outer-band estimate in the previous note.

All statements are coefficientwise in X. Possible primes dividing fixed parameters are absorbed by d_rho^h.

The accompanying exact tests check (2.4)--(2.7) against the characteristic polynomial of the rational pencil in 910 cases. Among the 102 nontrivial outer-prime cases with rho=2, 101 attain (2.7) exactly. This does not prove asymptotic optimality; it only records these finite checks.

### 2.4 Definition of a finite normalizer

Take d_rho^h, multiply it by the power of 2 in (2.5), by

\[
\prod_{\substack{p\le A\\p\text{ odd}}}
p^{3h\lfloor\log_p(4A)\rfloor+2\sum_k v_p(D_k)},
\]

and by

\[
\prod_{\substack{A<p\le4A\\p\text{ prime}}}p^{E_p}.
\]

This defines M_{B,rho}. No primes larger than 4A appear, apart from fixed parameter denominators. The preceding estimates prove (2.1)'s integrality assertion at every prime.

### 2.5 Exact prime summation

Primes below sqrt(4A) cost o(B^2), including the column denominators: at every prime each b_a(k) gains at most one power at each prime-power level. The fixed parameter cost and the prime 2 also cost o(B^2).

For a large prime write t=p/B and x=k/B. Define, away from irrelevant boundary points,

\[
N_r(x,t)=\#\{q>0:q\equiv r\pmod4,\ 4x/t<q<4(x+1)/t\},\quad r=1,3,
\]

\[
\tau(x,t)=\max(N_1(x,t),N_3(x,t))-\lfloor1/t\rfloor\in\{0,1\}.
\tag{2.8}
\]

The two congruence classes of p merely exchange N_1 and N_3. Thus no prime-distribution theorem in progressions is needed for this sum. Ordinary prime summation gives the inner cost

\[
9+2\int_0^3\!\int_0^1\tau(x,t)\,dx\,dt.
\tag{2.9}
\]

The limiting outer cost from (2.6) is

\[
e(t)=\begin{cases}3,&3<t<6,\\6-t/2,&6<t<12,\\0,&t>12,\end{cases}
\qquad\int_3^{12}e(t)\,dt=18.
\tag{2.10}
\]

Consequently an admissible limiting normalization cost is

\[
27+2\int_0^3\!\int_0^1\tau(x,t)\,dx\,dt.
\tag{2.11}
\]

For a finite exact certificate set epsilon=1/100, bound the omitted integral on (0,epsilon) by epsilon, and evaluate the rest exactly. The breakpoints are epsilon,3 and the numbers

\[
2/j,\quad4/q,\quad8/q\qquad(j\ge1,\ q\ge1\text{ odd})
\]

within the interval. On each interval the x-integral in (2.11) is affine in t. These are all possible breakpoints: they account for changes of floor(1/t), endpoints reaching x=0 or 1, and intersections of endpoints qt/4 and q't/4-1. The script `prime_sum.py` evaluates 798 rational intervals and obtains the C in (2.2). All coefficients and integrals are retained in `prime_sum_certificate.json`.

## 3. A mixed-contour theorem in the same normalization

For every fixed real rho,

\[
\limsup_{B\to\infty}B^{-2}\log|J_B(\rho,\theta_\rho)|\le U,
\tag{3.1}
\]

with log(0)=-infinity, where

\[
j_0=2\log2-1,
\]

\[
U=\frac92\log3-13\log2-\frac32-j_0+
\frac{j_0^2}{8\log2}
=-5.926541939001592949\ldots.
\tag{3.2}
\]

Rational series enclosures, not floating-point maximization, certify -5.9266<U<-5.9265.

### 3.1 Exact mixed integral and common Cauchy kernel

On the vertical line z=B+iy,

\[
\mathcal B_a(f,g)=\frac1{2\pi i}\int_{B-i\infty}^{B+i\infty}
 f(z)g(z)\frac{\pi^2}{2\sin^2\pi(z-a)}\,dz.
\tag{3.3}
\]

The double zeros justify omitting the first B terms; the usual clockwise closure gives the sign -1/2 in the defining sum. For a=1/4 and 3/4 the absolute value of the contour kernel is the same:

\[
\left|\frac{\pi^2}{2\sin^2\pi(B+iy-a)}\right|
=\frac{\pi^2}{\cosh(2\pi y)}\le2\pi^2e^{-2\pi|y|}.
\]

Let

\[
r_k=\frac{q_{1/4}(-k)}{q_{3/4}(-k)}\in(0,1),\qquad
s(z)=\frac{q_{3/4}(z)}{q_{1/4}(z)}.
\]

Then f_k^{(3/4)}=r_k s(z)f_k^{(1/4)}, and the same identity holds for g. On the line Re(z)=B, |s(z)|<=1, factor by factor.

Apply Andreief's identity on the disjoint union of the two contour copies, with coefficients u,v in the measure. For a choice of labels epsilon_j in {0,1}, both evaluation determinants contain the same matrix

\[
H_{kj}=\frac{r_k^{\epsilon_j}}{z_j+k}.
\tag{3.4}
\]

The remaining row factors are c_k^{(1/4)},d_k^{(1/4)}, and the remaining column factors are bounded by the common q_{1/4} and private denominators. Thus there is no unjustified common-sheet Vandermonde.

Expand (3.4) along the columns of each label. Each term is a product of two Cauchy determinants, with row subsets partitioning C. Factors r_k are bounded by one. There are at most 2^h terms, whose square costs exp(O(h)). Label choices and fixed u,v likewise cost only exp(O(h)).

### 3.2 The one-variable external field

The column weight, excluding its Cauchy denominators, is at most

\[
\exp\{B W(y/B)+O(\log B)\},
\]

uniformly in y, where

\[
W(t)=\int_0^1\log(s^2+t^2)\,ds
-\frac12\int_2^4\log(s^2+t^2)\,ds-2\pi|t|.
\tag{3.5}
\]

The Riemann-sum errors are uniform: use the bound 2/s for the logarithmic derivative, and treat the first numerator cell directly. The fixed quarter shifts and the O(1) changes of endpoints give O(log B). The denominators are bounded away from zero on their scaled intervals.

For t>0,

\[
W'(t)=2\arctan(1/t)-\arctan(4/t)+\arctan(2/t)-2\pi\le-\pi.
\]

Since W(0)=-6 log2,

\[
W(t)\le-6\log2-\pi|t|.
\tag{3.6}
\]

The total product of row normalizations contributes

\[
\log\left|\prod_{k<h}c_k^{(1/4)}d_k^{(1/4)}\right|
=\left(\frac92\log3-6\log2\right)B^2+O(B\log B).
\tag{3.7}
\]

This follows by integrating the logarithms of the consecutive factors. For example, with F(x)=x^2 log(x)/2-3x^2/4 and F(0)=0, the scaled double integral is F(3)-3F(2)+3F(1), which equals the displayed constant.

### 3.3 Row repulsion for a partition of the shared grid

Suppose the two row subsets have sizes n_0,n_1, and write n_0/B=1/2+delta+o(1), n_1/B=1/2-delta+o(1). Uniformly over their choice,

\[
2\sum_{a=0}^1\sum_{i<j\in I_a}\log\frac{j-i}{B}
\le\left(-\frac34-4\log2\,\delta^2\right)B^2+O(B\log B).
\tag{3.8}
\]

Here is a proof that does not assume the subsets are equidistributed. Replace each grid point i/B by density one on its cell [i/B,(i+1)/B]. The total measure is Lebesgue measure on [0,h/B]. Off-diagonal energy differs from the discrete expression by O(B), before division by B^2; the cell self-energies cost O(B log B). The error is uniform because the pair error at distance d>=2 is O(d^-2).

At the limiting interval [0,1], write the two measures as lambda/2+mu and lambda/2-mu, where lambda is Lebesgue measure and mu has mass delta. Then

\[
I(\sigma_0)+I(\sigma_1)=\tfrac12 I(\lambda)+2I(\mu).
\]

I(lambda)=-3/2. Subtract delta times the equilibrium arcsine probability measure on [0,1]; its potential is the constant -log4 on that interval. The remaining signed measure has mass zero and nonpositive logarithmic energy. Therefore I(mu)<=-log4 delta^2. This proves (3.8), with the h/B endpoint change absorbed in the error.

### 3.4 The imaginary-variable integrals and the denominator improvement

For each label group the Cauchy determinant formula gives an imaginary Vandermonde. Use

\[
e^{-\pi|y|}\le\operatorname{sech}(\pi y),\qquad
\frac1{n!}\int_{\mathbb R^n}V(y)^2\prod_j\operatorname{sech}(\pi y_j)\,dy
=\prod_{j=0}^{n-1}\frac{j!^2}{4^j}.
\tag{3.9}
\]

The integral evaluation follows from the standard hyperbolic-secant orthogonal polynomials, equivalently the evaluation used in the supplied Lai paper, Section 6. Combining its factorials with the B powers in the Cauchy formula gives the group contribution

\[
f(m)=m^2(\log(m/2)-3/2),\quad m=n/B,
\]

at the B^2 scale. All factorial errors are O(B log B), uniformly over n<=h.

For H(delta)=f(1/2+delta)+f(1/2-delta),

\[
H''(\delta)=2\log\frac{1/4-\delta^2}{4}\le-8\log2,
\]

so

\[
H(\delta)\le-\log2-3/4-4\log2\,\delta^2.
\tag{3.10}
\]

Retain the additional Cauchy denominator factor |B+i+iy|>=B+i, rather than only B. Since log(1+x)>=0, its contribution is at most

\[
-(1-2|\delta|)\int_0^1\log(1+x)\,dx
=-j_0+2j_0|\delta|.
\tag{3.11}
\]

Combining (3.6)--(3.11) leaves the scalar optimization

\[
-8\log2\,\delta^2+2j_0|\delta|\le\frac{j_0^2}{8\log2}.
\]

This proves (3.1)--(3.2). No sign or positivity condition on u,v was used; their absolute values affect only O_rho(B).

## 4. What the matched estimates do and do not prove

The two constants refer to the same monic J_B, with h=B-1, A=3B-2, and scale B^2. Their sum is

\[
C+U=26.0041187297907\ldots>0.
\]

The supplied separate-pole note proves that, under a fixed rational specialization X=x, J_B(rho,x) is nonzero along unbounded auxiliary-prime sequences. Specifically p=8B-1 for rho!=1 and p=8B-3 for rho=1 give v_p J_B=-2h, after excluding finitely many fixed parameter primes.

Under theta_rho=a/b in Q, the new bounds thus give compatible estimates

\[
\exp(-(C+o(1))B^2)\le |J_B(\rho,a/b)|
\le\exp((U+o(1))B^2)
\]

along the nonzero subsequence. The factor b^h is lower order. There is no contradiction.

The arithmetic estimate is not optimal, and the contour bound is not asserted to be the exact asymptotic energy. No impossibility theorem follows. However, keeping the present outer-prime cost 18 while removing all of the current inner cost would still not make this certificate successful against U. Thus a useful next improvement must affect the outer arithmetic, the real estimate, or the approximation space, not solely small-prime bookkeeping.

In A^2 units the constants are C/9=3.547851185421366... and U/9=-0.658504659889066.... Constants from earlier constructions must not be inserted into this comparison.

## 5. The nilpotent branch: an exact commuting local frame

The standard weight-three polylogarithm system is

\[
D=z\partial_z+\frac{z}{1-z}\partial_{L_1}
+L_1\partial_{L_2}+L_2\partial_{L_3}.
\]

Fix a local branch sigma=log(z/z_0), z_0!=0,1. Then D sigma=1. Set

\[
E_1=\partial_{L_1}+\sigma\partial_{L_2}+\frac{\sigma^2}{2}\partial_{L_3},\quad
E_2=\partial_{L_2}+\sigma\partial_{L_3},\quad E_3=\partial_{L_3}.
\tag{5.1}
\]

Direct differentiation proves

\[
[D,E_i]=0,\qquad[E_i,E_j]=0.
\tag{5.2}
\]

D,E_1,E_2,E_3 form an analytic frame on the original four-dimensional local chart: D has nonzero z-component and the E_i are a triangular basis in the fiber directions. This is a local statement on the logarithmic cover, not an assertion that the coefficients are rational functions on the original algebraic variety.

Equivalently, use the polynomial shear over the logarithmic-coordinate extension

\[
U_1=L_1,\quad U_2=L_2-\sigma L_1,\quad
U_3=L_3-\sigma L_2+\frac{\sigma^2}{2}L_1.
\tag{5.3}
\]

Its inverse is

\[
L_1=U_1,\quad L_2=U_2+\sigma U_1,\quad
L_3=U_3+\sigma U_2+\frac{\sigma^2}{2}U_1.
\]

Its Jacobian in the fiber variables is one. E_i are the coordinate derivatives with respect to U_i. Moreover

\[
DU_1=\frac z{1-z},\quad DU_2=-\sigma\frac z{1-z},\quad
DU_3=\frac{\sigma^2}{2}\frac z{1-z}.
\]

This supplies the commuting-frame ingredient of a local multiplicity comparison. It does not, on its own, supply global algebraic jet generation or arithmetic rationality after period specialization.

## 6. The necessary filtration correction

The transverse homogeneous flow is

\[
(u_1,u_2,u_3)\longmapsto
(u_1,u_2+\sigma u_1,u_3+\sigma u_2+\sigma^2u_1/2).
\tag{6.1}
\]

Give sigma (or its initial local parameter) jet weight v_0, and u_i jet weights v_i. The ideal of monomials of weight at least H is preserved by (6.1) and its inverse, for every H, if and only if

\[
v_2\le v_1+v_0,\qquad
v_3\le v_2+v_0,\qquad v_3\le v_1+2v_0.
\tag{6.2}
\]

Sufficiency follows term by term. Necessity follows by applying the change to u_2 or u_3 and choosing H between the lower appearing weight and the weight of the original monomial. The last inequality follows from the first two, but it records the quadratic term explicitly.

For example, weights (v_0,v_1,v_2,v_3)=(1,2,10,30) and cutoff H=6 discard u_2 but retain sigma u_1. Thus the shear is not even well-defined on that proposed jet quotient.

When (6.2) holds, the induced finite jet map is triangular in horizontal degree, with determinant one. Replacing sigma by log(1+T) does not change the inequalities, because the leading term is T and later powers have larger weight.

For polynomial *degree* filtrations on the algebraic logarithmic-coordinate extension, preservation of the shear has the opposite inequalities: w_2>=w_1+w_sigma and w_3>=w_2+w_sigma. A compatible equality choice is (w_1,w_2,w_3)=(W,W+omega,W+2omega), w_sigma=omega, and matching jet costs. Equal internal jet weights also satisfy (6.2).

Accordingly, the correct candidate is block-separated interpolation: weights may be separated between whole nilpotent chains, while the weights within a chain must respect its shear. The successive arbitrary coordinate separations of the supplied pi theorem cannot be copied unchanged.

## 7. Explicit local series and their arithmetic

Use T=z/z_0-1, let ell(T)=log(1+T), lambda=z_0/(1-z_0), and set

\[
\Phi_1(T)=-\log(1-\lambda T),\quad
\Phi_2(T)=\int_0^T\frac{\Phi_1(s)}{1+s}\,ds,\quad
\Phi_3(T)=\int_0^T\frac{\Phi_2(s)}{1+s}\,ds.
\]

The flow from fiber center (c_1,c_2,c_3) with transverse displacement u is exactly

\[
L_1=c_1+u_1+\Phi_1,
\]
\[
L_2=c_2+u_2+(c_1+u_1)\ell+\Phi_2,
\]
\[
L_3=c_3+u_3+(c_2+u_2)\ell+(c_1+u_1)\ell^2/2+\Phi_3.
\tag{7.1}
\]

These equations follow by differentiating with respect to T. If a_{r,n}=[T^n]Phi_r, then

\[
a_{1,n}=\lambda^n/n,\qquad
a_{r,n}=\frac1n\sum_{k=1}^{n-1}(-1)^{n-1-k}a_{r-1,k}\quad(r=2,3).
\tag{7.2}
\]

For d_N=lcm(1,...,N), these recurrences imply

\[
d_N^r[T^n]\Phi_r\in\mathbb Z[\lambda]\quad(n\le N).
\tag{7.3}
\]

At z_0=i or -i, this gives the concrete Gaussian-integrality assertion

\[
d_N^r(1-z_0)^N[T^n]\Phi_r\in\mathbb Z[i].
\tag{7.4}
\]

A sufficient bound for substituting (7.1) into a polynomial of ordinary degree H with Gaussian-integer coefficients is that every coefficient through horizontal order N becomes Gaussian-integral, as a polynomial in the formal centers and transverse variables, after multiplication by

\[
d_N^{3H}(1-z_0)^N.
\tag{7.5}
\]

The exponent of (1-z_0) is N rather than HN: degrees of lambda in a product contributing to T^n sum to at most n. The statement keeps c_1,c_2,c_3 formal. It does not assert that these periods become algebraic under a relation involving only weight three.

For analytic control, on |T|<=r<min(1,|lambda|^-1), put L=-log(1-r), A_0=-log(1-|lambda|r). Along straight radial paths,

\[
|\ell|\le L,\quad|\Phi_1|\le A_0,\quad
|\Phi_2|\le A_0 L,\quad|\Phi_3|\le A_0 L^2/2.
\tag{7.6}
\]

At z_0=+/-i, |lambda|=1/sqrt2, so any fixed r<1 works for both local charts. These are disk estimates, not entire-function estimates at arbitrarily separated logarithmic return points.

## 8. A residue obstruction and the remaining global theorem

There is no nonconstant algebraic curve tangent to D on the open set z!=0,1. Indeed tangency would give

\[
dL_1=\frac{dz}{1-z}.
\]

On a smooth projective model of the curve, a point over z=1 gives residue -e on the right, where e>0 is the ramification index. An exact differential of a meromorphic function has residue zero. If z were constant, tangency would instead contradict Dz=z!=0. This is a usable algebraic obstruction for a future zero-estimate argument, but it does not classify higher-dimensional obstructions or prove the needed curve-contact bound with optimal weights.

An elementary interpolation baseline is available: at K distinct nonsingular centers, arbitrary ordinary jets through order N in the local flow coordinates can be prescribed by a polynomial of ordinary degree at most K(N+1)-1. To see this, choose a linear form separating the centers. For center j multiply by the product of the other center factors, each to power N+1, and multiply that product by the Taylor polynomial through degree N of the desired local jet divided by the product. Summing over centers gives the result. The degree threshold is independent of their locations, although the coefficients depend on them.

This elementary bound is much weaker than the full-simplex, near-volume interpolation theorem used in the pi source. The substantial remaining objective is a block-separated theorem with comparable volume efficiency, compatible arithmetic, and controlled analytic continuation. Three conditions must be proved together:

1. Surjectivity of the required weighted jet map under thresholds independent of center locations.
2. A coefficient/denominator budget retaining the lower-weight periods until a valid rational projection.
3. A common analytic expansion with enough repeated-degree collision saving after monodromy and regularization.

The proved shear and jet bounds make these conditions explicit; they do not justify assuming them.

## 9. Sources and audit scope

The source of the separate-pole construction and its auxiliary-prime nonvanishing is the supplied working file `pi3_new_directions.md`. The supplied Li Lai paper `2610.06838v1.pdf`, Section 6, provides the hyperbolic-secant determinant evaluation used in (3.9). The logarithmic comparison source is OpenAI, *The irrationality exponent of pi is 2*, build source under:

https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build

In particular its `sections/interpolation.tex` requires successively chosen weights before centers, a commuting analytic frame for its local lemma, and a separate global geometric argument. Those hypotheses have not been silently transferred to the polylogarithmic system.

For classical background on the differential system and monodromy, see Richard Hain, *Classical Polylogarithms*, arXiv:alg-geom/9202022v2, and NIST DLMF Section 25.12. The elementary local derivations in Sections 5--8 are written out above; the references are not being cited as proving our sought Diophantine conclusion.

The archive `period_pairing_resolution_audit.zip` contains:

- the 798-piece exact rational prime-sum certificate;
- 910 exact coefficientwise local-bound tests;
- rational enclosures for the real constant and the combined exponent;
- six symbolic commutator checks and 144 local coefficient denominator checks;
- the earlier residue-construction modules needed for reproducibility, with their provenance retained.

These checks supplement the displayed mathematical arguments. They are not a formal verification, an independent referee report, or a proof of the linear independence of 1, zeta(3), pi^3.
