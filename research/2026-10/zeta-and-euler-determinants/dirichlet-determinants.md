## 4. $\beta(4)$ and $L(2,\chi_{-8})$: particularly concrete Catalan extensions

For these, we can go further than identifying an analogous integral. There is a general construction that isolates a periodic Dirichlet series.

Let $(c_m)$ be a rational sequence of period $q$, and write

$$
L_s(c)=\sum_{m\ge1}\frac{c_m}{m^s},
\qquad
F_c(z)=\sum_{m\ge1}c_mz^{m-1}.
$$

For $s\ge2$, define

$$
M_{s,c}(i,j)=
\frac1{(s-2)!}
\int_0^1\!\!\int_0^1
x^{qi}y^{qj}
[-\log(xy)]^{s-2}
F_c(xy)\,dx\,dy.
$$

Set

$$
T_i^{(h)}=\sum_{m=1}^{qi}\frac{c_m}{m^h}.
$$

Then the entries are exactly

$$
\boxed{
M_{s,c}(i,j)=
\begin{cases}
(s-1)\left(L_s(c)-T_i^{(s)}\right),&i=j,\\[2mm]
\dfrac{T_j^{(s-1)}-T_i^{(s-1)}}{q(j-i)},&i\ne j.
\end{cases}
}
$$

Consequently, every principal $N\times N$ block has the form

$$
\boxed{M_N=(s-1)L_s(c)I_N+A_N,\qquad A_N\in M_N(\mathbb Q).}
$$

The coefficient matrix of the target constant has full rank.

### Why the identity works

Expanding the generating function and integrating each term produces

$$
\sum_{a=1}^{s-1}
\frac1{(m+qi)^a(m+qj)^{s-a}}.
$$

For $i\ne j$, use

$$
\sum_{a=1}^{s-1}\frac1{A^aB^{s-a}}
=
\frac{A^{-(s-1)}-B^{-(s-1)}}{B-A}.
$$

Periodicity then makes the infinite tails cancel, leaving the finite rational difference in the displayed formula. On the diagonal, the sum is simply $(s-1)(m+qi)^{-s}$.

This calculation matters: **lower-weight constants disappear exactly from the off-diagonal entries.**

### Specialization to $\beta(4)$

Take $q=4$ and $c_m=\chi_{-4}(m)$. Then

$$
F_c(z)=\frac1{1+z^2}.
$$

Our matrix becomes

$$
M_{\beta(4)}(i,j)
=
\frac12
\int_0^1\!\!\int_0^1
\frac{x^{4i}y^{4j}[-\log(xy)]^2}
{1+x^2y^2}\,dx\,dy,
$$

and

$$
M_{\beta(4),N}=3\beta(4)I_N+A_N.
$$

The construction isolates $\beta(4)$ without introducing Catalan’s constant or another beta value.

### Specialization to $L(2,\chi_{-8})$

Here

$$
\chi_{-8}(m)=
\begin{cases}
1,&m\equiv1,3\pmod8,\\
-1,&m\equiv5,7\pmod8,\\
0,&2\mid m,
\end{cases}
$$

and

$$
F_c(z)=\frac{1+z^2}{1+z^4}.
$$

In particular,

$$
L(2,\chi_{-8})
=
\int_0^1(-\log x)\frac{1+x^2}{1+x^4}\,dx,
$$

while the matrix is

$$
M_{-8}(i,j)=
\int_0^1\!\!\int_0^1
x^{8i}y^{8j}
\frac{1+x^2y^2}{1+x^4y^4}\,dx\,dy.
$$

It satisfies

$$
M_{-8,N}=L(2,\chi_{-8})I_N+A_N.
$$

### We can also prove nonvanishing under rationality

For either character, let $p$ be a sufficiently large prime and use the $p\times p$ principal block with indices

$$
i=\left\lceil\frac pq\right\rceil,\ldots,
\left\lceil\frac pq\right\rceil+p-1.
$$

Assume $L(s,\chi)\in\mathbb Q$, and exclude the finitely many primes dividing its denominator or other fixed constants.

After multiplying the matrix by $p^s$, every off-diagonal entry vanishes modulo $p$. The diagonal entries reduce to

$$
-(s-1)\chi(p)
\sum_{m\le qi/p}\frac{\chi(m)}{m^s}.
$$

For $\beta(4)$, the possible partial sums are

$$
1,\qquad 1-\frac1{3^4}.
$$

For $L(2,\chi_{-8})$, they are

$$
1,\quad
1+\frac1{3^2},\quad
1+\frac1{3^2}-\frac1{5^2},\quad
1+\frac1{3^2}-\frac1{5^2}-\frac1{7^2}.
$$

All are nonzero rational numbers. Outside a fixed finite set of primes, the scaled matrix is therefore diagonal and invertible modulo $p$. Hence

$$
\boxed{v_p(\det M_p)=-sp,\qquad \det M_p\ne0.}
$$

So **both period isolation and an infinite nonvanishing sequence are established for these models**.

What remains is the decisive inequality between real decay and the total arithmetic loss. Positivity of the displayed integrands alone does not establish that inequality.

### Which would I try first?

I would compare them directly:

- **$\beta(4)$** preserves the simplest conductor-$4$ geometry but increases the weight.
- **$L(2,\chi_{-8})$** preserves weight $2$ but introduces a quartic denominator.

I give $L(2,\chi_{-8})$ a slight provisional preference for a first arithmetic experiment, because keeping weight $2$ limits the number of denominator layers. That preference needs a quantitative calculation; the extra pole geometry could reverse it.

## 5. $\zeta(5)/\zeta(3)$: perhaps our best immediate mixed experiment

A particularly natural stronger goal is

$$
\boxed{1,\zeta(3),\zeta(5)\text{ are linearly independent over }\mathbb Q.}
$$

This would imply irrationality of $\zeta(5)/\zeta(3)$. Knowing that both numerator and denominator are irrational does not settle their ratio.

Here we have a useful analytic transfer that I checked explicitly.

Suppose

$$
a\zeta(3)+b\zeta(5)=c,
\qquad a,b,c\in\mathbb Q.
$$

Using the positive functionals above, define

$$
\nu(R)=b\mu_2(R)-a\mu_1(tR).
$$

The pole formula gives

$$
\nu\!\left(\frac1{t+j^2}\right)
=
j^4\bigl(a\zeta(3)+b\zeta(5)\bigr)
+\text{a rational number}.
$$

All polynomial moments are rational as well. Thus the assumed relation makes $\nu$ rational on the same space of rational functions with simple integer-square poles.

Its density is signed:

$$
\rho_\nu(y)=bw_2(y)-ay^2w_1(y).
$$

Nevertheless, the exponential-series formulas imply

$$
f^{(4)}(y)\ge4\pi^2f''(y),
$$

and therefore

$$
y^2w_1(y)\le\frac3{\pi^2}w_2(y).
$$

It follows that

$$
\boxed{
|\rho_\nu(y)|
\le
\left(|b|+\frac{3|a|}{\pi^2}\right)w_2(y).
}
$$

Let $D_{\nu,N}$ and $D_{\mu_2,N}$ be the corresponding determinants using the same nonnegative rational kernel and the same polynomial basis. Andréief’s identity then gives

$$
\boxed{
|D_{\nu,N}|
\le C_{a,b}^{\,N}D_{\mu_2,N}.
}
$$

Because $a,b$ are fixed in a contradiction proof, the additional logarithmic cost is only $O(N)$. **The leading $N^2$-scale analytic estimate transfers from the $\zeta(5)$ determinant.**

That makes this a serious candidate for the next experiment. We already know how to handle a major analytic component.

Two gaps remain for this particular mixed construction:

- The signed determinant needs its own nonvanishing proof.
- The arithmetic normalization must be recomputed. The normalization that works for the pure $\zeta(5)$ functional need not have the same denominator cost for the mixture.

The recent Lai paper provides a relevant precedent: it combines Fauzan’s determinant method with older simultaneous approximations of Dauguet–Zudilin. Its success supports revisiting carefully chosen simultaneous approximation problems.

**My judgment:** if we want the next calculation most likely to reuse an already-controlled analytic estimate, I would start here.

## 6. $\zeta(3)/\pi^3$: another concrete target, with nonvanishing already available

This deserves more attention than a generic entry on a list of famous open constants.

Using

$$
\beta(3)=\frac{\pi^3}{32},
$$

the problem becomes a relation between $\zeta(3)$ and a weight-$3$ beta value.

The periodic matrix construction above applies with

$$
q=4,\qquad s=3,\qquad
c_m=a+b\chi_{-4}(m).
$$

It gives

$$
L_3(c)=a\zeta(3)+b\beta(3),
$$

and hence a matrix of the form

$$
M_N=2\bigl(a\zeta(3)+b\beta(3)\bigr)I_N+A_N.
$$

So the target relation is isolated exactly.

Moreover, the auxiliary-prime argument survives. For a hypothetical ratio

$$
\frac{\zeta(3)}{\pi^3}=r\in\mathbb Q,
$$

we have $r>0$, and can take

$$
a=1,\qquad b=-32r.
$$

Choose primes $p\equiv3\pmod4$. In the relevant block, the diagonal residues of $p^3M_p$ involve

$$
\sum_{m=1}^{k}\frac1{m^3}
+
32r\sum_{m=1}^{k}\frac{\chi_{-4}(m)}{m^3},
\qquad 1\le k\le4.
$$

Both sums are positive: the character partial sums are

$$
1,\quad1,\quad\frac{26}{27},\quad\frac{26}{27}.
$$

After excluding finitely many primes, all diagonal residues are nonzero and the off-diagonal residues vanish. Consequently,

$$
\boxed{v_p(\det M_p)=-3p}
$$

along an infinite sequence of primes.

Thus this target also passes exact isolation and nonvanishing. The missing part is a sufficiently strong analytic estimate combined with the complete denominator bound.

**I would put this in our active shortlist.** We have more concrete structure for it than a bare appeal to conjectured independence, and its open status is explicitly identified in the October 5 preprint.

## 7. Euler–Gompertz: useful for our structural ideas, with a warning from an exact calculation

The Euler–Gompertz constant is

$$
\delta=\int_0^\infty\frac{e^{-t}}{1+t}\,dt.
$$

Van Assche–Wolfs’ 2025 paper develops improved approximants to both $\gamma$ and $\delta$, while explicitly noting that individual irrationality remains unproved.

For our arithmetic Gevrey direction, $\delta$ is attractive. Fischler–Rivoal show that their division conjecture for the relevant pure Gevrey class would imply its transcendence. This is a narrower structural target than the comparison between different classes that appears in their treatment of $\gamma$.

But a natural determinant family fails for a precise reason.

Define

$$
m_k=\int_0^\infty\frac{e^{-t}}{(1+t)^{k+1}}\,dt.
$$

Integration by parts yields

$$
m_k=\frac{c_k+(-1)^k\delta}{k!},
\qquad
c_0=0,\quad c_{k+1}=k!-c_k\in\mathbb Z.
$$

This looks promising: the moments are affine in $\delta$, and after $x=(1+t)^{-1}$,

$$
m_k=\int_0^1x^k\frac{e^{1-1/x}}x\,dx.
$$

Consider the formal determinant

$$
Q_N(X)=
\det\left[
\frac{c_{i+j}+(-1)^{i+j}X}{(i+j)!}
\right]_{0\le i,j<N}.
$$

Its leading coefficient is

$$
[X^N]Q_N(X)
=
\frac{(-1)^{N(N-1)/2}}{H_N},
\qquad
H_N=\prod_{k=0}^{N-1}\frac{(N-1+k)!}{k!},
$$

with

$$
\log H_N=N^2\log N+O(N^2).
$$

Meanwhile, comparison with Hilbert moment determinants on subintervals of $[0,1]$ gives

$$
\log Q_N(\delta)=-(\log4)N^2+o(N^2).
$$

Therefore, clearing the coefficients of the formal polynomial necessarily costs at least

$$
\exp\!\bigl(N^2\log N+O(N^2)\bigr),
$$

which overwhelms its real decay.

This rules out the straightforward coefficient-clearing argument for this particular family. It leaves open constructions with different arithmetic structure, or sharper arguments exploiting cancellation only after a hypothetical rational value is substituted.

**My judgment:** retain $\delta$ as a focused test of the Gevrey programme. I would give the zeta and character targets priority for the determinant programme.
