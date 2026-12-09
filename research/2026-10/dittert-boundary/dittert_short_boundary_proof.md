# A short analytic boundary-rigidity proof for Dittert's conjecture

**Research note — 11 October 2026.** This note streamlines the boundary argument of Dai–Deng–Shi–Wu–Yang, *A Proof of the Dittert Conjecture via Boundary Rigidity*, using its exact block identities and the earlier Hwang/Cheon–Wanless structural theorems. In particular, it eliminates both the 77-coefficient Bernstein certificate in order four and the multiplicity-dependent coefficient expansion for higher orders. It does not claim independence from the cited structural reductions.

## Statement and imported reductions

For a nonnegative `n x n` matrix `A` with total entry sum `n`, let `r_i` and `c_j` denote its row and column sums and put

$$
\Phi(A)=\prod_i r_i+\prod_j c_j-\mathrm{per}(A).
$$

Then, for every `n >= 2`,

$$
\Phi(A)\le 2-\frac{n!}{n^n},
$$

with equality precisely at the constant matrix `J_n/n`.

We use the following prior results, as stated in the cited paper and in Cheon–Wanless (2012):

1. Hwang: every positive global maximizer is `J_n/n`, and at a global maximizer the derivatives at positive entries are equal while those at zero entries are no larger.
2. Cheon–Wanless: every boundary global maximizer has two zero entries in different rows and columns. (This follows from their full-indecomposability and single-zero-rectangle exclusions.)
3. Hwang's attained-zero-pattern averaging lemma, recorded as Cheon–Wanless Lemma 3.4: from such a boundary maximizer one obtains a global maximizer with exactly the prescribed two zeros, with all remaining row representatives equal and all remaining column representatives equal. The usual dense-stratum bridge justifies applying the lemma to two prescribed zeros.
4. The known `n=2,3` cases (Sinkhorn and Hwang).

It suffices to rule out a boundary maximizer for `n >= 4`.

## The seven-parameter reduction and its flux identity

Write `m=n-2 >= 2`. Using the imported reductions, a hypothetical boundary maximizer has the form

$$
A=\begin{pmatrix}
0&a&b\mathbf 1_m^{\mathsf T}\\
c&0&d\mathbf 1_m^{\mathsf T}\\
e\mathbf 1_m&f\mathbf 1_m&gJ_m
\end{pmatrix},\qquad a,b,c,d,e,f,g>0.
$$

Introduce midpoint and odd coordinates

$$
a=x+\xi,\quad c=x-\xi,\quad b=y+\eta,\quad d=y-\eta,
\quad e=w+\zeta,\quad f=w-\zeta.
$$

In particular, `x,y,w,g>0`, `|eta|<y`, and `|zeta|<w`. The exact permanent expansion is

$$
\mathrm{per}(A)=m!\left(acg^m+m(ade+bcf)g^{m-1}+m(m-1)bdefg^{m-2}\right).
$$

Define

$$
\begin{aligned}
U&=(2w+mg)^m,&V&=(2y+mg)^m,&B&=m!g^{m-2},\\
D&=U+V-Bg^2,&K_w&=m(U-Bgw),&K_y&=m(V-Bgy),\\
M_w&=m^2U-m(m-1)Bw^2,&M_y&=m^2V-m(m-1)By^2,\\
N&=m(m-1)B.
\end{aligned}
$$

Here `D,K_w,K_y,N` are positive. Direct expansion of the two marginal products and the permanent, with `x,y,w,g` fixed, yields

$$
\Phi(\xi,\eta,\zeta)-\Phi(0,0,0)
=-D\xi^2-2K_w\xi\eta+2K_y\xi\zeta-M_w\eta^2
+2mm!g^{m-1}x\eta\zeta-M_y\zeta^2-N\eta^2\zeta^2.
$$

At a maximizer the stationary equation in `xi` eliminates it. With

$$
\alpha=M_w-\frac{K_w^2}{D},\quad
\delta=M_y-\frac{K_y^2}{D},\quad
L=\frac{K_wK_y}{D},\quad
\beta=mm!g^{m-1}x-L,
$$

the reduced odd objective is

$$
-\alpha\eta^2+2\beta\eta\zeta-\delta\zeta^2-N\eta^2\zeta^2.
\qquad\text{(1)}
$$

The sum of the two missing-entry KKT defects (the derivative at each missing position minus the derivative at the adjacent positive position) is exactly

$$
Z_{11}+Z_{22}=2m!g^{m-1}(gx-2m\eta\zeta).
\qquad\text{(2)}
$$

At a maximizing matrix both defects must be nonpositive. If `eta*zeta<=0`, (2) contradicts this immediately. Hence assume `p=eta*zeta>0`.

The odd stationary equations of (1) give

$$
\alpha\eta^2=\delta\zeta^2.
\qquad\text{(3)}
$$

We will prove `delta>0`; thus `alpha>0` and the common sign of `eta,zeta` gives

$$
\beta=Np+\sqrt{\alpha\delta}.
$$

Set `T=L+sqrt(alpha*delta)`. Then

$$
p=\frac{gx}{m-1}-\frac{T}{N}.
\qquad\text{(4)}
$$

If (2) were nonpositive, we would have `p>=gx/(2m)`, which combined with (4) implies

$$
p\ge\frac{T}{m(m+1)B}.
\qquad\text{(5)}
$$

On the other hand, positivity of the six active entry classes and (3) give

$$
p<\min\left\{y^2\sqrt{\frac\alpha\delta},
\;w^2\sqrt{\frac\delta\alpha}\right\}.
\qquad\text{(6)}
$$

We shall contradict (5)--(6) with two elementary comparisons.

## Elementary inequalities replacing the symbolic certificates

Interchange rows and columns to suppose `w>=y`; by homogeneity of the coefficient inequalities normalize `y=1`, and write `q=w/y>=1`, `t=g/y>0`. Set

$$
B=m!t^{m-2},\quad h=Bt,\quad
U=(mt+2q)^m,\quad V=(mt+2)^m,\quad D=U+V-Bt^2,
$$

with the definitions of `K_w,K_y,M_w,M_y,alpha,delta,L` as above. Let

$$s=m(m+1)B.$$

**Lemma 1 (selector and conserved defect).** For every integer `m>=2`, `q>=1`, `t>0`,

$$
q^2\delta\ge\alpha,\qquad \delta+L\ge s.
\qquad\text{(7)}
$$

*Proof.* First, `K_w>=K_y>0`: `K_w` equals `K_y` at `q=1`, and

$$
\frac{dK_w}{dq}=m\left[2m(mt+2q)^{m-1}-h\right]>0.
$$

The `t^{m-2}` coefficient in `V=(mt+2)^m` gives

$$
V\ge 2m^{m-2}(m-2)!^{-1}B\ge2B.
$$

Consequently

$$
\delta+L=M_y+\frac{K_y(K_w-K_y)}{D}
\ge m^2V-m(m-1)B\ge m(m+1)B=s.
$$

For the selector, set `A_0=D*alpha` and `Delta_0=D*delta`. Direct cancellation gives the exact identity

$$
\frac{q^2\Delta_0-A_0}{m^2}
=E(q):=UV(q^2-1)+h\left[U(t-2q)+q^2V(2-t)\right].
\qquad\text{(8)}
$$

Here `E(1)=0`. Furthermore,

$$
E'(q)=U'V(q^2-1)+2qV\{U+h(2-t)\}
-\frac{4(m+1)hq}{mt+2q}U.
\qquad\text{(9)}
$$

We need only two binomial estimates:

$$
U>2ht,\qquad V\ge2(m+1)h.
\qquad\text{(10)}
$$

For the first, compare the `t^m` terms and use `m^m>=2m!` (`m>=2`). For the second, if `m>=3`, the `t^{m-1}` coefficient is `2m^m>=2(m+1)m!`; if `m=2`, it follows from `4(1+t)^2>12t`. Thus `U+h(2-t)>U/2` and `2q/(mt+2q)<1`. Equation (9), with `q>=1`, yields

$$
E'(q)>qVU-2(m+1)hU\ge0.
$$

Hence `E(q)>=0` and `q^2*delta>=alpha`. This proves (7). QED.

**Lemma 2 (the missing lower bound).** For every `m>=3`, `delta>s>0`. For `m=2`, one has `delta>0` and

$$
\delta\ge12\quad\text{or}\quad\alpha\le\delta.
\qquad\text{(11)}
$$

*Proof, `m>=3`.* For fixed `t`, `M_y,K_y` are constant while `D` is increasing in `q`; hence `delta=M_y-K_y^2/D` is increasing. At `q=1`, put `z=V/B`. Expanding a difference of squares yields

$$
D(\delta-s)=m^2B^2\left[z^2-((t-1)^2+3)z+t^2\right].
\qquad\text{(12)}
$$

The `t^m` and `t^{m-2}` terms in `(mt+2)^m` give

$$
z\ge\frac{m^m}{m!}t^2+rac{2m^{m-2}}{(m-2)!}>t^2+6
>((t-1)^2+3).
$$

The bracket in (12) is positive. Thus `delta>s` at `q=1`, and hence for all `q>=1`.

*Proof, `m=2`.* Write

$$D_4=3t^2+4t(q+1)+2(q^2+1),\qquad D=2D_4.$$

The same monotonicity in `q` holds. At `q=1`, direct expansion gives

$$
D_4\delta=4(4t^4+32t^3+55t^2+32t+4)>0,
$$

so `delta>0`. Also

$$
D_4(\delta-12)=8(2t^4+16t^3+23t^2+4t-4).
$$

The polynomial on the right is strictly increasing for `t>0` and is positive at `t=1/2`; therefore `delta<12` forces `t<1/2`. In that range, with `v=q-1>=0`, one has the exact identity

$$
\begin{aligned}
D_4(\delta-\alpha)={}&8v^4+(32-16t)v^3\\
 &+(48-32t-28t^2)v^2\\
 &+(32-32t-56t^2)v\ge0.
\end{aligned}
\qquad\text{(13)}
$$

All its displayed coefficients are strictly positive for `0<t<1/2`. This proves (11). QED.

## Completion

At the hypothetical boundary maximizer with `p>0`, (3) and Lemma 2 imply `alpha,delta>0`. The first inequality in (7) selects the first term on the right of (6), giving

$$p<p_*:=\sqrt{\alpha/\delta}.$$

If `delta>=s`, then

$$T=L+\sqrt{\alpha\delta}\ge\delta\sqrt{\alpha/\delta}\ge s p_*.$$

If instead `alpha<=delta`, then

$$T=L+\delta\sqrt{\alpha/\delta}
\ge(L+\delta)\sqrt{\alpha/\delta}\ge s p_*.$$

Lemma 2 guarantees one of these cases for every `m>=2`. Hence `p>=T/s>=p_*`, by (5), contradicting `p<p_*`.

Therefore the defect sum (2) is strictly positive at any hypothetical reduced boundary maximizer. This violates the one-sided KKT conditions. No boundary maximizer exists for `n>=4`. Hwang's positive-maximizer theorem and the known orders two and three finish Dittert's conjecture.

**Dependencies and verification status.** The reduction to two independent zero entries, the attained-stratum lemma, and Hwang's positive-support theorem are imported. The odd expansion and cofactor identity follow by direct algebra (as in the attached Dai–Deng–Shi–Wu–Yang paper); the new replacements for its two coefficient certificates are proved above. The general cancellation identity (8), the `m=2` polynomials (13), and the odd expansion/cofactor sum were checked independently using exact symbolic algebra and direct evaluations for the lowest multiplicities. This is a concise proof candidate suitable for further independent line-by-line scrutiny, not a claim of peer review.

## Sources

- Xinan Dai, Wenhao Deng, Yingdong Shi, Tailin Wu, Yuchen Yang, *A Proof of the Dittert Conjecture via Boundary Rigidity*, arXiv:2610.10545v1, supplied manuscript, especially Sections 2, 5, 6.
- G.-S. Cheon and I. M. Wanless, *Some results towards the Dittert conjecture on permanents*, Linear Algebra and its Applications 436 (2012), 791–801, especially Lemma 3.4 and Theorem 3.7.
- S.-G. Hwang, *A note on a conjecture on permanents*, Linear Algebra and its Applications 76 (1986), 31–44; and *On a conjecture of E. Dittert*, Linear Algebra and its Applications 95 (1987), 161–169.
