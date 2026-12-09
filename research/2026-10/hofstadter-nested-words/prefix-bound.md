# An elementary word-discrepancy bound for H

## 1. The alternative combinatorial representation

Consider the substitution

$$
\boxed{
3\longmapsto31,\qquad
1\longmapsto2,\qquad
2\longmapsto3.
}
$$

Starting from $3$, repeatedly apply the substitution:

$$
\begin{aligned}
W_0&=3,\\
W_1&=31,\\
W_2&=312,\\
W_3&=3123,\\
W_4&=312331,\\
W_5&=312331312.
\end{aligned}
$$

The words converge, in the prefix sense, to an infinite word

$$
w=31233131231233123313\cdots.
$$

For a finite prefix $w[0:n)$, let $C(n)$ be the number of occurrences of the symbol $1$.

### Theorem 1 — Exact prefix-count formula

$$
\boxed{H(n)=n-C(n).}
\tag{1}
$$

This is an independent combinatorial definition: no evaluation of $H$ is required to construct the word.

The underlying substitution is known in the literature on generalized Hofstadter functions. What follows is a direct elementary verification of its relationship with $H$, rather than an appeal to the numeration theorem.

### Proof

Let

$$
X(n)=n-C(n)
$$

count the non-$1$ symbols in the first $n$ positions. Let $Y(n)$ count the occurrences of $3$ there.

The length of the substituted first $m$ symbols is

$$
L(m)=m+Y(m),
$$

because only $3$ produces two symbols.

Each substituted symbol produces exactly one non-$1$, and that symbol comes first. Therefore

$$
X(L(m))=m,\qquad X(L(m)+1)=m+1.
$$

For any $n$, putting $m=X(n)$ gives

$$
L(m)\in\{n,n+1\}.
\tag{2}
$$

Also,

$$
Y(L(m))=X(m),
$$

since a substituted block contains a $3$ precisely when its original symbol is $2$ or $3$.

If $L(X(n))=n+1$, the sole intervening symbol is $1$, which contributes nothing to $Y$. Thus, in either case,

$$
\boxed{Y(n)=X(X(n)).}
\tag{3}
$$

Now take $m=X(n-1)$. By (2),

$$
L(m)\in\{n-1,n\}.
$$

If $L(m)=n-1$, the next symbol is a non-$1$, and $X(n)=m+1$. If $L(m)=n$, the next symbol is the trailing $1$ of a block $31$, and $X(n)=m$.

In both cases,

$$
\begin{aligned}
X(n)&=n-L(m)+m\\
&=n-Y(m)\\
&=n-X(X(m))\\
&=n-X(X(X(n-1))).
\end{aligned}
$$

Since $X(0)=0$, this is exactly Hofstadter's recurrence. Hence $X=H$. $\square$

## 2. Extracting the main term

Here is where your idea becomes particularly effective.

Because

$$
\alpha^3=1-\alpha,
$$

equation (1) gives

$$
\boxed{
H(n)-\alpha n=\alpha^3n-C(n).
}
\tag{4}
$$

Assign each letter a signed weight

$$
\omega(1)=-\alpha,\qquad
\omega(2)=\omega(3)=\alpha^3.
$$

Then

$$
\boxed{
H(n)-\alpha n=\sum_{i=0}^{n-1}\omega(w_i).
}
\tag{5}
$$

This is exactly the kind of representation you suggested:

$$
\sum_i(-1)^{a_i}b_i,
$$

where the sign is combinatorial and $b_i$ belongs to the two-element set $\{\alpha,\alpha^3\}$.

There is also an exact floor identity. Since $n\ge1$ and $\alpha$ is irrational,

$$
\lfloor\alpha n\rfloor
=n-\lfloor\alpha^3n\rfloor-1.
$$

Therefore

$$
\boxed{
H(n)-\lfloor\alpha n\rfloor
=1+\lfloor\alpha^3n\rfloor-C(n).
}
\tag{6}
$$

It remains to show that this integer is either zero or one.

## 3. The algebraic cancellation

Write

$$
d_j=\sum_{c\in W_j}\omega(c).
$$

Thus $d_j$ is the signed discrepancy of a complete substitution block.

The substitution immediately gives

$$
W_{j+3}=W_{j+2}W_j,
$$

and hence

$$
d_{j+3}=d_{j+2}+d_j.
\tag{7}
$$

The first values are

$$
\begin{aligned}
d_0&=1-\alpha,\\
d_1&=1-2\alpha,\\
d_2&=2-3\alpha,\\
d_3&=3-4\alpha,\\
d_4&=4-6\alpha.
\end{aligned}
$$

Their generating function is

$$
\sum_{j\ge0}d_jz^j
=
\frac{(1-\alpha)-\alpha z+(1-\alpha)z^2}
{1-z-z^3}.
$$

Now the crucial cancellation occurs:

$$
1-z-z^3
=
(1-z/\alpha)(1+\alpha^2z+\alpha z^2).
$$

The numerator contains exactly the same factor. Cancelling gives

$$
\boxed{
\sum_{j\ge0}d_jz^j
=
\frac{(1-\alpha)+(\alpha^2-\alpha)z}
{1+\alpha^2z+\alpha z^2}.
}
\tag{8}
$$

This is the essential extraction of the main term. The expanding real-root contribution has disappeared.

Equating coefficients yields the contracting recurrence

$$
\boxed{
d_{j+2}=-\alpha^2d_{j+1}-\alpha d_j.
}
\tag{9}
$$

Iterating five steps and reducing with $\alpha^3=1-\alpha$ gives

$$
\boxed{
d_{j+5}=-(2\alpha-1)d_j
+(1-2\alpha^2)d_{j+1}.
}
\tag{10}
$$

Put

$$
u=2\alpha-1,\qquad v=1-2\alpha^2.
$$

Both are positive, and

$$
u+v=2\alpha(1-\alpha)<\frac12.
$$

Therefore

$$
\boxed{
|d_{j+5}|\le u|d_j|+v|d_{j+1}|.
}
\tag{11}
$$

This is a strong contraction, obtained entirely through elementary algebra. In particular, the block discrepancies are absolutely summable.

## 4. An elementary bound on all prefixes

Let $P_j$ and $Q_j$ be the maximum and minimum discrepancy over all prefixes of $W_j$, including the empty prefix.

From $W_{j+3}=W_{j+2}W_j$,

$$
\begin{aligned}
P_{j+3}&=\max(P_{j+2},d_{j+2}+P_j),\\
Q_{j+3}&=\min(Q_{j+2},d_{j+2}+Q_j).
\end{aligned}
$$

Since the words are nested prefixes,

$$
P_j\le P_{j+2},\qquad Q_j\ge Q_{j+2}.
$$

Consequently,

$$
\begin{aligned}
P_{j+3}&\le P_{j+2}+(d_{j+2})_+,\\
Q_{j+3}&\ge Q_{j+2}-(-d_{j+2})_+.
\end{aligned}
$$

The three-letter word $W_2=312$ has

$$
P_2=d_0,\qquad Q_2=d_1,
$$

with $d_0>0$ and $d_1<0$.

Induction therefore gives, for every prefix of the infinite word,

$$
\boxed{
-\sum_{j\ge0}(-d_j)_+
\le H(n)-\alpha n
\le\sum_{j\ge0}(d_j)_+.
}
\tag{12}
$$

Notice that we have not decomposed $n$ into Narayana numbers. This follows solely from the recursive concatenation of words.

### Bounding the positive and negative masses

Put

$$
S=\sum_{j\ge0}|d_j|,
\qquad
T=\sum_{j\ge0}d_j.
$$

The first five $d_j$ have signs $+,-,-,+,-$. Thus

$$
\sum_{j=0}^{4}|d_j|=6\alpha-3.
$$

Summing (11) gives

$$
S-(6\alpha-3)
\le uS+v(S-d_0).
$$

Hence

$$
S\le M:=
\frac{6\alpha-3-(1-2\alpha^2)(1-\alpha)}
{1-2\alpha+2\alpha^2}.
\tag{13}
$$

Meanwhile, putting $z=1$ into (8),

$$
\boxed{
T=\frac{(1-\alpha)^2}{1+\alpha+\alpha^2}.
}
\tag{14}
$$

Therefore

$$
\begin{aligned}
\sum(d_j)_+&=\frac{S+T}{2}
\le\frac{M+T}{2},\\
\sum(-d_j)_+&=\frac{S-T}{2}
\le\frac{M-T}{2}.
\end{aligned}
$$

A direct algebraic simplification gives, with

$$
D=(1+\alpha+\alpha^2)(1-2\alpha+2\alpha^2)>0,
$$

the identities

$$
\boxed{
2-M-T=\frac{2(1+2\alpha-5\alpha^2)}{D}
}
$$

and

$$
\boxed{
2-M+T=\frac{4(3\alpha-2)}{D}.
}
$$

Both are positive.

Indeed, the defining cubic gives

$$
\frac23<\alpha<\frac{11}{16},
$$

so $3\alpha-2>0$ and

$$
1+2\alpha-5\alpha^2
>
1+2\frac{11}{16}-5\left(\frac{11}{16}\right)^2
=\frac3{256}>0.
$$

Thus both signed masses are strictly less than one. By (12),

$$
\boxed{-1<H(n)-\alpha n<1.}
\qquad\square
$$

Numerically, the proof actually gives the slightly stronger bounds

$$
\boxed{
-0.922773<H(n)-\alpha n<0.969757.
}
$$

These are not the optimal discrepancy bounds, but they suffice to prove the floor theorem.

## 5. The resulting exact correction formula

Combining the theorem with (6) gives

$$
\boxed{
H(n)=\lfloor\alpha n\rfloor+\varepsilon(n),
}
$$

where

$$
\boxed{
\varepsilon(n)
=
1+\lfloor\alpha^3n\rfloor-C(n)
\in\{0,1\}.
}
$$

Here $C(n)$ is obtained from the simple substitution

$$
3\to31,\quad1\to2,\quad2\to3.
$$

This formula is exact, combinatorial, and does not rely on numerical evaluation of the nested recurrence.
