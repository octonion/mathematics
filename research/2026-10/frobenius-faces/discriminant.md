# Frobenius coefficients on a maximal face

The accompanying Python script checks the finite discriminant and factorial-moment calculations.

Yes. I see a concrete strengthening of Hernández's results, particularly in the case he excludes from his principal theorem: **splitting polytopes with more than one maximal point**\.

The most promising extension is to replace uniqueness of the maximal point by an explicit arithmetic noncancellation condition. In one nontrivial family, that condition turns out to be an ordinary quadratic discriminant, independent of the prime.

This also produces new FC(3) cases involving arbitrary higher-weight perturbations.

## 1\. A multiple-maximal-point theorem

Consider

$$
g(x,y,z)=a xyz+b x^2y^2+c z^2
$$

over a field of characteristic different from $2$, and put

$$
\Delta=a^2-4bc.
$$

Give the variables weights $(1,1,2)$\. All three monomials have weighted degree $4$\.

The exponent matrix is

$$
E=
\begin{pmatrix}
1&2&0\\
1&2&0\\
1&0&2
\end{pmatrix}.
$$

Its splitting polytope has the maximal face

$$
\boxed{
P_{\max}=
\{(1-2t,t,t):0\le t\le\tfrac12\}.
}
$$

So Hernández's unique-maximal-point hypothesis fails.

Nevertheless, we obtain the following result.

**Theorem 1.** Let $p$ be an odd prime. Then

$$
\boxed{
[(xyz)^{p-1}]g^{p-1}
\equiv\Delta^{(p-1)/2}\pmod p.
}
\tag{1}
$$

Consequently, whenever $\Delta\ne0$ in characteristic $p$,

$$
\boxed{\operatorname{fpt}_0(g)=1.}
$$

Thus, for this family, we have an explicit coefficient-independent-in-$p$ exceptional equation\:

$$
\Delta=0.
$$

### Proof

Put $m=(p-1)/2$\. To obtain $x^{p-1}y^{p-1}z^{p-1}$ in $g^{p-1}$, we must select

$$
p-1-2j,\quad j,\quad j
$$

copies of the three monomials, respectively.

Therefore

$$
[(xyz)^{p-1}]g^{p-1}
=
\sum_{j=0}^{m}
\frac{(p-1)!}{(p-1-2j)!(j!)^2}
a^{p-1-2j}(bc)^j.
$$

Modulo $p$,

$$
\frac{(p-1)!}{(p-1-2j)!}\equiv(2j)!,
$$

so this becomes

$$
\sum_{j=0}^m
\binom{2j}{j}a^{2m-2j}(bc)^j.
$$

The elementary congruence

$$
\binom{2j}{j}\equiv(-4)^j\binom mj\pmod p
$$

now gives

$$
\sum_{j=0}^m
\binom mj a^{2m-2j}(-4bc)^j
=(a^2-4bc)^m.
$$

This proves (1). Nonvanishing implies $g^{p-1}\notin(x^p,y^p,z^p)$; Fedder's criterion gives the assertion about $F$\-purity.

### Why this strengthens the paper

Hernández's Proposition 38 constructs a polynomial $\Theta$ governing cancellation when the maximal face is not a singleton. Proposition 40 then obtains a generic-coefficient statement for each prime.

Here we have explicitly evaluated $\Theta$, modulo every odd prime, as a power of one fixed discriminant.

This yields a uniform exceptional locus, rather than a potentially different exceptional hypersurface for each characteristic.

The calculation is elementary and exact. Its publication priority remains to be checked against existing work on $F$\-pure thresholds of binomial and related hypersurfaces.

## 2\. Transfer to arbitrary higher-weight perturbations

The discriminant theorem is not restricted to weighted-homogeneous polynomials.

**Theorem 2.** Let

$$
f=a xyz+b x^2y^2+c z^2+h(x,y,z),
$$

where every monomial $x^iy^jz^k$ of $h$ satisfies

$$
i+j+2k>4.
$$

If

$$
\boxed{a^2-4bc\ne0,}
$$

then FC(3) holds for $f$\. Moreover, the hypersurface $f=0$ is of open $F$\-pure type at the origin, with log canonical threshold $1$\.

### Proof

Let $p$ be an odd prime and take $N=p-1$\.

Every monomial of $g^N$ has weighted degree $4(p-1)$\. Any term in $f^N$ involving at least one factor from $h$ has strictly greater weighted degree.

But a monomial $x^iy^jz^k$ with all three exponents at most $p-1$ has weighted degree at most

$$
i+j+2k\le4(p-1).
$$

Therefore every term involving $h$ is annihilated by the factorial functional modulo $p$\.

It follows that

$$
\begin{aligned}
\mathcal L_3(f^{p-1})
&\equiv\mathcal L_3(g^{p-1})\\
&\equiv-[x^{p-1}y^{p-1}z^{p-1}]g^{p-1}\\
&\equiv-\Delta^{(p-1)/2}\pmod p.
\end{aligned}
$$

For algebraic coefficients with $\Delta\ne0$, this is nonzero at all sufficiently good reductions. Hence infinitely many characteristic-zero factorial moments are nonzero.

For arbitrary complex coefficients, the usual finite-generation/Nullstellensatz argument excludes a counterexample while preserving $\Delta\ne0$\.

The same coefficient calculation applies in every sufficiently good positive-characteristic model, giving $F$\-purity at threshold $1$\. The standard comparison with log canonical thresholds then gives $\operatorname{lct}_0(f)=1$\.

### An explicit example

Consider

$$
f=xyz+x^2y^2+z^2+x^5+y^7z^2.
$$

Both extra monomials have weighted degree greater than $4$, and

$$
\Delta=1-4=-3.
$$

Thus

$$
\boxed{
\mathcal L_3(f^{p-1})
\equiv-(-3)^{(p-1)/2}\not\equiv0\pmod p
}
$$

for every prime $p>3$\.

This proves FC(3) for a genuinely nonhomogeneous polynomial whose highest-degree terms are not controlled by the original weighted leading face.

The argument works with **arbitrarily many additional higher-weight monomials**, not just the two displayed here.

## 3\. Exact classification of the quadratic family

When $bc\ne0$, we can strengthen Theorem 1 to an exact dichotomy\:

$$
\boxed{
\operatorname{fpt}_0(g)=
\begin{cases}
1,&a^2-4bc\ne0,\$$2mm]
\frac12,&a^2-4bc=0,
\end{cases}
}
$$

in every odd characteristic.

Indeed, when the discriminant vanishes, $g$ is the square of a polynomial of the form

$$
\sqrt b\,xy+\sqrt c\,z.
$$

That polynomial is a smooth local coordinate at the origin because $c\ne0$\. Its square has $F$\-pure threshold $1/2$\.

The same dichotomy holds for the log canonical threshold over $\mathbb C$\.

This completely describes the threshold behavior of a nonunique-maximal-face family, including its exceptional divisor. That is more precise than the generic nonvanishing statement in Proposition 40.

## 4\. Extension to arbitrary dimensions

The quadratic-discriminant argument is not special to three variables.

Partition the variables into two nonempty groups $I,J$, and put

$$
U=\prod_{i\in I}x_i,\qquad
V=\prod_{j\in J}x_j.
$$

Consider

$$
g=aUV+bU^2+cV^2.
$$

The same calculation proves

$$
\boxed{
\mathcal L_r(g^{p-1})
\equiv
(-1)^r(a^2-4bc)^{(p-1)/2}\pmod p.
}
\tag{2}
$$

We can even add arbitrary terms of higher weighted degree.

Assign weight $|J|$ to variables in $I$ and weight $|I|$ to variables in $J$\. Then $U$ and $V$ have equal weight, say $T$, and

$$
\deg_w g=2T=\sum_iw_i.
$$

If every monomial of $h$ has weight greater than $2T$, the same degree argument shows that (2) remains valid for $f=g+h$\.

**Corollary.** Over $\mathbb C$, every polynomial of this form with $a^2-4bc\ne0$ satisfies FC($r$$, for every $r\ge2$\.

This gives an arbitrary-dimensional, nonunique-splitting-polytope family, with arbitrary higher-weight perturbations.

## 5\. Further extension through elliptic curves

There is also a way to extend the quadratic example to binary cubics and quartics.

Put $U=xy$, $V=z$, and let

$$
f=q(U,V)+h(x,y,z),
$$

where $q(U,V)$ is homogeneous of degree $m$ and every monomial of $h$ has $(1,1,2)$\-weighted degree greater than $2m$\.

Then

$$
N=\frac{2(p-1)}m
$$

and the same argument gives

$$
\boxed{
\mathcal L_3(f^N)
\equiv
-[U^{p-1}V^{p-1}]q(U,V)^N\pmod p.
}
\tag{3}
$$

For $m=3$, consider the plane cubic

$$
E:\quad W^3=q(U,V).
$$

If the binary cubic $q$ is squarefree, $E$ is a smooth genus-one curve. At primes $p\equiv1\pmod3$, the coefficient in (3) is a nonzero scalar multiple of its Hasse invariant.

For $m=4$, consider the genus-one double cover

$$
E:\quad W^2=q(U,V).
$$

Here the relevant coefficient is the usual Hasse-invariant coefficient of a binary quartic.

Ordinary-reduction results for elliptic curves provide infinitely many suitable primes in both cases.

We consequently obtain the following extension, subject to the usual good-reduction and specialization arguments\:

$$
\boxed{
\begin{gathered}
q(U,V)\text{ squarefree of degree }m\in\{3,4\},\\
\deg_w h>2m
\quad\Longrightarrow\quad
\text{FC(3) holds for }q(xy,z)+h.
\end{gathered}
}
$$

These families generally have positive-dimensional maximal faces, rather than unique maximal points.

This connection belongs to an established arithmetic-geometric literature; for example, Gilad Pagi studied explicit elliptic-curve $F$\-pure thresholds in 2018.

The extension to the factorial functional is the part of interest to our program.

## 6\. Connection with our finite-window problem

This is perhaps the most useful consequence for our immediate research priority.

Fix any finite monomial support consisting of

$$
xyz,\quad x^2y^2,\quad z^2
$$

and additional monomials having $(1,1,2)$\-weight greater than $4$\.

Let $R=\mathbb Q[a,b,c,d_1,\ldots,d_t]$, and let

$$
M_n=\mathcal L_3(f^n)\in R.
$$

Our discriminant theorem proves that the simultaneous vanishing of all $M_n$ forces

$$
a^2-4bc=0.
$$

By Hilbert's basis theorem and the Nullstellensatz, there exist finite $N,K$ such that

$$
\boxed{
(a^2-4bc)^K\in(M_1,\ldots,M_N).
}
\tag{4}
$$

Unlike the earlier coefficient-product certificates, this certificate is based on a geometrically meaningful discriminant.

It remains valid even when some coefficients vanish.

### A verified sharp four-moment case

Consider

$$
f=a xyz+b x^2y^2+c z^2+d x^5.
$$

I computed $M_1,\ldots,M_4$ symbolically and performed exact Gröbner-basis elimination over $\mathbb Q$\.

The ideal

$$
I_4=(M_1,M_2,M_3,M_4)
\subset\mathbb Q[a,b,c,d]
$$

has only the origin as a common zero.

Consequently,

$$
\boxed{
M_1=M_2=M_3=M_4=0
\implies a=b=c=d=0.
}
$$

Since the four moments are homogeneous of degrees $1,2,3,4$, they form a regular sequence. In particular,

$$
(a,b,c,d)^7\subseteq I_4.
$$

The computation gives the sharper discriminant-specific information

$$
\boxed{
(a^2-4bc)^4\in I_4,
\qquad
(a^2-4bc)^3\notin I_4.
}
$$

Thus four moments suffice, and four is optimal uniformly over this four-dimensional coefficient space.

Exact SymPy verification — Frobenius and finite-window computations

The script verifies the discriminant congruence at five small primes and performs exact rational Gröbner-basis calculations for the three- and four-term supports. The general discriminant theorem is proved algebraically above, not inferred from these computations.

This supplies another successful case of our proposed $N=s$ finite-window bound, including a support with nonunique maximal decomposition.

## 7\. Assessment relative to Hernández's paper

Here is how I would classify the results.

| Result | Relationship to Hernández (2016) |
|--------|--------|
| Unique-decomposition coefficient formula | Already in Lemma 24 / Corollary 25 |
| Weighted Newton-support criterion | Application of his framework |
| Quadratic-discriminant formula | Explicit evaluation of his multidecomposition coefficient |
| Uniform exceptional locus $\Delta=0$ | Stronger than his prime-dependent generic statement for this family |
| Higher-weight perturbation theorem | Extension using the same Frobenius mechanism |
| Elliptic binary cubic/quartic families | Extension beyond unique maximality using ordinary reduction |
| Finite factorial-moment certificates | Separate result not studied in the paper |
| Sharp four-moment certificate above | Exact computational consequence for FC(3) |

The principal distinction is between strengthening the *scope of the result* and discovering a new underlying technique.

Hernández already has the general coefficient-polynomial machinery. We have identified special positive-dimensional maximal faces for which that polynomial has a particularly useful arithmetic description.

I also checked related literature. A 2025 paper by Badilla-Céspedes and León-Cardenal generalizes splitting-polytopes to nonprincipal ideals, while work on generic $F$\-pure thresholds of homogeneous polynomials addresses broader genericity questions. These are relevant priority checks before presenting the present extensions as novel results in $F$\-singularity theory.

## 8\. Recommended next mathematical target

I would now investigate the following generalization of Theorem 1.

Let $P_{\max}$ be a positive-dimensional maximal face of a splitting polytope. Its central Frobenius coefficient is a polynomial

$$
\Theta_p(\mathbf c)
=
\sum_{\substack{E\mathbf k=(p-1)\mathbf1\\
|\mathbf k|=(p-1)\beta}}
\binom{(p-1)\beta}{\mathbf k}
\mathbf c^{\mathbf k}.
$$

We want to determine when its reduction can be described by **a fixed algebraic invariant** rather than an unrelated polynomial for each prime.

Our quadratic example has the particularly strong identity

$$
\Theta_p(\mathbf c)=\Delta(\mathbf c)^{(p-1)/2}
\quad\text{in characteristic }p.
$$

In higher-dimensional cases, possible replacements include discriminants, resultants, determinants, and Hasse-invariant polynomials.

The finite-window counterpart would then be\:

$$
\boxed{
D(\mathbf c)^K\in
\langle M_1,\ldots,M_N\rangle
}
$$

for a fixed invariant $D$ defining the exceptional coefficient locus.

This unifies Hernández's splitting-polytope coefficients with our factorial-moment-ideal program.

**My assessment\:** We can meaningfully extend the paper in special cases, particularly by giving fixed exceptional loci for nonunique maximal faces. The most useful immediate new result for FC(3) is the discriminant theorem with arbitrary higher-weight perturbations, and the most promising next step is to make its finite-window certificates effective for larger supports.
