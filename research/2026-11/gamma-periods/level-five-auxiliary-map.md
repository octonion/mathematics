# An auxiliary-section construction at denominator five

November working note. This constructs and counts exact finite jet conditions. The remaining height and valuation inequality for an arithmetic contradiction is open. The [companion notebook](rohrlich_lang_level5.ipynb) gives the CM period background.

## 1. Encoding the hypothetical relation in every degree

Retain
$$
A=B(1/5,1/5),\qquad B=B(1/5,2/5),\qquad
C=\frac{\pi}{A},\qquad D=\frac{\pi}{B}.
$$
Our target is the $\overline{\mathbf Q}$-linear independence of
$$
\pi,\ A^2,\ AB,\ B^2.
$$

A surviving hypothetical relation has the form
$$
\pi=aA^2+bAB+cB^2,\qquad a,c\ne0.
$$
Put
$$
r=\frac BA,\qquad s=\frac Ar,\qquad q(R)=a+bR+cR^2.
$$
Then
$$
(A,B,C,D)=s\bigl(r,r^2,rq(r),q(r)\bigr).
$$
The algebraic change of coordinates
$$
X_0=\frac{D-bA-cB}{a},\quad X_1=A,\quad
X_2=B,\quad X_3=\frac{C-aA-bB}{c}
$$
gives
$$
(X_0,X_1,X_2,X_3)=s(1,r,r^2,r^3).
$$

Thus the hypothetical relation puts the period vector on the affine cone over the twisted cubic. Since $r$ is transcendental, for
$$
H=\langle A,B,C,D\rangle_{\overline{\mathbf Q}}
$$
we have, in every homogeneous degree,
$$
\boxed{
H^n=s^n\langle1,r,\ldots,r^{3n}\rangle_{\overline{\mathbf Q}},
\qquad \dim H^n=3n+1.
}
$$
The formal period quadric with only $AC=BD$ has degree-$n$ dimension $(n+1)^2$. The hypothetical relation therefore forces
$$
(n+1)^2-(3n+1)=n(n-1)
$$
additional independent relations in degree $n$.

The next construction incorporates this reduction into algebraic jet conditions.

## 2. An algebraic auxiliary space with an exact dimension count

Let
$$
J=\operatorname{Jac}(y^2=1-x^5),\qquad
E=J^\natural,
$$
and write
$$
0\longrightarrow V\longrightarrow E
\xrightarrow{\pi_E}J\longrightarrow0,
\qquad \dim V=2.
$$
Here $E$ is the universal vector extension. Its structure as a vector extension, and its anti-affineness in characteristic zero, are standard facts used below. 

Choose a number field $K$ containing the hypothetical coefficients and the algebraic CM normalizations. In the resulting Lie coordinates, take the period vector to be
$$
w=(A,B,C,D).
$$

Let $L$ be a principal polarization bundle, translated by an algebraic point so that a section $\sigma$ satisfies $\sigma(0)\ne0$. Polynomial degree along the vector fibers defines a filtration $\mathscr F_N$, with
$$
\operatorname{gr}_v\mathscr F
=\operatorname{Sym}^v(V^\vee)\otimes\mathcal O_J.
$$
Define
$$
\mathcal V_{m,N}
=H^0(J,L^m\otimes\mathscr F_N).
$$
Since $h^0(J,L^m)=m^2$ and higher cohomology vanishes for the ample bundle $L^m$,
$$
\boxed{\dim_K\mathcal V_{m,N}
=m^2\binom{N+2}{2}.}
$$
Indeed, the successive quotients contribute $m^2(v+1)$, for $0\le v\le N$.

For $S\in\mathcal V_{m,N}$, the quotient
$$
f=S/\sigma^m
$$
is an algebraic function on the relevant open subset of $E$, polynomial of vertical degree at most $N$.

### Restricting its jets to the cone

Consider the formal cone
$$
w(s,R)=s\bigl(R,R^2,Rq(R),q(R)\bigr).
$$
A homogeneous degree-$d$ symbol of vertical degree $v$ restricts to
$$
s^dR^{d-v}q(R)^vK[R]_{\le d}.
$$
Consequently, with $M_d=\min(N,d)$, the entire restricted symbol space is
$$
\begin{aligned}
W_{d,N}
&=\sum_{v=0}^{M_d}R^{d-v}q(R)^vK[R]_{\le d}\\
&=\boxed{R^{d-M_d}K[R]_{\le d+2M_d}}.
\end{aligned}
$$
In particular,
$$
\boxed{\dim W_{d,N}=d+2\min(N,d)+1.}
$$

For the span identity, factor out $R^{d-M_d}$ and induct on $M_d$. The previous span, multiplied by $R$, contains all the interior monomials. The new summand supplies the constant and highest-degree classes because $a,c\ne0$.

We therefore have a $K$-linear map
$$
\Phi_{m,N,T}:\mathcal V_{m,N}
\longrightarrow\bigoplus_{d=0}^{T-1}W_{d,N},
$$
which records the first $T$ homogeneous Taylor terms after restriction to the cone.

For $T>N$, its target has dimension
$$
\boxed{
Q(T,N)=\frac{T(T+1)}2+2NT-N(N+1).
}
$$
Hence
$$
m^2\binom{N+2}{2}>Q(T,N)
$$
guarantees a nonzero algebraic auxiliary section.

Here are exact parameter counts:

| $m=N$ | Dimension of sections | Vanishing order $T$ | Number of conditions | Guaranteed kernel dimension |
|---:|---:|---:|---:|---:|
| 2 | 24 | 4 | 20 | 4 |
| 3 | 90 | 9 | 87 | 3 |
| 4 | 240 | 15 | 220 | 20 |
| 8 | 2,880 | 62 | 2,873 | 7 |
| 16 | 39,168 | 250 | 39,103 | 65 |

In particular,
$$
\boxed{\dim_K\ker\Phi_{4,4,15}\ge20.}
$$

This is an existence result from a specified algebraic map. I have not computed its full matrix in explicit projective coordinates on $E$.

## 3. The matrix entries and an algebraic evaluation determinant

Choose a basis $f_j=S_j/\sigma^m$. Let $D_1,D_2$ be the horizontal CM derivations and $D_3,D_4$ the vertical derivations. For
$$
\alpha=(h_1,h_2,v_1,v_2),\qquad v=v_1+v_2,
$$
the degree-$d$ cone polynomial attached to the $j$-th column is
$$
P_{d,j}(R)=
\sum_{\substack{|\alpha|=d\\v\le N}}
\frac{D^\alpha f_j(0)}{\alpha!}
R^{h_1+2h_2+v_1}q(R)^v.
$$
Its coefficients are the entries of the matrix $\mathsf M$ of $\Phi_{m,N,T}$. All belong to $K$.

Let $r_0=\operatorname{rank}\mathsf M$. Choose an invertible $r_0\times r_0$ minor $\mathsf B$, with row set $I$ and column set $J_0$. For an additional column $j_0$, define
$$
\lambda_{j_0}=\det\mathsf B,\qquad
\lambda_{J_0}
=-\operatorname{adj}(\mathsf B)\mathsf M_{I,j_0},
$$
with the other coefficients zero. Then
$$
\mathsf M\lambda=0,
\qquad S_\lambda=\sum_j\lambda_jS_j\ne0.
$$

Now choose a division point on the actual period line:
$$
\tau_q=\exp_E(w/q),\qquad q\ge2.
$$
It is algebraic: in characteristic zero,
$$
E[q]\simeq J[q].
$$
A single such point is defined over an extension $K_q/K$ of degree at most $q^4$.

When the chosen frame is regular at $\tau_q$, set
$$
\boxed{
\Delta_{\tau_q,j_0}
=
\det
\begin{pmatrix}
\mathsf B&\mathsf M_{I,j_0}\\
(f_j(\tau_q))_{j\in J_0}&f_{j_0}(\tau_q)
\end{pmatrix}.
}
$$
The cofactor identity gives
$$
\boxed{\Delta_{\tau_q,j_0}=f_\lambda(\tau_q)\in K_q.}
$$

This is an algebraic evaluation determinant combining the twisted-cubic constraints with evaluation along the period direction.

As $j_0$ ranges over the columns outside $J_0$, the cofactor sections span $\ker\Phi$. Thus the existence of a nonzero augmented determinant is equivalent to
$$
\boxed{
\operatorname{ev}_{\tau_q}\big|_{\ker\Phi_{m,N,T}}\ne0.
}
$$
Dimension counting does not establish this for a prescribed $q$.

## 4. Theta correction: exact cancellation for complete jets

There is a useful exact identity here.

Let $\Lambda\subset\mathbf N^\delta$ be finite and downward closed. For a common multiplier $g$ with $g(0)=1$, Leibniz’s rule gives
$$
J_\Lambda(gF)=T_\Lambda(g)J_\Lambda(F),
$$
where
$$
T_{\alpha\beta}
=\binom{\alpha}{\beta}\partial^{\alpha-\beta}g(0)
\qquad(\beta\le\alpha).
$$
Ordering by total degree makes $T_\Lambda(g)$ unitriangular. Therefore
$$
\boxed{\det J_\Lambda(gF)=\det J_\Lambda(F).}
$$

**Every denominator in the common theta multiplier cancels in this determinant.** This includes higher-degree coefficients; estimating only the first correction term is unnecessary for complete jets.

There is a corresponding formula including the coordinate change. For
$$
\Lambda_b=\{\alpha:|\alpha|\le b\},
$$
put
$$
M_b=\binom{b+\delta}{\delta},\qquad
E_b=\binom{b+\delta}{\delta+1},\qquad
F_{b,\delta}=\prod_{|\alpha|\le b}\alpha!.
$$
If
$$
\Theta_j(z)=g(z)f_j(u(z)),
$$
and $J_0$ is the Jacobian of $u$ at zero, then
$$
\boxed{
\det J_{\Lambda_b}(\Theta)
=
g(0)^{M_b}(\det J_0)^{E_b}
F_{b,\delta}\det A_b,
}
$$
where
$$
A_b=\bigl([u^\alpha]f_j(u)\bigr).
$$

The remaining factors are precisely the constant frame normalization, the linear Jacobian, the factorial, and the algebraic coefficient determinant. Higher common phase and coordinate-change denominators disappear.

### Why this does not yet produce a surplus

Take the columns to be the monomials $u^\beta$, with algebraic local parameters normalized by $D_i u_j(0)=\delta_{ij}$. Then
$$
\det J_{\Lambda_b}=F_{b,\delta},
\qquad
\frac{\det J_{\Lambda_b}}{F_{b,\delta}}=1.
$$
For two variables and $b=4$, the exact computation gives
$$
F_{4,2}=47\,775\,744=2^{16}3^6.
$$
I checked this with a nonlinear coordinate substitution containing denominators $5,7,11$, and a common exponential correction containing denominator $3$. They cancel exactly.

The existing CM row gain satisfies
$$
e_p(h_1,h_2)\le v_p(h_1!h_2!).
$$
Thus that gain is already accounted for by the universal factorial in a complete jet determinant. Counting it again after factorial normalization would manufacture a false positive valuation surplus.

There is also a scope restriction: **the cone coefficient matrix $\Phi$ is not a complete jet matrix**. A nonlinear coordinate change need not preserve the twisted-cubic ideal. Consequently, the cancellation theorem cannot simply be transferred to $\Phi$.

For arbitrary selected rows, Cauchy–Binet gives the exact correction as a sum of minors of $T(g)$ times jet minors. Bounding those terms requires all relevant phase coefficients. Also, the Poincaré comparison on $J\times J$ does not automatically identify its four coordinates with the two horizontal and two vertical coordinates on $E$.

## 5. The corrected CM gain and the cone-row denominators

Away from the relevant bad and ramified primes, define
$$
e_p(h_1,h_2)=
\mathbf1_{p\equiv3,4\ (5)}\left\lfloor\frac{h_1}{p}\right\rfloor
+
\mathbf1_{p\equiv2,4\ (5)}\left\lfloor\frac{h_2}{p}\right\rfloor.
$$

On $J$, the favorable restricted $p$-powers vanish. On $E$, they can become **vertical derivations**. The appropriate integral identity is
$$
D_j^p=V_j+pE_j,
$$
where $V_j$ is vertical and $E_j$ is an integral differential operator preserving the vertical-degree filtration.

All these operators commute. On functions of vertical degree at most $N$, more than $N$ total vertical derivatives vanish. Expanding the favorable $p$-power factors therefore proves
$$
\boxed{
D_1^{h_1}D_2^{h_2}f
\in
p^{\max(e_p(h_1,h_2)-N,0)}\mathscr F_N.
}
$$

There is one total loss $N$. Importing the base estimate unchanged into the universal extension would be incorrect.

For a fixed exceptional set, summing this coarse gain gives
$$
\frac12\left[
h_1\log^+\frac{h_1}{N+1}
+h_2\log^+\frac{h_2}{N+1}
\right]+O(h_1+h_2).
$$
The vertical degree therefore affects the useful range of primes as well as individual valuations.
