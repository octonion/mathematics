# Fibonacci floors for G and F/M

## Theorem

Let

$$
G(0)=0,\qquad G(n)=n-G(G(n-1)).
$$

Then

$$
\boxed{G(n)=\lfloor\alpha(n+1)\rfloor},
\qquad \alpha=\frac{\sqrt5-1}{2}.
$$

### Proof

We use induction. The case $n=0$ is immediate.

Assume the formula holds for all indices less than $n$. Write

$$
\alpha n=k+\varepsilon,
\qquad k=\lfloor\alpha n\rfloor,\quad 0\le\varepsilon<1.
$$

By induction,

$$
G(n-1)=k.
$$

Now compute the nested argument:

$$
\begin{aligned}
\alpha(k+1)
&=\alpha(\alpha n-\varepsilon+1)\\
&=\alpha^2n+\alpha(1-\varepsilon)\\
&=n-\alpha n+\alpha(1-\varepsilon)\\
&=n-k+\alpha-(1+\alpha)\varepsilon.
\end{aligned}
$$

Thus

$$
G(k)=n-k+\lfloor\alpha-(1+\alpha)\varepsilon\rfloor.
$$

Since $1+\alpha=1/\alpha$ and $1-\alpha=\alpha^2$, there are just two possibilities.

If $0\le\varepsilon<\alpha^2$, then

$$
0<\alpha-(1+\alpha)\varepsilon<1,
$$

so $G(k)=n-k$.

If $\alpha^2<\varepsilon<1$, then

$$
-1<\alpha-(1+\alpha)\varepsilon<0,
$$

so $G(k)=n-k-1$.

The boundary $\varepsilon=\alpha^2$ cannot occur, since it would imply $\alpha(n+1)$ is an integer.

Consequently,

$$
G(n)=n-G(k)
=
\begin{cases}
k,&\varepsilon<\alpha^2,\\
k+1,&\varepsilon>\alpha^2.
\end{cases}
$$

But this is precisely

$$
\lfloor\alpha(n+1)\rfloor
=\lfloor k+\varepsilon+\alpha\rfloor,
$$

because $1-\alpha=\alpha^2$. This completes the induction. $\square$

## Fibonacci boundary corrections

Put

$$
\alpha=\frac{\sqrt5-1}{2},
\qquad
G(n)=\lfloor\alpha(n+1)\rfloor,
$$

and let $F_k$ denote the Fibonacci numbers, with $F_1=F_2=1$.

Then

$$
\boxed{
\begin{aligned}
F(n)&=\lfloor\alpha(n+1)\rfloor+
\mathbf1_{\{n+1=F_{2k}\text{ for some }k\ge1\}},\\
M(n)&=\lfloor\alpha(n+1)\rfloor-
\mathbf1_{\{n+1=F_{2k+1}\text{ for some }k\ge1\}}.
\end{aligned}
}
$$

These formulas were proved by Thomas Stoll in *On Hofstadter's Married Functions*, published in the *Fibonacci Quarterly* $2008/2009).

In particular,

$$
\boxed{
F(n)-M(n)=
\begin{cases}
1,&n+1\text{ is Fibonacci},\\
0,&\text{otherwise}.
\end{cases}
}
$$

The initial terms already show the sparse correction:

| $n$ | $G(n)$ | $F(n)$ | $M(n)$ |
|--------|--------|--------|--------|
| 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 |
| 2 | 1 | 2 | 1 |
| 4 | 3 | 3 | 2 |
| 7 | 4 | 5 | 4 |
| 12 | 8 | 8 | 7 |
| 20 | 12 | 13 | 12 |
| 33 | 21 | 21 | 20 |

The remarkable part is that the corrections alternate between $F$ and $M$ according to Fibonacci-index parity.

## Why your remainder trick detects the Fibonacci exceptions

The key identity is

$$
\boxed{
\alpha F_k=F_{k-1}+(-1)^{k-1}\alpha^k.
}
\tag{1}
$$

It follows immediately from the Fibonacci recurrence and $\alpha^2+\alpha=1$.

This is exactly your floor-extraction principle: the principal term is an integer, and the remainder is an explicitly signed quantity of magnitude less than one.

For even $k$,

$$
\alpha F_k=F_{k-1}-\alpha^k,
$$

whereas for odd $k$,

$$
\alpha F_k=F_{k-1}+\alpha^k.
$$

Therefore

$$
\boxed{
G(F_k-1)=
\begin{cases}
F_{k-1}-1,&k\text{ even},\\
F_{k-1},&k\text{ odd},\ k\ge3.
\end{cases}
}
\tag{2}
$$

The alternating sign explains why corrections appear in different sequences according to Fibonacci parity.

### A shorter route to the proof

Write

$$
F(n)=G(n)+u(n),\qquad
M(n)=G(n)-v(n),
$$

where $u,v$ are the two Fibonacci indicator functions above.

Put $k=\lfloor\alpha n\rfloor=G(n-1)$. Using the $G$\-recurrence, substitution into the coupled recurrences gives

$$
\boxed{
u(n)=v(k+u(n-1))
-\bigl[G(k+u(n-1))-G(k)\bigr]
}
$$

and

$$
\boxed{
v(n)=u(k-v(n-1))
-\bigl[G(k)-G(k-v(n-1))\bigr].
}
$$

These are exact integer identities. All the linear terms have disappeared.

Now identity (1), together with the elementary inequalities defining a floor, gives the following facts for the relevant indices $n\ge4$:

$$
\begin{aligned}
u(\lfloor\alpha n\rfloor)=1
&\iff n=F_{2j+1}-1,\\
v(\lfloor\alpha n\rfloor)=1
&\iff n\in\{F_{2j}-1,F_{2j}\},
\end{aligned}
$$

with Fibonacci indices in the applicable ranges.

There are only two further boundary effects:

- At $n=F_{2j}$, the previous Female correction shifts the nested argument upward by one, but $G$ is constant across that shift.
- At $n=F_{2j+1}$, the previous Male correction shifts the argument downward by one; the corresponding unit jump of $G$ cancels the correction.

Away from these Fibonacci boundaries, both correction recurrences reduce simply to $u(n)=v(k)$ and $v(n)=u(k)$. At the boundaries, the two observations above give the required values. Checking $n=0,1,2,3$ completes the induction.

This appears to compress the main proof into a small collection of elementary floor identities. It uses the same essential mechanism as Stoll's proof, so I would regard it as a streamlined presentation rather than a new theorem.
