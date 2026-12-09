# FC(3): Known and Potential Connections, Relationships, and Consequences

*Research synthesis — 8 October 2026*

**FC(3) is not isolated from existing mathematics. It sits at the intersection of polynomial moment problems, arithmetic differential equations, Frobenius geometry, and the algebra of integration by parts.** What is missing is a general principle explaining why the *particular phase, density, and boundary occurring in the factorial problem* should prevent complete cancellation.

The most informative conclusions from our discussion are these:

- **Weak ordinarity supplies a genuine conditional nonvanishing theorem for a broad class of FC(3) polynomials.**
- **Homogeneous FC(3) is equivalent to a concrete rigidity statement in complex moment and quadrature theory.**
- **The arithmetic and analytic approaches already meet in established theories of Laurent-polynomial periods, Hasse–Witt matrices, and Dwork congruences.**
- **Period conjectures explain the origin of relations, but do not automatically exclude the relations that would constitute an FC(3) counterexample.**
- **A true FC(3) would have precise consequences for differential-operator images, moment matrices, and polynomial dynamics—not merely heuristic implications for transcendence theory.**

Below is the conceptual map of the project. Established literature, deductions from the factorial-moment formulation, and possible extensions are distinguished throughout.

## 1. The broadest connection: polynomial moment problems and quadrature rigidity

This is the connection that most directly addresses the extra flexibility in three variables.

For a homogeneous ternary form $F$ of degree $D$, write

$$
A(u,v)=F(u,v,1-u-v).
$$

Then

$$
\frac{\mathcal L_3(F^n)}{(Dn+2)!}
=
\int_\Delta A(u,v)^n\,du\,dv,
\qquad
\Delta=\{u,v\ge0,\ u+v\le1\}.
$$

Thus homogeneous FC(3), in all degrees, is exactly the assertion that a nonzero polynomial on the triangle cannot have every positive holomorphic moment equal to zero. This is the homogeneous reduction in the merged FC(3) research context.

### An exact connection to finite quadrature

Let

$$
C_A(w)=\int_\Delta\frac{du\,dv}{w-A(u,v)}
$$

be the exterior Cauchy transform of the polynomial pushforward of triangle area.

An elementary consequence of the moment identities and polynomial composition is

$$
\boxed{
\mathrm{HFC}(3)
\quad\Longleftrightarrow\quad
C_A(w)\text{ is nonrational for every nonconstant polynomial }A.
}
$$

Equivalently, homogeneous FC(3) prohibits an exact finite quadrature identity

$$
\int_\Delta H(A(u,v))\,du\,dv
=
\sum_{j=1}^{N}\sum_{\ell=0}^{d_j}
c_{j,\ell}H^{(\ell)}(a_j)
\qquad\text{for every }H\in\mathbb C[z],
$$

whenever $A$ is nonconstant. This equivalence is a deduction from the factorial moment formulation, not a theorem attributed to the quadrature literature.

That is a substantial statement in its own right:

> **A polynomial pushforward of uniform triangle area cannot be represented, on holomorphic polynomials, by finitely many point evaluations and derivatives.**

The word *pushforward* matters. Its density incorporates Jacobians and multiplicities; it is generally not uniform area on the image $A(\Delta)$. Consequently, a classification of ordinary quadrature domains would not by itself settle this problem.

### The prospective larger theory

Pakovich–Muzychuk’s solution of the one-dimensional polynomial moment problem explains vanishing through polynomial decompositions and combinations of reducible solutions. This supplies a genuine model for a higher-dimensional classification, rather than merely an analogy with transcendence. [Pakovich–Muzychuk](https://arxiv.org/abs/0710.4085).

The larger problem would classify

$$
\int_\Gamma P^n\,\omega=0
\qquad(n\ge1)
$$

for polynomial maps $P$, algebraic forms $\omega$, and relative two-chains $\Gamma$.

Such a classification **must allow genuine cancellations**. Uniform disk area, with $P(x,y)=x+iy$, already has all positive holomorphic moments zero. Therefore the desired theory cannot say that positive area measures are universally visible.

Instead, it would explain which combinations of domain, boundary, density, and polynomial map permit cancellation. FC(3) would assert that the triangle-area configuration lies on the rigid side of that classification.

**If homogeneous FC(3) is false, its counterexample would be equally informative:** it would exhibit exactly the finite-quadrature phenomenon prohibited above, within polynomial images of a triangle.

## 2. Weak ordinarity: the strongest named-conjecture implication identified

This is the cleanest conditional connection found.

Let

$$
f=F_d+F_{d+1}+\cdots\in\overline{\mathbb Q}[x_1,\ldots,x_m],
$$

where $F_d$ is the lowest homogeneous form and $d\ge m$.

The weak ordinarity conjecture is connected, through work of Mustaţă–Srinivas and Bhatt–Schwede–Takagi, to equality between characteristic-zero multiplier ideals and characteristic-$p$ test ideals at suitable reductions. In particular, it gives the relevant equality of log canonical and $F$-pure thresholds. [Mustaţă–Srinivas](https://arxiv.org/abs/1012.2818).

Combining that published comparison with the prime-power corner lemma in the arithmetic draft gives the conditional statement

$$
\boxed{
\begin{gathered}
\text{Weak ordinarity},\qquad
\operatorname{lct}_0(F_d)=\frac md\\
\Longrightarrow\\
\mathcal L_m(f^n)\ne0
\text{ for infinitely many }n.
\end{gathered}
}
$$

The factorial implication is a deduction from our arithmetic argument; the comparison theorem is established literature. The factorial normalization and prime-power isolation are developed in the arithmetic FC draft.

A smooth projective hypersurface $F_d=0$ has the required threshold $m/d$ when $d\ge m$. Thus this includes **every smooth lowest homogeneous form in that degree range, with arbitrary higher-degree tails**. The threshold description for homogeneous singularities is part of the established $F$-singularity framework. [Background on thresholds](https://arxiv.org/html/1404.3772).

The prime-power step matters: it allows a power $q=p^e$ satisfying the necessary divisibility condition, rather than assuming that ordinary primes also occupy a prescribed arithmetic progression.

### What this implies—and what it does not

For FC(3), this supplies a theoretical reason for smooth lowest forms of every degree $d\ge3$ to resist counterexamples.

A counterexample with such a lowest form would therefore contradict weak ordinarity, through the implication above. An arbitrary FC(3) counterexample would not: its lowest form could lie in the degenerate locus where the threshold is smaller than $3/d$.

Conversely, **FC(3) would not imply weak ordinarity** by this argument. A polynomial might have nonzero factorial moments for reasons unrelated to the selected Frobenius corner.

This is the correct level of connection: substantial, precise, and conditional—but not a reduction of unrestricted FC(3) to weak ordinarity.

## 3. Laurent constant terms, toric periods, Dwork theory, and mirror symmetry

The arithmetic-geometric connection is more developed in the literature than our initial discussion suggested.

For a ternary cubic $F$, put

$$
L=\frac{F}{xyz}.
$$

Then the Hasse coefficient in the factorial obstruction is

$$
[(xyz)^{p-1}]F^{p-1}
=
\operatorname{CT}(L^{p-1}).
$$

More generally, for a degree-$d$ form in $m$ variables, set

$$
L_F=\frac{F^m}{(x_1\cdots x_m)^d}.
$$

Whenever $q\equiv1\pmod d$,

$$
\boxed{
[(x_1\cdots x_m)^{q-1}]F^{m(q-1)/d}
=
\operatorname{CT}\!\left(L_F^{(q-1)/d}\right).
}
$$

Thus the Frobenius corner coefficients are special values of a Laurent constant-term sequence.

### The existing theories on either side

Duistermaat–van der Kallen characterize complete constant-term vanishing in characteristic zero through the Newton polytope: all positive powers have zero constant term precisely when the origin lies outside that polytope. [Original article](https://dspace.library.uu.nl/bitstreams/1f074cd7-3af2-4d5a-92f8-b5be0d9215ec/download).

On the arithmetic side, Mellit–Vlasenko prove Dwork-type congruences for constant terms under explicit Newton-polytope hypotheses. Vlasenko’s higher Hasse–Witt matrices and the Beukers–Vlasenko Dwork-crystal program develop matrix and cohomological versions of this arithmetic structure. [Mellit–Vlasenko](https://arxiv.org/html/1306.5811).

Accordingly, the generating series

$$
\Phi_L(t)=\sum_{n\ge0}\operatorname{CT}(L^n)t^n
$$

belongs to a setting where complex period equations and $p$-adic Frobenius structures can describe the same underlying geometry. Suitable toric hypersurface families also occur in the study of mirror-symmetric periods; this is a connection to particular period constructions, not an implication involving mirror symmetry in general. [Toric-period context](https://arxiv.org/html/1404.7388v1).

### A necessary correction to the hoped-for generalization

An unrestricted arithmetic strengthening of Duistermaat–van der Kallen would be false.

For example,

$$
F=(x+y+z)^3,\qquad L=\frac{(x+y+z)^3}{xyz}
$$

has

$$
\operatorname{CT}(L^n)=\frac{(3n)!}{(n!)^3}>0,
$$

 yet

$$
\operatorname{CT}(L^{p^e-1})\equiv0\pmod p
\qquad(p\ge3).
$$

Nevertheless,

$$
\mathcal L_3(F^n)=\frac{(3n+2)!}{2}\ne0.
$$

This direct calculation shows why neither Newton-polytope geometry nor characteristic-zero constant-term nonvanishing automatically supplies a nonzero first $p$-adic digit at the desired indices.

A useful larger theory would therefore need to accommodate **degeneration, higher valuations, or matrix-valued Frobenius data**. It cannot insist that one preferred corner coefficient is always a unit.

The FC-specific missing step is then:

> How does that richer arithmetic object control the particular scalar observation defined by the factorial functional?

That question closely parallels the observability obstruction in the analytic work.

## 4. E-functions and exponential periods: powerful structure, but not automatic nonvanishing

There are two distinct connections here.

### The concrete flat-case connection

For algebraic polynomial $q$, consider

$$
F_q(z)=\int_\Delta e^{zq(u,v)}\,du\,dv.
$$

The compact polynomial-integral representation leads to an $E$-function formulation through coefficient bounds, denominator estimates, and holonomic integration. The unresolved property is

$$
F_q(\xi)\ne0
\qquad(\xi\in\overline{\mathbb Q}^{\times}).
$$

André–Beukers theory gives a particularly precise obstruction: if an $E$-function vanishes at a nonzero algebraic point, **every solution of its minimal scalar differential equation vanishes there**. The point is consequently an apparent singularity. [Beukers, *A refined version of the Siegel–Shidlovskii theorem*](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n1-p08.pdf).

This suggests a geometric reformulation of the flat target:

> **The distinguished scalar differential equations arising from triangle exponential integrals should have no nonzero algebraic point at which their entire local solution space vanishes.**

It resembles a base-point-freeness problem for a particular realization of an arithmetic differential equation.

This is more precise than requiring “no apparent singularities.” Apparent singularities can exist without the canonical $E$-function vanishing there; the equivalence sometimes suggested is too strong.

A theorem establishing this special nonvanishing property would settle the **sufficient flat-period target**. But it would not by itself settle all nonflat FC(3), and FC(3) being true would not force this stronger target: the first asymptotic coefficient could vanish while later coefficients still prevent moment vanishing. Our merged context preserves that alternative.

### Kontsevich–Zagier, Schanuel, and motivic explanations

The exponential-period philosophy concerns which relations have motivic or geometric origin. It does not assert that every pairing of a nonzero form with a nonzero cycle is nonzero. The category of exponential motives is designed to encode these periods and their relations. [Introduction to exponential motives](https://www.carmin.tv/en/video/exponential-motives).

For algebraic $f$, each individual factorial moment is already an algebraic number:

$$
\int_{\mathbb R_+^3}f^n e^{-x-y-z}\,dx\,dy\,dz
=
\mathcal L_3(f^n).
$$

Finite expansion and integration by parts formally reduce the integral to that number. A hypothetical zero moment can therefore be a formally explained zero, fully compatible with period conjectures.

The productive conditional pattern would be

$$
\boxed{
\text{an auxiliary period is formally nonzero}
\quad+\quad
\text{period injectivity}
\quad\Longrightarrow\quad
\text{numerical nonvanishing}.
}
$$

The first premise is a separate geometric problem.

Ayoub’s relative Kontsevich–Zagier theorem is an important established result about specified series of algebraic periods, but it does not automatically give the elementary fixed-face presentation required by the proposed CE theorem. [Ayoub, *Annals of Mathematics*](https://annals.math.princeton.edu/2015/181-3/p02).

Schanuel concerns finite tuples of numbers and their exponentials. We have not reduced the nonlinear-fibre exponential periods of unrestricted FC(3) to that setting, and no implication from Schanuel to FC(3) has been established in this investigation. That is an absence of a known reduction, not a logical independence assertion. [Background on Schanuel](https://arxiv.org/html/1801.08765v1).

## 5. Hodge theory and a possible theory of distinguished-cycle visibility

The Hodge-theoretic suggestion has a valid core, but the relevant hypotheses are substantial.

In the radial/simplex reduction, the angular fibres for FC(3) are curves. Rational polarizable weight-one Hodge summands can be represented through Jacobians and algebraic correspondences. In higher-dimensional angular fibres, algebraicity of the corresponding higher-codimension projectors can enter Hodge-conjectural territory.

However, the project record separates several obligations: a silent flat subsystem must first be shown to be a rational Hodge subvariation; its correspondence must act on the actual relative extension; and it must preserve the relevant boundaries, punctures, and polynomial data. None follows merely from silence of one scalar period.

There is also a correction to the proposed positivity story:

**The difficulty is not simply that a symmetric pairing becomes alternating.** Odd-weight polarized Hodge structures still produce positive Hermitian forms using the Hodge structure. Moreover, even a positive-definite pairing can vanish between two different nonzero vectors. Positivity helps only when the distinguished cycle and distinguished form have an additional structural relationship. [Hodge-module background](https://perso.pages.math.cnrs.fr/users/claude.sabbah/MHMProjectV1/mhm_chap2.pdf).

The plausible new theory is therefore not universal positivity, but something like:

> **A classification of invisible distinguished cycles in relative exponential geometry, retaining the actual boundary and the canonical differential form.**

A successful classification could explain invisibility through specified symmetries, correspondences, exactness, or quadrature geometry. FC(3) would then require showing that none of the allowable mechanisms produces a counterexample in the factorial configuration.

The silent-block examples in our FC(3) context rule out an unrestricted claim that every nonzero attachment is observed by the canonical form. They do not rule out a more carefully framed classification.

## 6. Differential-operator images, Stein’s method, and Mathieu theory

This is another concrete relationship—and the Stein connection is worth adding.

Set $A=\mathbb C[x,y,z]$ and

$$
D_iH=\partial_i(x_iH)-x_iH
=x_i\partial_iH+(1-x_i)H.
$$

These operators commute, and elementary monomial reduction gives

$$
\sum_i D_iA=\ker\mathcal L_3.
$$

For a linear subspace $W$, define its power radical by

$$
\sqrt W=\{f:f^n\in W\text{ for all sufficiently large }n\}.
$$

Then we have the exact reformulation

$$
\boxed{
\mathrm{FC}(3)
\quad\Longleftrightarrow\quad
\sqrt{\sum_iD_iA}=\{0\}.
}
$$

### The probability-theoretic interpretation

The operators $D_i$ are the shape-one Gamma Stein operators. More generally, the Gamma family has operators of the form

$$
x\frac{d}{dx}+r-\lambda x.
$$

Their role in Stein’s method is to encode integration-by-parts identities characterizing a probability distribution. [Gamma Stein operators](https://arxiv.org/html/1604.06819v3).

Thus FC(3) can be viewed as:

> **A zero-power-radical theorem for the polynomial image of the product-exponential Stein operators.**

That suggests a broader classification problem for Gamma, Dirichlet, and related polynomial moment functionals. Which distributions and operator systems have zero power radical, and which admit nonzero complex polynomial elements whose powers are all annihilated?

Ordinary Stein characterizations do not answer this: they use large classes of test functions, whereas FC concerns the powers of one complex polynomial. But the connection supplies established algebraic and probabilistic machinery, rather than a newly invented formalism.

### Mathieu and Image conjectures: preserve the direction of the arrows

The original FC literature places the factorial-kernel Mathieu property below FC:

$$
\boxed{
\mathrm{FC}(3)
\Longrightarrow
\ker\mathcal L_3\text{ is Mathieu}
\Longleftarrow
\text{the corresponding Image hypothesis}.
}
$$

The two stronger statements share a consequence; that does not make them equivalent. [Van den Essen–Wright–Zhao](https://arxiv.org/html/1008.3962).

Accordingly, an FC(3) counterexample would **not automatically refute the weaker Mathieu-type Integral Conjecture**. A Mathieu subspace can have a nonzero power radical. This corrects an overstatement in the earlier discussion.

There is a sharper published connection for **Strong FC**: the Edo–van den Essen bridge relates its restriction to certain product-times-linear polynomials to Furter’s inverse-series rigidity statements. In particular, Strong FC(3) implies the corresponding $R(k)$ statements for $k\le3$. Ordinary FC(3) does not supply that finite-window conclusion. [Edo–van den Essen](https://arxiv.org/html/1304.3956v2).

The known Image/Mathieu connections to the Jacobian conjecture therefore remain relevant background, but we have not established an arrow from ordinary FC(3) to the Jacobian conjecture or conversely.

## 7. Further consequences in probability, moment matrices, and polynomial dynamics

These provide independent ways to recognize what a true or false FC(3) would mean.

### A restricted Gaussian moment problem

For independent standard complex Gaussians $Z_i$, normalized by $\mathbb E|Z_i|^2=1$,

$$
\mathcal L_3(f^n)
=
\mathbb E\!\left[f(|Z_1|^2,|Z_2|^2,|Z_3|^2)^n\right].
$$

The exponential/Gaussian relationship is already used in the moment-conjecture literature. [Related background](https://arxiv.org/html/1506.05192v1).

But these polynomials lie in the subalgebra invariant under separate rotations of the $Z_i$. The simplest Gaussian zero-moment mechanism—nonzero angular weight—is absent there.

Therefore a Gaussian counterexample does not automatically transfer to FC(3), and averaging over rotations does not repair this because averaging is not multiplicative. A factorial counterexample would exhibit moment cancellation **inside that invariant subalgebra**.

### An exact moment-matrix formulation

A useful additional deduction is

$$
\boxed{
\mathrm{FC}(3)
\Longleftrightarrow
\operatorname{rank}\bigl(\mathcal L_3(f^{i+j})\bigr)_{i,j\ge0}
=\infty
\quad\text{for every nonconstant }f.
}
$$

Finite Hankel rank gives a polynomial annihilator of the one-variable moment functional; polynomial composition would then produce a factorial counterexample.

This concerns **unnormalized moments**, not the exponential generating function used in the modular arguments. It also means infinite total rank, not that every finite principal determinant must be nonzero.

This connects FC to recurrence theory and finite-dimensional realizations of moment sequences.

### Density-preserving polynomial dynamics

Suppose a polynomial vector field $V=\sum_iV_i\partial_i$ satisfies

$$
x_i\mid V_i,\qquad
\operatorname{div}V=V(x+y+z).
$$

Integration by parts gives

$$
\mathcal L_3(VH)=0
\qquad\text{for all polynomial }H.
$$

Consequently,

$$
Vf=\lambda f,\qquad \lambda\ne0
$$

would force every positive factorial moment of $f$ to vanish.

Thus FC(3) implies the absence of such polynomial eigenfunctions, connecting it to polynomial derivations, Darboux polynomials, and invariant densities. Conversely, finding such a pair $(V,f)$ would construct an FC counterexample.

This is a sufficient counterexample mechanism, not a classification of all possible ones. It would also give a fully geometric explanation of the vanishing, rather than contradicting period philosophy.

The arithmetic-Gevrey and Kurepa observations are secondary connections of a similar kind: they identify relevant arithmetic-function frameworks and cautionary examples, but currently supply no implication in either direction. André’s arithmetic-Gevrey theory is a natural setting for comparing factorial growth, differential equations, and arithmetic asymptotics once the required estimates are established. [André](https://arxiv.org/abs/math/0003238).

## 8. What truth or falsity would actually imply

The consequences depend strongly on where a counterexample lies.

| Outcome | Mathematical consequence |
|---|---|
| **Full FC(3) is true** | The factorial differential-operator image has zero power radical; every nonconstant polynomial has an infinite-rank unnormalized moment matrix; the polynomial eigenfunction mechanism above is impossible. |
| **Homogeneous FC(3) is true** | Polynomial triangle-area pushforwards admit no finite holomorphic quadrature formula; their exterior Cauchy transforms are nonrational unless the map is constant. |
| **Full FC(3) is false** | There is a nontrivial complex polynomial pushforward of product-exponential measure with the holomorphic moments of a point mass. Strong FC(3) also fails, and counterexamples propagate to higher dimensions. |
| **A homogeneous counterexample exists** | It gives an explicit polynomial triangle map exhibiting finite quadrature and rational exterior Cauchy transform. |
| **A counterexample has a smooth lowest form of degree at least three** | It contradicts weak ordinarity through the conditional implication described above. |
| **An algebraic flat-top counterexample exists** | Its first limiting triangle exponential period vanishes, refuting that stronger nonvanishing target—but not André–Beukers, which permits zeros at the specified apparent singularities. |

A counterexample need not require transcendental coefficients: the bounded-degree specialization argument yields an algebraic one. That makes an arithmetic search meaningful even if the underlying mechanism is geometric. The relevant specialization lemma is recorded in the arithmetic manuscript.

What would **not** follow automatically is equally important. A general counterexample would not by itself refute Schanuel, Kontsevich–Zagier, the Hodge conjecture, weak ordinarity, the Jacobian conjecture, or the weaker Mathieu-type Integral Conjecture. Likewise, a proof of FC(3) would not establish those conjectures.

## Overall interpretation

The possible larger theory should be organized around the data

$$
\boxed{
(\text{polynomial phase},\ \text{integration cycle},\
\text{boundary},\ \text{density},\ \text{canonical form}),
}
$$

rather than around the phase alone.

Three broader programs emerge.

**A higher-dimensional polynomial moment classification** would explain all ways a two-chain and algebraic density can be invisible to powers of a polynomial. It would encompass legitimate quadrature cancellations and identify what is special about simplices.

**A relative arithmetic theory of moment detection** would connect Laurent periods, Frobenius matrices, valuations, and the distinguished factorial observation. Dwork and Hasse–Witt theory already provide substantial parts of this framework; the scalar and boundary-sensitive detection problem remains.

**A zero-radical theory for integration-by-parts or Stein-operator images** would classify which algebraic measures forbid nonzero polynomial power radicals. This would connect factorial conjectures to probability, differential algebra, and Mathieu theory, with consequences beyond FC.

The E-function and Hodge approaches fit naturally into these programs: they explain arithmetic specialization and the structure of possible invisible components, but still need a theorem about the distinguished data.

**Overall conclusion:** FC(3) is already connected to substantial theory, but its unrestricted truth is not yet explained by that theory. If true, it would establish several precise rigidity statements and could point toward one of the broader classifications above. If false, it would locate a concrete cancellation mechanism that those classifications must include.

The most productive question is therefore not simply “Which famous conjecture implies FC(3)?” It is:

> **Which general classification of polynomial moment cancellation includes both the known rigid cases and the known quadrature phenomena—and on which side of that classification does the factorial configuration lie?**

That question remains mathematically valuable whichever answer FC(3) ultimately has.

---

### Research context files

This document reformats the preceding research synthesis; it does not constitute a new independent proof or literature audit. Related local drafts and context include:

- `fc3_context_merged_2026-10-08.md` — geometric and analytic FC(3) program, including its unresolved compact, puncture, and transport issues.
- `fc_arithmetic_revision2.tex` — arithmetic theorem package and coordinate/socle calculations.

External references appear as hyperlinks at the relevant claims above.
