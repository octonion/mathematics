# FC(3): Merged Research Context and Continuation Record

**Project:** Three-variable Factorial Conjecture  
**Prepared for:** Christopher D. Long  
**Merged:** 8 October 2026  
**Sources:** `fc3_context_1.md` and `fc3_context_2.md`, both dated 8 October 2026  
**Purpose:** A consolidated technical handoff preserving the results, obstructions, qualifications, and alternative research directions recorded in both contexts.

> **Current status:** FC(3) is not proved. Both summaries report an audited analytic core, but the unrestricted nonflat program still has separate compact and puncture observability/trace-descent gaps. A terminating descent in the actual boundary category has not been established. The general triangle exponential-period nonvanishing theorem remains an open sufficient route to flat FC(3). The stronger all-cubic triangle theorem is a working-manuscript claim awaiting a dedicated audit.

## 0. Provenance, integrity verification, and reading contract

### 0.1 The supplied files are substantively different

The two attachments were read in full and compared as bytes, text, and mathematical content. They have different hashes, different lengths, different section structures, and substantial complementary material.

| Source key | Supplied filename | Bytes | Lines | Whitespace-delimited words |
|---|---|---:|---:|---:|
| S1 | `fc3_context_1.md` | 37,197 | 1,104 | 4,847 |
| S2 | `fc3_context_2.md` | 37,329 | 1,239 | 4,995 |

**SHA-256 fingerprints**

- **S1:** `8f4eeae323bac18e389568a8a3a47c51a0843d0486d7a1cbc581ff7ffc60e81c`
- **S2:** `13a2d73f97a68627ab647fbb8d077454a52015e0b38db9d9ded36ab37cd77495`

Both decode as UTF-8, end with a newline and a coherent concluding section, have balanced display-math delimiters, and contain no NUL bytes, Unicode replacement characters, or version-control conflict markers. These checks establish the condition of the supplied snapshots; they do not establish the history of earlier versions.

**Clobbering assessment:** neither supplied document is a copy of the other, and the substantive comparison gives no evidence that one attachment was wholly overwritten by the other. Historical partial loss or overwriting before these snapshots cannot be excluded without earlier versions or a version log. The two supplied inputs are preserved; this merge is a separate document.

The shared title and nearly equal byte counts conceal different material:

| Mainly developed in S1 | Mainly developed in S2 |
|---|---|
| Protected-packet linear algebra and full-history circuit obstruction | Protected interior/edge Morse calculations and collapsed-packet distinctions |
| Scalar-window, coefficient-insertion, detector, and Macaulay compatibility | Actual compact and puncture 1-motive constructions and their limitations |
| Homogeneous FC(3), CE, and the conditional Hamiltonian/Jacobian reduction | Protected infinity completeness and the missing full-signature bridge |
| Explicit Frobenius congruences, quadrature rigidity, and independent routes | Correspondence-descent termination and actual puncture-section analysis |

### 0.2 What was and was not verified in this merge

The verification here concerns **file integrity, substantive distinctness, coverage, and consistency of the merged account**. The referenced research manuscripts were not supplied with these two summaries and were not independently re-audited during the merge.

Consequently, status labels below are **source-attributed**. A claim marked “reported audited” means that S1 or S2 attributes it to the prior audit; it does not mean that this merge independently verifies its proof.

| Label | Meaning |
|---|---|
| **[A] Reported audited** | Retained by the 7 October end-to-end audit, according to the source summaries. |
| **[W] Working manuscript** | Reported as proved in a manuscript, without an independent verification here. |
| **[P] Provisional** | Discussion-level derivation or proposed structure, not incorporated into the audited baseline. |
| **[C] Conditional** | Requires the explicitly named extra hypotheses or bridge. |
| **[R] Reduction** | Identifies an equivalent or sufficient target without proving it. |
| **[O] Open** | Not established in this research record. |
| **[X] Failed implication** | False as stated, circular, or insufficient; the precise failure is retained. |

References such as **[S1 §7.4; S2 §12.6]** refer to sections of the original attachments, not to sections of this merge.

### 0.3 Reconciliation decisions

1. The source numbering does not establish that S2 supersedes S1. Their later work is complementary, and their preferred research priorities differ.
2. The all-cubic triangle claim and its flat-top quartic consequences remain **[W]**, despite broader “established” wording in S1's executive summary.
3. The correspondence/projector discussion is restricted to genuinely rational Hodge subvariations when those hypotheses are required.
4. Acting on an averaged compact class modulo actual punctures is distinguished from lifting a projector to the entire marked-point 1-motive.
5. Compact trace descent, puncture completeness, recovery of holomorphic data, and termination remain separate obligations.
6. For a flat top with constant $a\ne0$, the limiting quantity is $a^{-n}M_n$, or equivalently the moments after replacing $f$ by $f/a$. This corrects the omitted scaling in S2 §2.
7. The unverified “September 7” date attached to the cubic manuscripts in S2 §9.4 is not used to order them. Their filenames and stated scopes identify them.
8. Lindemann–Weierstrass, EIT, and arithmetic-specialization assertions retain their algebraic-coefficient hypotheses. The summaries do not supply the full reduction from arbitrary complex counterexamples to algebraic coefficients; individual asymptotic conclusions must not be broadened silently.

## 1. Executive mathematical status

### 1.1 Surviving baseline

Both summaries report the following **[A]** package:

- the exact radial pole-plus-logarithm kernel at every finite nonzero diagonal;
- positive simplex minimax for every nonzero leading restriction;
- the corrected aggregate thimble-leaf identity;
- softness of the moving terminal history after resolution;
- transport of negative Nilsson coefficients and exponent-zero logarithmic coefficients;
- restricted face descent **after** zero compact variation is known;
- local puncture observability under the stated cyclicity and formal/Stokes hypotheses.

They also report a local silent $A_3$ block disproving universal visibility by one canonical amplitude.

### 1.2 Special cases in working manuscripts

The recorded **[W]** cases include vertex dominance, an explicit pure-power-dominance open set, projectively affine nonflat leading forms, flat affine defects, quadratic triangle phases, and a stronger claimed all-cubic triangle theorem.

The quadratic and cubic triangle results are not part of the shared nonflat end-to-end audit. The stronger cubic relation-row exclusion particularly needs an adversarial audit before its consequences are treated as settled input.

### 1.3 The unresolved nonflat problem has several components

Let $M_\Delta$ be the compact Gauss–Manin module generated by the simplex attachment at the first positive critical level, with the intended quotient by actual face, principal, and puncture contributions. Let

$$
\Omega=du\wedge dv,\qquad
\alpha=E(t)\frac{\Omega}{dA}.
$$

The principal compact target is schematically

$$
\boxed{
(\mathscr D\cdot\alpha)^\perp\cap M_\Delta
=M_{\Delta,\mathrm{tr}}.
}
$$

Here the right side must be defined by **actual relative** trace/pullback operations compatible with the simplex extension, fixed faces, actual punctures, and the polynomial/kernel data required for the intended reduction. Calling a silent Jacobian factor a “trace factor” does not establish those properties.

Three additional issues remain:

- **Punctures:** the actual infinity normal functions need not be principal, constant, or detected by the singular coefficients currently controlled.
- **Holomorphic history:** moment vanishing does not yet force the complete puncture realization or all holomorphic normal-function periods to vanish.
- **Termination:** a correspondence reduction need not lower polynomial degree; a strictly decreasing complexity and preservation of the problem must be proved.

The compact quotient formulation is not a license to discard unresolved actual puncture data.

### 1.4 The separate flat target

The sufficient flat target is

$$
\boxed{
\int_\Delta e^{q(u,v)}\,du\,dv\ne0
\quad\text{for every }q\in\overline{\mathbf Q}[u,v].
}
\tag{T}
$$

Unrestricted degree is open in this record. Functional period completeness does not by itself establish this numerical nonvanishing.

## 2. Problem and normalization

**Sources:** [S1 §1, §10; S2 §1].

Define

$$
\mathcal L_3(x^ay^bz^c)=a!\,b!\,c!.
$$

FC(3) asserts

$$
\mathcal L_3(f^n)=0\quad(n\ge1)
\quad\Longrightarrow\quad f=0,
\qquad f\in\mathbf C[x,y,z].
$$

For the nonconstant case write

$$
f=f_D+f_{D-1}+\cdots+f_0,\qquad D\ge1,
$$

where each $f_j$ is homogeneous of degree $j$. Put

$$
t=(u,v),\quad t_3=1-u-v,\quad
\Delta=\{u,v\ge0,\ u+v\le1\}.
$$

Under $(x,y,z)=r(u,v,t_3)$ the Jacobian is $r^2$, and

$$
P(t,r)=f(ru,rv,rt_3)=\sum_{j=0}^D A_j(t)r^{D-j},
\quad
A=A_0=f_D(u,v,t_3),\quad
A_1=f_{D-1}(u,v,t_3).
$$

Write $R=x+y+z$ when referring to the polynomial sum of the original variables. The top is **flat** precisely when

$$
A\equiv a\ne0,\qquad f_D=aR^D.
$$

Normalize

$$
M_n=\frac{\mathcal L_3(f^n)}{\Gamma(Dn+3)},\qquad
m_n(t)=\frac1{\Gamma(Dn+3)}
\int_0^\infty e^{-r}r^2P(t,r)^n\,dr.
$$

Then

$$
M_n=\int_\Delta m_n(t)\,du\,dv,\qquad M_0=\frac12.
$$

The source asymptotic is uniform on compact sets avoiding $A=0$:

$$
m_n(t)=A(t)^n\left(
\exp\!\left(\frac{A_1(t)}{DA(t)}\right)+o(1)
\right).
$$

A global compact-set bound has the form

$$
|m_n(t)|\le C(|A(t)|+\varepsilon)^n.
$$

Set

$$
E(t)=\exp\!\left(\frac{A_1(t)}{DA(t)}\right).
$$

The transform

$$
\widehat G(w)=\sum_{n\ge0}M_nw^{-n-1}
$$

satisfies, under vanishing of every positive moment,

$$
\widehat G(w)=\frac1{2w}
$$

near infinity and on analytic continuation.

For a flat top $A=a$ the correctly scaled limit is

$$
\boxed{
a^{-n}M_n\longrightarrow
\int_\Delta
\exp\!\left(\frac{A_1(t)}{Da}\right)\,du\,dv.
}
$$

Equivalently, scale $f$ by $a^{-1}$ first.

## 3. Exact radial kernel and finite transport

### 3.1 Root filter and radial transform [A]

**Sources:** [S1 §5.1–§5.2; S2 §3].

Let

$$
E_{D,3}(z)=\sum_{n\ge0}\frac{z^n}{\Gamma(Dn+3)},
\qquad \omega=e^{2\pi i/D}.
$$

The exact root filter is

$$
E_{D,3}(X^D)
=\frac1{DX^2}\sum_{k=0}^{D-1}\omega^{-2k}e^{\omega^kX}
-C_{D,2}(X),
$$

where

$$
C_{1,2}(X)=\frac{1+X}{X^2},\qquad
C_{2,2}(X)=\frac1{X^2},\qquad
C_{D,2}=0\quad(D\ge3).
$$

For sufficiently large $|w|$,

$$
\widehat G(w)=\int_\Delta\mathcal C(w,t)\,du\wedge dv,
\qquad
\mathcal C(w,t)=\frac1w\int_0^\infty
e^{-r}r^2E_{D,3}(P(t,r)/w)\,dr.
$$

### 3.2 Exterior inverse and the full coefficient sequence [A]

On a simply connected subset of $A\ne0$, choose

$$
\Phi_t(r)=\left(\frac{P(t,r)}{A(t)}\right)^{1/D}
=r+\frac{A_1(t)}{DA(t)}+O(r^{-1}),
$$

and let $r=\chi(t,Y)$ be its exterior inverse. Define

$$
F(t,Y)
=e^{Y-\chi(t,Y)}
\frac{\chi(t,Y)^2\partial_Y\chi(t,Y)}{Y^2}
=\sum_{m\ge0}F_m(t)Y^{-m}.
$$

Then

$$
F_0(t)=E(t).
$$

This definition, supplied explicitly by S2, fixes the meaning of the $F_m$ used throughout S1.

### 3.3 Exact local pole-plus-logarithm kernel [A]

On the root cover

$$
\mathscr X=\{(w,t,\rho):w\ne0,\ A(t)\ne0,\ \rho^D=A(t)/w\},
$$

near a finite nonzero diagonal $w=A(t)$,

$$
\mathcal C(w,t)
=\frac{E(t)}{w-A(t)}
+\mathscr B(w,t,\rho)\log(w-A(t))
+H_{\mathrm{ker}}(w,t,\rho),
$$

where $H_{\mathrm{ker}}$ is locally holomorphic and

$$
\mathscr B(w,t,\rho)
=\frac{\rho^{D-2}}{DA(t)}
\sum_{m\ge1}
\frac{(-1)^mF_m(t)}{(m-1)!}(1-\rho)^{m-1}.
$$

The series is normally convergent on compact subsets of the root cover. The pole residue is exactly $F_0=E$; all lower homogeneous layers remain in the complete $F_m$ sequence. No asymptotic truncation of those layers occurs here.

### 3.4 Relative chain invariance and positive minimax

**Sources:** [S1 §4.1, §5.3; S2 §4].

Relative chain invariance is reported **proved in S1 §4.1**; the positive minimax theorem is explicitly part of the shared **[A]** package. These are different source-status attributions.

Let

$$
L=L_1\cup L_2\cup L_3,\qquad
L_1=\{u=0\},\quad L_2=\{v=0\},\quad L_3=\{1-u-v=0\}.
$$

For compact two-chains homologous to $\Delta$ relative to $L$,

$$
M_n=\int_{\Delta'}m_n\,du\wedge dv.
$$

The form is a closed holomorphic two-form and restricts to zero on each complex face curve.

For nonzero $A$, define

$$
m(A)=
\inf_{[\Gamma]=[\Delta]}
\sup_{x\in\operatorname{supp}\Gamma}|A(x)|,
$$

over compact relative two-cycles in $(\mathbf C^2,L)$. The reported audited theorem is

$$
\boxed{m(A)>0.}
$$

This has **no exception** when $uv(1-u-v)$ divides $A$. The older proposed zero-minimax divisibility sector is superseded.

The reported proof compactifies and resolves the pencil. Representing the simplex in arbitrarily small tubes around the zero fibre would force its face-boundary generator both to survive and to bound in a regular neighborhood of that fibre.

Positivity gives a positive first supporting modulus. It does not prove visibility there, exclude nonzero-phase critical phenomena at infinity, or settle the puncture problem.

### 3.5 Corrected aggregate leaf identity [A]

**Sources:** [S1 §5.4; S2 §5.1].

Choose a Gelfand–Leray form $\eta$ with

$$
dA\wedge\eta=\Omega.
$$

For a fixed arm from a finite nonzero critical value $\lambda$ and a relative thimble $\Theta_\lambda$, let

$$
\sigma_s=\Theta_\lambda\cap\{A=s\},\qquad
p_\lambda(s)=\int_{\sigma_s}E(t)\eta_s,
$$

and

$$
b_\lambda(w,s)=
\int_{\sigma_s}\mathscr B(w,t,\rho)\eta_s.
$$

When the continued transform is the relevant thimble contribution plus terms holomorphic across the arm, rationality forces

$$
\boxed{
\Lambda_\lambda(w)
=p_\lambda(w)+\int_\lambda^w b_\lambda(w,s)\,ds
\equiv0.
}
$$

At a tied critical value this concerns the signed aggregate sharing the arm. It does not separate individual critical points.

### 3.6 Moving-history softness and the precise transport limit [A]

**Sources:** [S1 §5.5–§5.6; S2 §5.2–§5.3].

After resolution and finite ramification at a finite nonzero terminal value,

$$
Q_{\mathrm{mov}}(\lambda+s)
=\sum_{\alpha>0}\sum_k
s^\alpha(\log s)^k h_{\alpha,k}(s^{1/N}),
$$

with holomorphic $h_{\alpha,k}$. It has neither a negative Nilsson exponent nor an exponent-zero logarithm.

However,

$$
Q_{\mathrm{hist}}=H_{\mathrm{hist}}+Q_{\mathrm{mov}},
$$

where $H_{\mathrm{hist}}$ is a retained fixed holomorphic germ from continuation. Consequently moment vanishing forces:

- all negative Nilsson coefficients of the relevant pole period to vanish;
- exponent-zero logarithmic coefficients to vanish.

It does **not** force the constant or positive integral-power holomorphic coefficients to vanish: $H_{\mathrm{hist}}$ can cancel them. These controlled negative/logarithmic coefficients are called the **protected signature** below. No claim of its completeness is implicit in that name.

### 3.7 A nonzero monodromy-stable silent block [A]

**Sources:** [S1 §5.7; S2 §6].

For

$$
\phi(u,v)=u^4+v^2,\qquad \zeta=i,
$$

the source product thimbles have periods

$$
\int_{\Theta_j}e^{-\tau\phi}\,du\wedge dv
=C\tau^{-3/4}(\zeta^{j+1}-\zeta^j),
\qquad C\ne0.
$$

Hence

$$
\int_{\Theta_0+\Theta_2}e^{-\tau\phi}\,du\wedge dv=0,
$$

although $\Theta_0+\Theta_2$ is a nonzero integral vanishing class spanning a monodromy-stable line.

Thus nonzero incidence and rooted Picard–Lefschetz generation do not imply observation by the canonical factorial covector. A fixed-part theorem cannot turn an arbitrary silent nontrivial simple factor into a trivial one.

## 4. The actual face system and punctures

### 4.1 Relative face sequence and conditional face descent [A/C]

**Sources:** [S1 §5.8; S2 §7].

For the resolved smooth proper curve family

$$
\bar\pi:\bar{\mathcal C}\longrightarrow S,
$$

let $B$ be the finite étale divisor of intersections with the three actual face lines. The relative homology sequence is

$$
0\longrightarrow R_1\bar\pi_*\mathbf Q
\longrightarrow R_1\bar\pi_*(\bar{\mathcal C},B;\mathbf Q)
\longrightarrow
\ker(\mathbf Q[B]\xrightarrow{\deg}\mathbf Q)
\longrightarrow0.
$$

After averaging finite face-point permutation monodromy, the boundary has the form

$$
b=\sum_{i=1}^3c_iT_i,\qquad
\sum_i c_i\deg T_i=0,
$$

with $T_i$ complete edge-trace divisors. Suitable integer multiples of the coefficients enter a coordinate-ratio function

$$
h=\ell_1^{m_1}\ell_2^{m_2}\ell_3^{m_3}Z^{-s}.
$$

Its divisor makes the face boundary principal **modulo the actual puncture lattice at infinity**.

The retained simplex-normal-function/face-descent result says: if the averaged simplex variation already has zero projection to a simple compact factor $W$, then after finite base change the projected relative class is represented by complete edge-trace and principal coordinate-ratio classes, modulo actual punctures.

**Zero compact variation is a hypothesis, not a conclusion of face descent.**

### 4.2 Actual punctures and the surviving local results [A]

**Sources:** [S1 §5.9; S2 §8].

After finite base change, label the actual punctures $P_1,\ldots,P_r$ and put

$$
\mathcal P_\infty
=\ker\!\left(\mathbf Q[P_1,\ldots,P_r]
\xrightarrow{\deg}\mathbf Q\right).
$$

For complete local formal/Stokes blocks, the sources retain:

1. Separation of distinct formal exponential factors, fractional powers, and logarithmic degrees.
2. Detection of every nonzero rapid-decay vector in a simple block when the cyclic de Rham class has a nonzero projection to its dual.
3. Capping of small puncture loops when the twisted form extends holomorphically.
4. Local twisted exactness when the local twisted de Rham class and all required Stokes gluing constants vanish.

These local facts do not classify the global puncture normal functions.

### 4.3 Why the old global puncture equality failed [X]

The attempted equality was

$$
\ker\Sigma_\infty
=\mathcal C_{\mathrm{cap}}
+\mathcal C_{\mathrm{tex}}
+\mathcal C_{\mathrm{tr}}.
$$

Two gaps remain:

- A degree-zero combination of actual puncture sections can have nonzero Abel–Jacobi image in the compact Jacobian.
- Principalization by auxiliary moving divisors,
  $ND_\infty+E_1-E_0=\operatorname{div}(h)$,
  introduces endpoints outside the actual three-face/puncture category.

Finite permutation monodromy of puncture labels does not make their normal function principal or constant. The candidate actual puncture trace 1-motive in §7.5 is a proposed replacement for this failed principalization, not a proof of the old equality.

## 5. Working special cases and their scope

**Sources:** [S1 §3–§4; S2 §9]. All results in this section are **[W]**, subject to their manuscript hypotheses and the source caveats.

### 5.1 Vertex dominance

Suppose an admissible chain has $m=\sup|A|>0$ attained only at specified vertices, with inward decay conditions. In the source slope notation,

$$
\frac{n^2M_n}{m^n}
-
\sum_v\kappa_v\left(\frac{A(v)}m\right)^n
\longrightarrow0,
$$

where

$$
\kappa_v
=\frac{A(v)^2}{\alpha'_v\alpha''_v}
\exp\!\left(\frac{A_1(v)}{DA(v)}\right).
$$

A unique dominant vertex gives eventual nonvanishing. Several dominant vertices give infinitely many nonzero moments when coefficients grouped at equal dominant phase values do not cancel.

An explicit open set in every degree is reported when one pure-power coefficient dominates in multinomial scale:

$$
|c_{abc}|
\le\rho\,\frac{D!}{a!b!c!}|c_{D00}|,
\qquad \rho<1,
$$

for all other top-degree coefficients. The conclusion is eventual nonvanishing regardless of lower homogeneous layers.

**Manuscript:** `fc3_progress_note.tex`.

### 5.2 Projectively affine nonflat leading forms

For

$$
f_D=R^{D-1}\ell,\qquad \ell\not\parallel R,
$$

the stronger cubic/nonflat manuscript reports a nonzero positive factorial moment. For algebraic coefficients, S1 reports that every sufficiently large block of three consecutive indices contains a nonzero moment.

The argument separates isolated maximal vertices from a tied maximal edge. In the source edge coordinates, the tied-edge limit is

$$
\lim_{m\to\infty}m a^{-m}M_m
=\frac1{1-b/a}
\int_0^1
\exp\!\left(\frac{B(s,1-s,0)}{Da}\right)\,ds,
$$

where $a$ is the common edge value, $b$ the remaining vertex value, and $B$ denotes the next homogeneous layer. The one-dimensional EIT is used in this edge case for algebraic coefficients.

This does not handle leading restrictions of projective degree at least two.

**Manuscript:** `FC3_cubic_relation_exclusion_and_nonflat_progress.tex`, separate nonflat-leading analysis.

### 5.3 Flat affine defects

For

$$
f_D=aR^D,\qquad
f_{D-1}=(b_1x+b_2y+b_3z)R^{D-2},
$$

the next projective layer is affine. After normalizing $a=1$, the limiting integral is the second divided difference of the exponential at the vertex values. The source uses Lindemann–Weierstrass in the algebraic setting to show it is nonzero.

The note reports infinitely many nonzero factorial moments and includes the flat case of degree at most two; constant and degree-one cases are handled directly.

**Manuscript:** `fc3_progress_note.tex`, “Flat, affine second layer.”

### 5.4 Quadratic triangle nonvanishing

The quadratic note states that for $\deg q\le2$ with algebraic coefficients and $\xi\in\overline{\mathbf Q}^{\times}$,

$$
J_q(\xi)=\int_\Delta e^{\xi q(u,v)}\,du\,dv\ne0.
$$

For $\deg q=2$ the value is reported transcendental. Recorded consequences include:

- flat-top ternary cubics;
- flat-top polynomials with quadratic first projective defect;
- homogeneous families $f=R^{D-2}Q_2(x,y,z)$, including homogeneous ternary quadratics.

**Manuscript:** `FC3_quadratic_triangle_progress.tex/pdf`.

### 5.5 The two cubic manuscripts must remain distinct

The **earlier special-class note**, `FC3_cubic_triangle_progress.tex/pdf`, covers:

- centered homogeneous binary cubics, including repeated factors;
- cubics in one affine coordinate, with an optional transverse affine term;
- the mixed barycentric phase $c+a\,uv(1-u-v)$.

It explicitly leaves arbitrary cubics unresolved.

The **stronger relation-row note**, `FC3_cubic_relation_exclusion_and_nonflat_progress.tex/pdf`, claims

$$
\int_\Delta e^{\xi q(u,v)}\,du\,dv\ne0
$$

for every algebraic cubic $q$ and nonzero algebraic $\xi$, including algebraic affine triangles, degenerations, and critical-value collisions.

Its reported ingredients are explicit interior and edge differential systems, formal lattices for three elliptic normal forms, Beukers lifting, and Cauchy-transform elimination of a Laurent remainder.

Claimed consequences include every flat-top ternary quartic and, for $D\ge4$, the family

$$
f=aR^D+R^{D-4}Q_3+g,\qquad
a\ne0,\quad \deg g\le D-2,
$$

where $Q_3$ is homogeneous cubic.

**Audit requirement:** the full relation-row/formal-lattice exclusion must receive a dedicated adversarial audit. The earlier note does not establish the stronger theorem, and this merge does not upgrade its status.

### 5.6 General flat reduction remains open [R/O]

After leading-constant normalization, the first limit is a triangle exponential period with phase $A_1/D$. A theorem covering every algebraic polynomial phase would settle this sufficient flat reduction. The source record contains degree-two working results, a stronger degree-three working claim, and special families; it does not establish unrestricted-degree (T).

Higher asymptotic coefficients provide a separate possible route if the first limiting period vanishes; see §12.5.

## 6. Protected Picard–Lefschetz packets and their limits

### 6.1 Motivation and protected Morse calculations [P]

**Sources:** [S1 §7; S2 §10].

The manuscript `elliptic-curves-cm-modularity.tex` motivated a local/global strategy: a protected Steinberg place detects an exceptional global class in a local direction excluded by the deformation condition.

The proposed FC(3) analogue starts from explicit local periods:

- At an interior Morse point with $A-\lambda=xy$ and $\Omega=h(x,y)\,dx\wedge dy$, a source local formula is
  $$
  \int_{\delta_s}E\,\frac{\Omega}{dA}
  =-2\pi i\,E(p)h(p)+O(s^{1/2}),
  $$
  with nonzero leading coefficient.
- At an edge Morse point with $A-\lambda=n+s^2$, the relative vanishing-arc period has order $c\sqrt\varepsilon$, with $c\ne0$.

These local calculations motivate the claim that a factorial-silent factor cannot carry the corresponding protected rank-one variation. They remain provisional in this record. A separated, tame, stratified-Morse compact sector might be accessible after proving the missing deformation/incidence theorem with corners. No generic nonflat theorem is thereby established.

### 6.2 Picard–Lefschetz centralizer lemma [P]

**Source:** [S1 §7.1].

If vanishing vectors $\nu_i$ span a symplectic space and $T_i$ are their transvections, an endomorphism commuting with every $T_i$ acts by a scalar on each connected component of the intersection graph. An idempotent is consequently a projector onto a union of components.

This is a working linear-algebra derivation explaining why disconnected PL components can support projector/silent factors. It is not actual boundary descent.

### 6.3 One protected subgroup does not suffice [X]

**Source:** [S1 §7.2].

For the simplex relative cocycle,

$$
(T_i-I)\gamma=a_i\nu_i.
$$

In the source setting its restriction to $\langle T_i\rangle$ is cohomologically trivial because this value lies in $(T_i-I)W$. With a nontrivial Kummer twist, $qT_i-I$ can be invertible, making the local $H^1$ vanish.

Thus the modularity argument's single protected place does not transplant literally.

### 6.4 Protected packets detect extension classes [P]

**Source:** [S1 §7.3, §7.6].

For a cocycle $c$ on an $n$-dimensional module generated by $g_i$, define affine splitting sets

$$
\mathcal A_i(c)=\{w:c(g_i)=(g_i-I)w\}.
$$

The class splits exactly when these sets have a common point. A nonsplit class is detected by a packet of at most $n+1$ generators; if some $g_i-I$ is invertible, at most two suffice. S1 records this as valid finite-dimensional linear algebra.

In the untwisted PL case, minimal inconsistent packets are circuits among vanishing vectors. This detects an extension class. The class may still lie in

$$
(\mathscr D\cdot\alpha)^\perp.
$$

On a simple factor where the observation covector is nonzero, differential cyclicity can recover the factor. Packet nontriviality does not establish that nonzero projection.

### 6.5 Three different circuit failures [X]

**Sources:** [S1 §7.4; S2 §12.6–§12.7].

**Retained history:** a circuit $\sum_i r_i\nu_i=0$ creates a middle-dimensional relation cycle $Z_r$; it does not make the swept thimbles a boundary. The retained history is

$$
\sum_i r_iH_i(w)=\langle[\beta_w],Z_r\rangle.
$$

This may be a genuine nonzero period. A normalization that closes the histories also closes the corresponding pole term and does not expose the desired circuit invariant.

**Collapsed monodromy:** a nonzero circuit invariant for separated morsified loops may collapse to zero for the actual one-parameter monodromy. The latter extension class lies in

$$
H/(T-I)H.
$$

**Prescribed scalar observation:** even a nonzero collapsed class is detected only by some invariant dual covector, not necessarily by the factorial cyclic covector.

These failures are related but distinct. A future simultaneous-arm theorem must address them, not assume their cancellation.

### 6.6 Rational-surface reduction loses deck-character data [X]

**Source:** [S1 §7.5].

Only the deck-invariant root sum of logarithmic history descends from the radial root cover over $A\ne0$. The actual retained history has nontrivial deck-character components, killed by that pushforward. Even the descended form need not extend across $A=0$ or infinity.

The root cover may carry genuine positive-genus middle homology. Therefore the full retained history does not factor through ordinary $H_2(X,L)$ of the rational resolved base surface. A Néron–Severi calculation or base-surface invariant-cycle argument cannot silently remove it.

### 6.7 “Killed by every elementary variation” is not the needed theorem [X]

**Source:** [S2 §12.8–§12.9].

Vanishing cycles spanning the full vanishing space already constrain nonzero quotients. Being killed by every PL operator, being invisible to one covector, and arising from scalar composition are different conditions.

Factorial silence does not imply that a phase is imprimitive or that $A=P(B)$. The degenerate-packet problem survives elementary morsification visibility.

## 7. Correspondences, compact classes, and actual 1-motives

### 7.1 The safe correspondence-level statement [P/C]

**Sources:** [S1 §8; S2 §11.1].

Put

$$
\mathcal C_\alpha=\mathscr D\cdot\alpha,\qquad
K_\alpha=\operatorname{Ann}(\mathcal C_\alpha).
$$

For **rational polarizable weight-one Hodge subvariations** contained in $K_\alpha$, the discussion proposes realizing Hodge projectors, up to isogeny, by homomorphisms of relative Jacobians and algebraic divisor correspondences. In that restricted sense the proposed description is

$$
K_\alpha^{\mathrm{VHS}}
=\{\text{weight-one correspondence factors annihilating }\mathcal C_\alpha\}.
$$

After normalizing irreducible supports, a divisor correspondence acts as a finite sum of pullback–trace maps.

Audit obligations remain:

- prove that each relevant silent factor is a rational Hodge subvariation, not merely a flat subsystem;
- prove relative algebraicity of the projector over the needed base;
- handle repeated isotypic factors and their multiplicities;
- establish compatibility with the actual relative extension.

The correspondence description alone does not prove the main FC(3) annihilator theorem.

### 7.2 Correspondence, quotient pencil, and polynomial phase are different

**Sources:** [S1 §8.2–§8.3; S2 §11.2, §12.9, §12.11].

A Jacobian correspondence need not:

- lift to the marked simplex normal function or preserve its three faces;
- preserve polynomial twisted-de Rham representatives;
- be the graph of a finite map of curve pencils;
- yield a lower-degree phase or scalar composition $A=P(B)$;
- preserve all lower homogeneous layers.

A curve may map birationally into a proper abelian quotient of its Jacobian, so a general “lift or lower-degree curve contraction” dichotomy has a third possibility. A special plane-pencil theorem is needed if that alternative is to be excluded.

Moreover, $\alpha$ uses only $F_0=E$, whereas the full radial polynomial is encoded by all $F_m$. Annihilating $\mathscr D\alpha$ does not establish descent of the complete kernel.

### 7.3 Full marked-point lift criterion

**Source:** [S1 §8.2].

For a marked Picard 1-motive $[F_B\xrightarrow{u}J]$, a compact projector $e$ lifts only with a compatible boundary-lattice action $e_B$ satisfying

$$
\boxed{e\circ u=u\circ e_B.}
$$

Silence of the de Rham covector imposes no such square. A canonical lift preserving the full marked lattice is not established.

### 7.4 Acting on an averaged compact class is a weaker proposal [P/C]

**Sources:** [S2 §11.3, §12.10], qualified by [S1 §7.5, §8.2].

After averaging the actual face boundary and removing a principal contribution modulo actual punctures, S2 proposes a compact class

$$
x=\tau_0-\eta_b.
$$

A compact projector can act on such a compact representative without adding face divisors. This is weaker than a canonical lift to the original marked 1-motive. Choice-independence, compatibility with the entire boundary lattice, and the puncture contribution still need proof.

For a simple factor $W$, the proposed variation dichotomy is:

- if $e(gx-x)=0$ for every monodromy element $g$, then $e(x)$ is invariant;
- otherwise the variation orbit spans $W$.

The further claim that the invariant branch vanishes invokes global invariant cycles in the rational-total-surface setting. Its hypotheses must be checked after the actual base changes and quotients. Rationality of the base surface is not an argument that nontrivial root-cover characters vanish.

Calling the second branch a “trace factor” is justified, at most, at the provisional algebraic-correspondence level. It does not establish lower-degree phase descent or solve the compact normal-function problem.

### 7.5 Candidate actual puncture trace 1-motive [P/C]

**Source:** [S2 §11.4].

Let

$$
u_\infty:\mathcal P_\infty\longrightarrow\mathcal J
$$

be the Abel–Jacobi map. Assuming a properly defined silent compact correspondence part $\mathcal J_{\mathrm{tr}}$, set

$$
\mathcal P_{\mathrm{tr}}
=u_\infty^{-1}(\mathcal J_{\mathrm{tr}}).
$$

Then

$$
[\mathcal P_{\mathrm{tr}}\longrightarrow\mathcal J_{\mathrm{tr}}]
$$

is the proposed actual-puncture trace sub-1-motive.

A nonprincipal, nonzero puncture normal function need not be killed; the desired theorem would place an invisible one inside this actual trace object.

**Critical conditionality:** the discussion's classification assumes control of the **full** puncture realization: formal/Stokes data and all scalar normal-function periods against the full differential orbit. Vanishing factorial moments currently supplies only the protected negative/logarithmic coefficients. It does not supply those full holomorphic periods.

Defining $\mathcal P_{\mathrm{tr}}$ does not prove that the protected-signature kernel equals it.

### 7.6 Lower-degree descent may be avoidable, but termination is open

**Sources:** [S1 §6, §8.3; S2 §12.12, §13.D].

Proper lower-degree phase descent would give a convenient induction. A weaker actual relative correspondence decomposition might suffice, provided it preserves the required moment/period problem and strictly lowers a specified complexity.

Candidate complexities include compact rank, Jacobian dimension, genus, number of simple isogeny constituents, or multiplicity within an isotypic block. None is established here as a decreasing invariant for the required operations.

The weaker route is therefore a research possibility, not a proved substitute for phase descent.

## 8. Scalar windows, coefficient insertions, and finite detectors

**Source:** [S1 §9], complemented by [S2 §15.1].

This companion FC(2)/Strong Factorial work clarifies which additional observations are actually accessible from the original moment equations.

### 8.1 Exact insertion identities [W]

Polynomial coefficient insertions have exact radial kernels with their own pole, logarithm, and retained history. In the source insertion notation,

$$
\partial_{\mathbf c}^{\nu}\widehat G
=(-1)^{|\nu|}\partial_w^{|\nu|}
\widehat G_{Q_\nu;\,|\nu|D}.
$$

The precise normalization and inserted polynomial $Q_\nu$ must be taken from the companion manuscript. The identity does not authorize setting its left side to zero from vanishing at a single coefficient tuple.

### 8.2 Finite critical detector [W]

A discriminant-normalized insertion gives a triangular nondegenerate residue pairing against polynomial adjoint weights of degree below the support size. This is a useful detector once its input identities are available.

### 8.3 The missing scalar-window bridge [O]

The original scalar zero window does not automatically imply vanishing of the inverse-derivative dual residue. Compressed adjoint equations, Euler identities, and radial identities are insufficient: the source records an explicit cubic example satisfying those compressed conditions while the detector residue is nonzero.

Coefficient derivatives require justified directions, such as tangent directions to an actual algebraic counterexample locus, or independently established higher-order compatibility. Arbitrary coefficient derivatives cannot be inferred from the scalar zero window.

### 8.4 Localized ideal formulation [W/R]

On a fixed critical-incidence chart, the missing implication is expressed by a finite localized polynomial-ideal certificate

$$
g^N\in
I_{\mathrm{mom}}
+I_{\mathrm{incidence}}
+I_{\mathrm{adjoint}}
+I_{\mathrm{jets}}.
$$

A rational Macaulay certificate handles one fixed homogeneous cubic window, powers $5$–$8$. It is not an all-index theorem.

**Companion sources:**

- `fc2_coefficient_transport_extension.tex/pdf`
- `finite_adjoint_detector_compatibility.tex/pdf`
- `full_scalar_window_dual_residue.tex/pdf`

### 8.5 The complete $F_m$ window is promising but not yet accessible [O]

The exact logarithmic kernel contains all

$$
F_m(t)\frac{\Omega}{dA}.
$$

Repeated $w$-derivatives, coefficient extractions, or other identities might expose a larger differential module than that generated by $F_0$. A valid argument must derive those observations from the original equations, retaining histories. Merely seeing amplitudes inside the kernel does not prove that they can be inserted independently.

## 9. Homogeneous FC(3) and CE

### 9.1 The homogeneous core [R]

**Source:** [S1 §10].

For homogeneous $f=f_D$,

$$
\frac{\mathcal L_3(f^n)}{\Gamma(Dn+3)}
=\int_\Delta A(u,v)^n\,du\,dv.
$$

The homogeneous target is

$$
\int_\Delta A^n\,du\,dv=0\quad(n\ge1)
\quad\Longrightarrow\quad A=0.
\tag{HFC3}
$$

Vanishing is equivalently

$$
F_A(z)=\int_\Delta e^{zA}\,du\,dv\equiv\frac12,
$$

or

$$
\int_\Delta\frac{du\,dv}{w-A(u,v)}=\frac1{2w}
$$

near infinity and on continuation. This removes lower-layer histories while retaining the essential scalar-observability problem.

### 9.2 Proposed complex-phase boundary-collapse theorem [O]

**Source:** [S1 §11].

CE proposes that $F_A\equiv1/2$ forces either a polynomial primitive,

$$
A\,du\wedge dv=da\wedge dA
$$

modulo the actual faces, or a proper phase-preserving pullback/trace presentation.

In the exact branch, Stokes gives

$$
\sum_{e\subset\partial\Delta}\int_e e^{zA}a\,dA=0.
$$

This is a relation among compact polynomial-line exponential periods to which the EIT Papers II–III machinery could then be applied.

The existence of the primitive or an appropriate trace presentation is the missing assertion.

### 9.3 Why real-phase and categorical results do not prove CE

The real-phase denominator-free argument in the referenced Paper IV uses a density on intervals. A genuinely complex-valued phase on a real two-chain can push area to a two-dimensional region of the complex plane. Vanishing holomorphic moments do not force that measure to vanish, and the same one-dimensional Cauchy-jump argument is unavailable.

Relative exponential Nori–Ayoub completeness gives categorical/motivic origin to a functional relation. It does not automatically express that relation by elementary pullback, trace, and twisted Stokes in the actual polynomial lattice with its three fixed faces.

### 9.4 The differential-module reduction leaves a silent factor [R]

In the source relative twisted de Rham setup, let $\mathcal H_A$ be generated by $[\Omega]$, with

$$
d_z=d+z\,dA\wedge.
$$

Over the differential base field $K$ used for that module, the source consequence of the constant period is a trivial rank-one quotient

$$
0\longrightarrow\mathcal N_A
\longrightarrow\mathcal H_A
\longrightarrow\mathbf1
\longrightarrow0,
\qquad
\mathcal N_A=K[\partial_z][A\Omega].
$$

This does not imply $\mathcal N_A=0$. Even a split trivial quotient can coexist with a nontrivial silent factor.

The missing actual-lattice assertion is that $\mathcal N_A$ belongs to the actual face/trace submodule. This is why CE currently reformulates rather than removes the cyclicity/trace obstruction.

### 9.5 Conditional Laurent collapse and the Jacobian connection [C]

Suppose actual lattice vanishing supplies a Laurent-polynomial one-form $\beta(z)$ such that

$$
(d+z\,dA\wedge)\beta=A\,du\wedge dv,
\qquad
\gcd(A_u,A_v)=1.
$$

The source degree-elimination argument then gives a polynomial $a$ with

$$
A\,du\wedge dv=da\wedge dA,
\qquad
J(a,A)=a_uA_v-a_vA_u=A.
$$

If $A$ is irreducible, the source further obtains $a-c=AB$ and hence

$$
J(B,A)=1.
$$

The hypotheses supplying the Laurent primitive and preserving the actual lattice are essential. This conditional branch touches the planar Jacobian problem; it does not prove CE or the Jacobian conjecture.

## 10. Precise open theorem targets

**Sources:** [S1 §6, §11; S2 §13, §16].

### Target I: actual-relative compact annihilator [O]

Prove

$$
(\mathscr D\cdot\alpha)^\perp\cap M_\Delta
=M_{\Delta,\mathrm{tr}},
$$

with $M_{\Delta,\mathrm{tr}}$ defined through algebraic operations that act on the actual averaged simplex relative system and preserve the fixed-face boundary modulo actual punctures.

A useful formulation would give, on each simple compact factor, either nonzero cyclic observation or a genuine compatible reduction. Preservation of the polynomial representative and complete lower-layer data must be addressed wherever the reduction uses them.

### Target II: protected infinity completeness [O]

Let $\mathcal M_\infty$ be the actual puncture 1-motive with the intended capping and twisted-exact contributions removed, and $\mathcal M_{\infty,\mathrm{tr}}$ its properly constructed actual trace part.

The proposed equality is schematically

$$
\boxed{
\ker(\text{protected negative/logarithmic signature})
=\mathcal M_{\infty,\mathrm{tr}}.
}
$$

The signature and kernel must be defined in the relevant realization; this schematic notation is not an already constructed categorical exact sequence.

Equivalently, every simple nontrace quotient should force a nonzero negative Nilsson coefficient or exponent-zero logarithmic coefficient in the actual simplex period, among the data that moment vanishing genuinely controls.

S2 identifies this as its preferred decisive next target. It remains distinct from Target I.

### Target III: control or avoid the missing holomorphic data [O]

Possible sufficient bridges are:

1. Protected coefficients are complete modulo the actual trace part.
2. A simultaneous generating-arm relation forces retained holomorphic histories into the actual trace/constant category.
3. Additional factorially accessible windows recover the missing normal-function periods.
4. A global theorem classifies the holomorphic remainder as an actual trace object.

None follows merely from local softness, a fixed-part theorem, or existence of an absolute correspondence.

### Target IV: trace-descent termination [O]

Show that each proper silent trace reduction remains in the required class of relative exponential-period objects and strictly lowers a specified complexity.

A correspondence need not lower phase degree. Listing rank, genus, or multiplicity as a candidate measure is not a proof of decrease.

### Target V: generic stratified nonflat theorem [O/C]

The proposed bounded-scope theorem assumes:

- the projective leading phase is tame at infinity;
- the relevant stratified critical points are Morse;
- first-level critical values are separated;
- a complete relative stratified deformation theorem with corners is available.

The desired conclusion is infinitely many nonzero factorial moments.

The deformation theorem must include the three face lines, edge saddles, corners, orientations, incidence coefficients, and possible infinity contributions. Local Morse formulas alone do not establish this target.

### Target VI: general triangle nonvanishing [O]

For every algebraic polynomial $q$ and nonzero algebraic $\xi$, prove

$$
\int_\Delta e^{\xi q(u,v)}\,du\,dv\ne0.
$$

This is equivalent in scope to (T) after absorbing $\xi$ into $q$. It is a separate arithmetic nonvanishing problem, not an automatic consequence of functional injectivity.

### Target VII: CE or an independent homogeneous theorem [O]

Prove CE with the actual polynomial/boundary presentation, or establish (HFC3) by an arithmetic, quadrature, or moment-ideal method that avoids the missing visibility implication. CE is not established by the existing categorical reduction.

## 11. Failed implications and reusable warnings

The following is a consolidated prevention list. Detailed mechanisms appear in the sections cited above.

| Tempting implication | Recorded failure or missing condition |
|---|---|
| “Generic nonflat FC(3) is proved.” | Local saddle calculations do not supply the missing global stratified deformation/incidence theorem. |
| “All finite nonzero nongeneric cases are closed.” | Fixed holomorphic history can cancel the terminal holomorphic coefficients. |
| “Positive minimax closes zero and infinity.” | It removes the zero-first-modulus sector, not nonzero-phase infinity phenomena or invisibility. |
| “Only the flat case remains.” | Compact and puncture nonflat gaps remain. |
| “Nonzero attachment implies visible attachment.” | The silent $u^4+v^2$ block disproves universal observation by one amplitude. |
| “Fixed parts kill every invisible factor.” | Invisibility need not mean trivial monodromy or a trivial differential factor. |
| “Face descent proves zero compact variation.” | Zero compact variation is its hypothesis. |
| “Finite puncture permutation means principal or constant normal function.” | Actual puncture differences may have nonzero Abel–Jacobi image. |
| “Auxiliary ample divisors repair punctures.” | They introduce moving endpoints outside the actual boundary category. |
| “The global puncture kernel is cap + exact + trace.” | Only local pieces are retained; the global completeness bridge is open. |
| “One PL subgroup detects the simplex extension.” | The single-generator restriction can split; Kummer twisting may make local $H^1$ zero. |
| “A circuit cancels the full histories.” | It creates a relation cycle with its own retained period. |
| “A morsified circuit invariant survives collapse.” | It can vanish in the actual class in $H/(T-I)H$. |
| “A nonzero packet or collapsed class is factorial-visible.” | It may lie in the annihilator of the particular factorial cyclic covector. |
| “All history descends to the rational resolved surface.” | Nontrivial root-cover deck characters are lost under trace. |
| “A silent flat subsystem automatically has a Hodge projector.” | Its rational Hodge nature must first be proved. |
| “An algebraic Jacobian correspondence gives a lower-degree phase map.” | General correspondences and abelian quotients need not be quotient pencils or scalar compositions. |
| “Every compact projector lifts canonically to the marked 1-motive.” | The square $eu=ue_B$ need not exist; compact action modulo punctures is weaker. |
| “The differential orbit of $\alpha$ determines the radial polynomial.” | It uses $F_0$; all $F_m$ carry the remaining lower-layer data. |
| “Moment vanishing gives the full puncture realization.” | Only protected negative/logarithmic transport is currently established. |
| “Correspondence classification completes an induction.” | Actual compatibility, preservation of the problem, and strict decrease remain unproved. |
| “Scalar moment zeros allow arbitrary coefficient derivatives.” | Those derivatives need legitimate tangent directions or separate compatibility identities. |
| “Compressed adjoint conditions prove detector vanishing.” | The companion cubic example defeats that implication. |
| “Nori–Ayoub directly proves polynomial Stokes/CE.” | Categorical origin does not supply an actual polynomial-lattice presentation. |
| “The earlier cubic note proves all cubics.” | It explicitly covers special classes; the stronger manuscript has a separate unaudited claim. |

These warnings concern specific failed implications. They do not rule out strengthened theorems with additional hypotheses.

## 12. Research tracks to preserve

The source recommendations are different. S1 prioritizes independent homogeneous/arithmetic routes; S2 prioritizes completing the geometric/1-motivic program. This merge preserves both rather than treating one list as obsolete.

### 12.1 Shared validation task: audit the full cubic manuscript

Compare the earlier special-class cubic note and the stronger relation-row note. Audit the latter's interior and edge systems, formal lattices, relation-row exclusion, degenerations, critical collisions, and Laurent-remainder elimination.

A successful audit would give a firm basis for the claimed flat-top quartic consequences. Until then they remain [W].

### 12.2 Existing geometric program: protected infinity and relative descent

**Sources:** [S2 §14.1–§14.4; S1 §6, §8, §13.5].

S2's proposed infinity strategy is:

1. Resolve infinity and compute formal exponential factors and monodromy exponents.
2. Classify blocks that can contribute only uncontrolled holomorphic solutions.
3. Prove that the relevant holomorphic-only quotient yields a horizontal algebraic normal function, if that assertion is true in this category.
4. Use an applicable fixed-part/invariant-cycle theorem to place it in the actual trace/constant part.
5. Conclude that every nontrace quotient has protected singular data.

Steps 3–4 are unproved bridges. Holomorphicity alone does not imply horizontality, triviality, or an actual boundary presentation. The silent-factor, base-change, and root-cover cautions remain active.

Alongside infinity completeness, audit the rational-Hodge/projector construction, full relative compatibility, repeated isotypic blocks, and trace termination.

If seeking a bounded-scope result, prove the generic stratified-Morse theorem with corners and all infinity hypotheses. Its prospective proof combines positive minimax, protected local periods, the missing deformation theorem, rooted PL generation, and an applicable global invariant-cycle argument.

A special plane-pencil correspondence classification could also test whether blowups of $\mathbf P^2$ with the three fixed simplex lines exclude the birational abelian-quotient alternative. General Jacobian theory does not do so.

### 12.3 Independent arithmetic route: Frobenius and central coefficients

**Source:** [S1 §13.1], giving the concrete version of [S2 §15.8].

For an odd prime $p$, define

$$
E_p(-x)=\sum_{j=0}^{p-1}\frac{(-x)^j}{j!}.
$$

S1 records the Wilson-theorem congruence

$$
\mathcal L_3(g)
\equiv
-[x^{p-1}y^{p-1}z^{p-1}]
\bigl(gE_p(-x)E_p(-y)E_p(-z)\bigr)
\pmod p.
$$

This is understood after reduction at a suitable good prime for the coefficients.

If $f$ is homogeneous of degree $D$ and

$$
n=\frac{3(p-1)}D\in\mathbf Z,
$$

then total degree forces

$$
\mathcal L_3(f^n)
\equiv
-[x^{p-1}y^{p-1}z^{p-1}]f^n
\pmod p.
$$

A characteristic-zero counterexample would force these central coefficients to vanish at all suitable good primes. For $D=3$, S1 notes the relation with the Hasse invariant of a smooth plane cubic.

**Proposed test:** establish an independent proof for smooth homogeneous ternary cubics, then analyze singular cubic strata and possible higher-degree F-pure-threshold obstructions.

**Status:** informally checked algebra and a research proposal in S1; no dedicated manuscript or audit is reported. This merge has not verified the Hasse-invariant application or the needed arithmetic nonvanishing.

### 12.4 Independent homogeneous route: triangle quadrature and moment ideals

**Source:** [S1 §13.2, §13.4, §13.7].

Under homogeneous moment vanishing, the compactly supported probability measure

$$
\mu=2A_*(du\,dv)
$$

represents evaluation at zero:

$$
\int h(z)\,d\mu(z)=h(0)
$$

for every entire $h$.

The proposed **polynomial-triangle quadrature rigidity** theorem says that such a polynomial area pushforward must arise from a polynomial Hamiltonian primitive or an actual edge-preserving phase correspondence. This would supply a form of CE tailored to FC(3).

Standard quadrature-domain results do not directly identify this multi-sheeted polynomial pushforward with its source-area weights. Start with primitive squarefree phases of degrees $2$, $3$, and $4$.

In parallel, localized moment-ideal computations could handle fixed degree/support/ramification charts:

- homogeneous ternary cubics and quartics;
- sparse supports and singular leading forms;
- the thin locus remaining after vertex dominance;
- exact critical-incidence and adjoint compatibility conditions.

Keep all original scalar equations active. Exact arithmetic and genuine certificates are preferable to floating-point minimization. The goal can be either a theorem or an exact counterconfiguration to an overly strong observability claim.

### 12.5 Separate flat program: arithmetic specialization and higher asymptotics

**Sources:** [S1 §13.6; S2 §14.6, §15.5, §15.9].

Candidate ingredients for larger-degree triangle periods include:

- finite $E$-function systems and Beukers/Siegel–Shidlovskii-type specialization;
- explicit interior, edge, and vertex systems;
- formal lattices and exterior spectral-width arguments;
- Cauchy-transform elimination of residual Laurent terms.

The stronger cubic manuscript is the current model, subject to its audit.

An alternative is to use the whole $1/n$ expansion of the flat normalized moments. If the first limiting triangle period vanishes, higher terms carry additional amplitudes. Proving that the resulting hierarchy cannot vanish simultaneously may be easier than proving first-period nonvanishing for every phase.

For nonflat generic phases, classical saddle separation may be simpler than full D-module transport. Tied values require additional orders, phases, or algebraic exponential weights and remain the hard case.

### 12.6 Additional geometric and differential routes

**Sources:** [S1 §13.3; S2 §15.1–§15.4].

**Disjointness from the actual boundary field.** Try to prove that a primitive interior Picard–Vessiot group survives extension by the actual three-face boundary field controlled by the EIT machinery. Such a theorem might prevent absorption by boundary functions without asserting universal pointwise observation by one form.

**Complete $F_m$ observations.** Determine which amplitudes can actually be recovered from the logarithmic kernel and scalar moment identities, with the compatibility restrictions in §8.

**Simultaneous arms.** A holomorphic history that cancels on every arm in a generating system may have global constraints. The desired theorem would place it in an actual trace/constant category. The failed circuit cancellation and collapsed-packet arguments do not establish this.

**Actual puncture sections.** Study

$$
u_\infty(\mathcal P_\infty)\subset\mathcal J(S)
$$

using Mordell–Weil, height, or specialization methods. Test whether nontrace sections on visible factors must have protected local signatures, and whether silent projections lie in compatible algebraic correspondence factors.

**Relative exponential Nori–Ayoub machinery.** Functional period-map injectivity, differential/motivic Galois exactness, and invariant exponential fixed parts may classify an invisible normal function categorically. One must still produce the actual-face operations or prove that the categorical result suffices. Functional injectivity also does not by itself give numerical nonvanishing after algebraic specialization.

### 12.7 Counterexample-oriented and older computational programs

**Sources:** [S1 §13.7; S2 §15.6–§15.7].

Search low-degree phases for a simple compact monodromy factor invisible to the factorial cyclic module, with nonzero actual simplex variation and no evident compatible correspondence or symmetry quotient. Such examples would directly test the compact trace conjecture.

The thin locus suggested by earlier asymptotics has no usable vertex dominance, tied or degenerate critical data, exact cancellations of algebraic weights and lower-layer exponentials, and possible symmetry/decomposition conditions.

Older exploratory programs included Hesse/Cremona circuit identities, Furter-type recurrence packets $R(3)$, multi-radial toric isolation, prime-window residual rigidity, and sparse homogeneous/flat-top counterexample searches. The summaries report no FC(3) counterexample from them. They remain potential computational filters, not established proofs.

## 13. Continuation protocol

### 13.1 Reading and choice of task

1. Read the actual `fc3_nonflat_end_to_end_audit.tex/pdf` before reusing its [A] results. This merge records its reported conclusions, not a replacement proof.
2. If relying on flat-top quartics, audit the stronger cubic relation-row manuscript first.
3. Choose an explicit research track:
   - **S2 geometric continuation:** protected infinity completeness, actual-relative compact descent, and termination.
   - **S1 independent continuation:** homogeneous Frobenius, quadrature rigidity/CE, and localized moment ideals.
   - **Bounded-scope target:** a fully stated generic stratified-Morse theorem.
   - **Flat continuation:** higher-degree triangle nonvanishing or a complete asymptotic hierarchy.
4. State a precise target and success criterion. More local saddle constants, packet manipulations, or fixed-part invocations are not substitutes for the missing global bridge.

These are parallel options, not a claim that one source's priority order superseded the other.

### 13.2 Checks before announcing a new theorem

- Identify the claim's status and the manuscript containing its proof.
- Distinguish negative/logarithmic coefficients from uncontrolled holomorphic coefficients.
- Explain why retained fixed history cannot cancel any coefficient used in the argument.
- Retain actual puncture normal functions; do not assume finite label monodromy makes them principal.
- Exhibit any principalization inside the actual boundary category and identify its rational function.
- Distinguish flat subsystems, rational Hodge subvariations, Jacobian correspondences, full relative lifts, quotient curves, and scalar polynomial compositions.
- Prove the square $eu=ue_B$ if claiming a lift of the marked 1-motive.
- Explain the effect of base change and root-cover characters before invoking rationality or invariant cycles.
- Separate morsification cocycles, collapsed classes in $H/(T-I)H$, and observation by the actual factorial covector.
- Justify every added amplitude, coefficient derivative, or enlarged scalar window from the original equations.
- Preserve all kernel data needed by a proposed descent, not merely $F_0$ by default.
- Prove preservation of the problem and strict decrease for any iterative correspondence reduction.
- Keep algebraic-specialization hypotheses and leading-constant normalization explicit.
- Keep flat and nonflat closures separate.

## 14. Source inventory and coverage map

### 14.1 Referenced manuscripts

The following filenames are preserved as retrieval leads from the source summaries. They were not attached to this merge and have not been opened or verified here. An ellipsis is retained where the source gave only an incomplete filename. Similar Paper IV names are not assumed to be identical versions.

| File or filename lead | Recorded role |
|---|---|
| `fc3_nonflat_end_to_end_audit.tex/pdf` | Primary reported audit: exact kernel, positive minimax, corrected transport, restricted face descent, puncture gaps, and remaining compact target. |
| `fc3_progress_note.tex` | Initial unrefereed progress: radial asymptotics, vertex dominance, flat affine defects, local saddle formulas, and incomplete generic outline. Its minimax exception is superseded. |
| `FC3_quadratic_triangle_progress.tex/pdf` | Quadratic triangle nonvanishing and homogeneous/flat consequences. |
| `FC3_cubic_triangle_progress.tex/pdf` | Earlier special cubic families and explicit systems. |
| `FC3_cubic_relation_exclusion_and_nonflat_progress.tex/pdf` | Stronger all-cubic claim, flat-top quartics, and projectively affine nonflat cases. |
| `fc2_revised.tex/pdf` | Two-variable exact retained-history transport and path-module argument. |
| `fc2_coefficient_transport_extension.tex/pdf` | Inserted kernels, coefficient jets, graded normalization, and histories. |
| `finite_adjoint_detector_compatibility.tex/pdf` | Critical detector, transfer defects, and counterexample to compressed adjoint reasoning. |
| `full_scalar_window_dual_residue.tex/pdf` | Localized ideal formulation and one fixed homogeneous cubic Macaulay certificate. |
| `exponential-integral-theorem.pdf` | One-dimensional algebraic-value rigidity and endpoint nonvanishing. |
| `paper_ii_compact_polynomial_line_kz.tex` | Recorded linear relation theorem for compact polynomial-line exponential periods. |
| `paper_iii_complete_polynomial_kz...` | Recorded complete polynomial relation theorem for compact polynomial-line periods. |
| `paper_iv_relative_exponential_periods_strengthened.tex/pdf` | Rooted observability, admissible real-phase relative exactness, endpoint-complete framework, and scope limitations. |
| `paper-iv-updated.tex/pdf` | Additional Paper IV filename named by S2 for relative exponential machinery; exact version relationship unverified. |
| `paper-iv-repair-note.pdf` | Paper IV repair note named by S2. |
| `paper-v-revised-2026-10-05.tex/pdf` | Polynomial representatives and literal fixed-face boundary forcing. |
| `relative_exponential_nori_ayoub...` | Functional motivic completeness and fixed parts; no automatic elementary actual-lattice presentation. |
| `elliptic-curves-cm-modularity.tex` | Protected Steinberg-place/restriction pattern motivating the PL exploration. |

### 14.2 Coverage of both context summaries

| Source sections | Destination in this merge |
|---|---|
| S1 §1; S2 §1–§2 | §§1–2: problem, normalization, transform, and status. |
| S1 §3, §4.2–§4.4; S2 §9 | §5: working flat/nonflat cases, quantitative details, and separate cubic scopes. |
| S1 §4.1, §5.1–§5.7; S2 §3–§6 | §3: chain invariance, full radial coefficients, minimax, leaf transport, and silent block. |
| S1 §5.8–§5.9; S2 §7–§8 | §4: actual faces, conditional descent, punctures, and the failed global equality. |
| S1 §6; S2 §13, §16 | §§1.3, 7, 10: compact target, puncture completeness, generic target, and termination. |
| S1 §7; S2 §10, §12.6–§12.9 | §6: local Morse, centralizer, protected packets, three circuit failures, and deck-character obstruction. |
| S1 §8; S2 §11, §12.10–§12.12 | §7: rational-Hodge correspondence scope, full lift criterion, weaker compact action, actual puncture trace object, and termination. |
| S1 §9; S2 §15.1 | §8: insertion identities, detector gap, localized ideal, and complete $F_m$ window. |
| S1 §10–§11 | §9: homogeneous core, CE, module reduction, and conditional Laurent/Jacobian branch. |
| S1 §12, §15; S2 §12, §18 | §§11, 13.2: failed implications and continuation checks. |
| S1 §13–§14; S2 §14–§15 | §12 and §13.1: all research routes and both priority lists. |
| S1 §16; S2 §17 | §14.1: union of manuscript retrieval leads with version uncertainty retained. |
| S1 §2, §17; S2 §0, §2, §19 | Opening reading contract and §1: reconciled current status without promoting provisional claims. |

### 14.3 Handoff conclusion

The two source contexts contain complementary work. Together they leave a precise analytic boundary: moment vanishing controls protected negative/logarithmic data, while compact silent factors, holomorphic retained history, and actual puncture normal functions require additional structure. The later correspondence and 1-motive proposals sharpen those obligations but do not close them. The merged continuation options are therefore an actual-relative geometric completeness/termination program, independent homogeneous arithmetic or quadrature methods, finite moment-ideal certificates, and the separate flat triangle-period program.

