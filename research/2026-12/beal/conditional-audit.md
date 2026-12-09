# Conditional Beal exclusion and the finite search

December audit of Yiran Yao, [Beal’s Conjecture: A Conditional Proof and Further Reductions](https://hexagonmath.org/2612.00786v1). The finite computation has since been independently rebuilt from section 2 and rerun. The Vojta discussion assumes the stated external announcement.

## 1. What the main result establishes

Write a hypothetical primitive Beal counterexample as
$$
a=x_1^{n_1},\qquad b=x_2^{n_2},\qquad c=x_3^{n_3},
\qquad a+b=c,\qquad n_i\ge3,
$$
and put
$$
R=\operatorname{rad}(abc)=\operatorname{rad}(x_1x_2x_3).
$$

The paper’s central result, Theorem 2.1, is the following obstruction:
$$
\boxed{\text{Every primitive Beal counterexample must satisfy }
c>3300R^{9/7}.}
$$

Consequently, the universal numerical inequality
$$
\boxed{c\le3300\,\operatorname{rad}(abc)^{9/7}
\quad\text{for every coprime positive }a+b=c}
$$
would prove Beal.

This improves the earlier sufficient condition we discussed:

| Conditional result | Sufficient numerical abc hypothesis |
|---|---|
| Younso’s separate numerical argument | $c\le1024R^{5/4}$ |
| Yao’s new argument | $c\le3300R^{9/7}$ |

Younso’s revised paper explicitly states the first implication.

The improvement is in **both the constant and the exponent**:
$$
\frac{3300R^{9/7}}{1024R^{5/4}}
=\frac{825}{256}R^{1/28}>1.
$$
Thus Yao permits a larger upper bound on $c$, making the sufficient hypothesis weaker.

This comparison concerns those two numerical inequalities. It does not establish an implication between Yao’s hypothesis and Baker’s factorial-form abc inequality.

One subtle point is handled correctly in the manuscript: after proving the obstruction theorem, asserting the reverse inequality *only on primitive three-power sums* is equivalent to asserting that there are no such sums. That restricted formulation becomes useful only when an independent argument establishes it. The universal numerical abc hypothesis is an independently formulated sufficient condition.

## 2. The conditional proof is unusually amenable to checking

The mathematical reduction is short enough to reconstruct, and the final search is manageable.

### The global cutoff

Every exponent can be reduced to $4$ or an odd prime by absorbing the remaining factor into its base. Unit bases are excluded by Catalan–Mihăilescu.

Sort the reduced exponents as $i\le j\le k$. The cited classical exclusions imply
$$
s=\frac1i+\frac1j+\frac1k\le\frac{71}{105}.
$$

The relevant inputs include the signed two-cube classifications, the $(3,4,5)$ classification, and the reductions of $(3,4,7)$ and $(4,4,5)$ to published classifications with a square term. I checked their stated ranges and the sign changes needed for different additive positions. The lists in Poonen–Schaefer–Stoll and Bruin support the fourth-power exclusions used here.

Set $M=c$. Since the two summands are smaller than $M$,
$$
R\le x_1x_2x_3<M^s.
$$
If a counterexample satisfied $M\le3300R^{9/7}$, then
$$
M<3300M^{(9/7)(71/105)}
=3300M^{213/245}.
$$
Therefore
$$
\boxed{M<3300^{245/32}\approx8.6821\times10^{26}<10^{27}.}
$$

Every reduced exponent is consequently at most $89$, because every base exceeds one and $2^{90}>10^{27}$.

There is no circular exponent cutoff here: the reciprocal-sum estimate is established first, and the numerical hypothesis then bounds all exponents.

### The sharper bounds and exhaustive search

The paper improves the cutoff separately for each signature by retaining the ratio between the two summands. Its largest final bound is
$$
M\le
87720072441037562369330182
<10^{26},
$$
occurring for $(3,5,7)$.

I independently regenerated the full list and obtained:

| Quantity | Paper | Independent reconstruction |
|---|---:|---:|
| Surviving reduced signatures | 2,548 | 2,548 |
| Signatures with nonempty search boxes | 117 | 117 |
| Base pairs examined | 1,464,290,732 | 1,464,290,732 |
| Exact power hits | 44 | 44 |
| Primitive hits | 0 | 0 |

The independent verifier tested both
$$
y^j+z^k
\quad\text{and}\quad
|y^j-z^k|
$$
as possible $i$-th powers, with the appropriate largest-term bound. That covers every additive position, including even $i$.

The calculation used exact integer arithmetic, necessary modular filters generated from complete residue sets, exact root tests, and gcd checks. It finished in about **11.2 seconds** in this environment. A separate small-box check containing known primitive solutions also agreed with an independent Python enumeration.

**My assessment is that the conditional numerical theorem survives this audit.** This is not a formal verification, and I have not rerun the historical computations inside the cited published classifications. It is, however, substantially stronger evidence than accepting the manuscript’s reported search counts.

## 3. Why this still does not combine with the abc announcement to prove Beal

The obstacle remains the numerical constant.

From the rational abc statement in the archive we examined earlier, taking $n=3$ gives
$$
c\le K R^{5/4},
\qquad
K=\operatorname{tower}_3(126)
=2^{2^{2^{126}}}.
$$

Since
$$
\frac97-\frac54=\frac1{28},
$$
this implies Yao’s desired inequality whenever
$$
K R^{5/4}\le3300R^{9/7},
$$
or equivalently
$$
\boxed{R\ge\left(\frac K{3300}\right)^{28}.}
$$

Thus, assuming the announced abc theorem is proved, it supplies Yao’s numerical inequality beyond an explicit, enormous radical threshold. The remaining initial range is also enormous.

**The 1.46-billion-pair search does not cover that initial range.** Its boxes were derived from the much smaller numerical inequality $c\le3300R^{9/7}$. A different height bound requires either a proof that its candidates fall into those boxes or a new exclusion of the enlarged range. The manuscript explicitly makes this distinction in §11.5.

There is a useful improvement to our earlier crude finite bound. Using Yao’s classical exclusions and the announcement with $n=2$,
$$
c\le \operatorname{tower}_3(114)R^{4/3},
\qquad R<c^{71/105},
$$
gives
$$
\boxed{
c<
\operatorname{tower}_3(114)^{315/31}.
}
$$
This is an explicit bound for every hypothetical counterexample, conditional on the announced theorem. It remains far beyond a feasible exhaustive search.

The practical research question is therefore whether the new methods can supply **much better constants on this particular locus**, or structural exclusions that make a large height bound unnecessary.

## 4. A direct connection to the announced Vojta theorem

This is the clearest additional implication I found. It uses the paper’s common untwisting construction, while avoiding the need to resolve its proposed upper bounds for varying Jacobian factors.

### All candidates give points on one fixed curve

Section 7 constructs
$$
D=\mathbf Q(\zeta_{12},\alpha,\beta),
\qquad
\alpha^{12}=\frac ab,\qquad
\beta^{12}=-\frac cb,
$$
with
$$
[D:\mathbf Q]\le576.
$$

Thus
$$
P=[\alpha:\beta:1]
$$
lies on the **fixed Fermat curve**
$$
C:\quad X^{12}+Y^{12}+Z^{12}=0,
$$
which has genus $55$.

In fact, the point field $K=\mathbf Q(\alpha,\beta)$ has degree at most $144$. We can use that smaller degree bound in Vojta while bounding its root discriminant by that of $D$.

Put $H=\log c$. The projective height is exactly
$$
h_{\mathcal O_C(1)}(P)=\frac H{12},
$$
because raising the coordinates to the twelfth power gives
$$
[a:-c:b].
$$

Adjunction gives $K_C=\mathcal O_C(9)$, so
$$
h_{K_C}(P)=\frac34H+O(1).
$$

### The discriminant estimate leaves a positive margin

Theorem 7.4 gives
$$
\log\operatorname{rd}(D)
<
\log1728+
H\sum_{i=1}^3
\frac{1-\gcd(12,n_i)/12}{n_i}.
$$

For reduced exponents, the individual coefficients are
$$
\frac14\quad(n_i=3),\qquad
\frac16\quad(n_i=4),\qquad
\frac{11}{12n_i}\quad(n_i\ge5\text{ prime}).
$$

Outside $(3,3,3)$, their sum is at most
$$
\frac{41}{60},
$$
attained at $(3,3,5)$. The all-cubic case is already excluded by Fermat’s theorem. Consequently,
$$
\log\operatorname{rd}(K)
\le\log\operatorname{rd}(D)
<
\log1728+\frac{41}{60}H.
$$

Apply the announced bounded-degree Vojta statement to this fixed curve, with empty boundary divisor, $A=\mathcal O_C(1)$, degree bound $144$, and $\varepsilon=1/2$. Outside its finite exceptional set, it would give
$$
\frac34H
\le
\frac1{24}H+\log\operatorname{rd}(K)+C'.
$$
Therefore
$$
\left(\frac{17}{24}-\frac{41}{60}\right)H
=\frac1{40}H
\le \log1728+C',
$$
and hence
$$
\boxed{H\le40(\log1728+C').}
$$

Because $C$ is a curve, its proper exceptional set is finite. The announced effective control of that set, if validated, would also give a computable bound for its exceptional points.

**This supplies a concrete route from the announced Vojta theorem to uniform effective finiteness for all Beal candidates.** It handles varying exponents through one fixed curve and a fixed field-degree bound.

It is a standard Vojta-to-height mechanism made explicit in this construction, not an independent proof of Beal. The constant $C'$, the exceptional points, and the final finite exclusion remain decisive. Effective abc already supplies finiteness by a simpler argument; this geometric realization is valuable if it produces better estimates or additional structure.

## 5. What the primitive-Jacobian height result contributes

The other geometric construction varies with the reduced signature. Section 4 sets
$$
N=n_1n_2n_3
$$
and constructs an identified abelian subvariety
$$
A\subseteq\operatorname{Jac}(C_t)
$$
of a four-point cyclic cover. Theorem 4.1 proves
$$
\boxed{
\frac{h_F(A)}{\dim A}
\ge \frac H{48}-4\log(4N).
}
$$

The identification of the **actual factor**, with its restricted polarization, matters. A height statement for a whole Jacobian or an unspecified isogenous variety would require further comparison before it could be used here.

On inspection, the proof’s finite-place differential calculations, polarization contribution, and coefficient calculation fit together; I did not find a concrete defect. This part has not received the same exhaustive independent verification as the finite numerical argument.

### A modest sharpening available immediately

The coefficient $1/48$ comes from the signature $(3,3,4)$, already excluded for primitive Beal candidates. Using the paper’s five explicit formulas for its coefficient $\kappa$, every remaining candidate satisfies
$$
\kappa>\frac1{36}.
$$
The limiting case is $(3,3,q)$ as $q\to\infty$.

Thus on the Beal locus we may improve the displayed estimate to
$$
\boxed{
\frac{h_F(A)}{\dim A}
\ge \frac H{36}-4\log(4N).
}
$$

This improves constants in the proposed height argument. It does not supply the missing upper bound.

### The upper bound that would be enough

The paper makes the required estimate precise. Either of the following, with fixed effective constants and for the same actual factor, would give effective finiteness:
$$
\frac{h_F(A)}{\dim A}
\le A_0\log(4N)+B_0,
$$
or even
$$
\boxed{
\frac{h_F(A)}{\dim A}
\le C N^{1/2-\delta},
\qquad \delta>0.
}
$$

The second criterion combines the geometric lower bound with the independent estimate
$$
N\ll H^2\log(2N)
$$
from $p$-adic logarithmic forms.

This gives a useful research target: **a power saving below $\sqrt N$ in the normalized Faltings height suffices.** A general effective height theorem with a very large constant depending on the growing dimension does not automatically provide that saving.

## 6. The class-group reduction is substantive, with a precise missing step

Sections 7–9 construct six marked CM elliptic curves, three with $j=1728$ and three with $j=0$. The arithmetic argument retains the full prime multiplicities, which is stronger than merely controlling the radical.

For a prime $q\ge7$ dividing one of the powered terms, let
$$
r_q=v_q(abc),
\qquad
k_q=\left\lfloor\frac{r_q-1}{2}\right\rfloor.
$$

The construction gives local divisibility
$$
P_{\nu,i}\in q^{k_q}E_{\nu,i}(\mathbf Q_q)
$$
for both relevant CM curves.

The crucial global statement is that vanishing of a specified equivariant class-group quotient,
$$
\operatorname{Hom}_{\mathbf F_q[G]}
\left(
\operatorname{Cl}(\mathbf Q(E[q]))/
q\operatorname{Cl}(\mathbf Q(E[q])),
E[q]
\right),
$$
forces the corresponding divisibility over $\mathbf Q$.

The proof uses the last rationally divisible layer. If local divisibility extends further than rational divisibility, the remaining division problem produces a nonzero first-level unramified Kummer extension. This is how the paper retains arbitrarily large valuation multiplicities while using first-level division fields.

Combining those divisibility statements with an absolute height gap for two fixed Lattès maps yields Theorem 8.6:
$$
\boxed{
\sum_{q\notin S_f}v_q(abc)\log q
\le
12\log\frac{H+3}{\delta},
\qquad
\delta=4^{-20\,000\,000}.
}
$$

Here $S_f$ contains $2,3,5$ and the primes for which **both** relevant CM class-group obstructions survive.

So a sufficiently large hypothetical counterexample must concentrate almost all its logarithmic valuation mass on that explicitly defined exceptional support. The constant is enormous, but the structural statement is meaningful.

### What remains unproved

If
$$
S_f=\{P_1>P_2>\cdots>P_t\},
$$
the paper defines
$$
W(S_f)=
\left(\prod_{i=3}^tP_i\right)\log P_1\log P_2.
$$

Corollary 9.5 proves effective finiteness under
$$
\boxed{
W(S_f)\le
\frac{TH}{(1+\log H)^{2+\eta}}
}
$$
for fixed effective $T,\eta>0$.

The missing input is an estimate of this kind for the actual double-obstruction set.

The announced class-group torsion bounds do not immediately supply it. A bound of the shape
$$
|\operatorname{Cl}(K)[q]|
\le C(d,q,\varepsilon)|D_K|^\varepsilon
$$
controls size; it does not force the required Galois component to vanish. Moreover, the division fields $\mathbf Q(E[q])$ vary with $q$, and their degrees are not bounded by the degree of the common untwisting field.

The paper explicitly recognizes both issues. It also distinguishes independence of the six geometric maps from independence of the associated class-group quotients.

**For our purposes, this is a specific arithmetic problem to investigate:** obtain quantitative control of simultaneous obstruction primes for the two CM types. Invoking generic torsion bounds or ERH alone does not complete that step.
