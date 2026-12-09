# A randomized Fibonacci sequence: moments and growth bounds

The account of prior work in the companion coupling note updates the attribution of the second-moment exponent. Recovered from the October discussion “Asymptotic Analysis Addition”.

## 1. An elementary derivation of the asymptotic constant

Your identity

$$
g(n)=2L_{n-2}^{-1}(-1)
$$

immediately gives the finite sum

$$
\boxed{
g(n)=2\sum_{k=0}^{n-3}
\frac{\binom{n-3}{k}}{(k+1)!},
\qquad n\ge3.
}
$$

Set $N=n-3$. Compare this with

$$
T_N=\sum_{k=0}^{\infty}\frac{N^k}{k!(k+1)!}
=\frac{I_1(2\sqrt N)}{\sqrt N},
$$

where $I_1$ is the modified Bessel function.

The crucial observation is

$$
\binom Nk
=\frac{N^k}{k!}
\prod_{j=0}^{k-1}\left(1-\frac jN\right).
$$

The dominant terms of the Bessel series have $k\sim\sqrt N$. In precisely this range,

$$
\begin{aligned}
\log\prod_{j=0}^{k-1}\left(1-\frac jN\right)
&=-\frac{k(k-1)}{2N}+O\left(\frac{k^3}{N^2}\right)\\
&=-\frac12+o(1).
\end{aligned}
$$

Thus the finite sum is asymptotically $e^{-1/2}T_N$. Since

$$
I_1(2\sqrt N)\sim
\frac{e^{2\sqrt N}}{2\sqrt{\pi}N^{1/4}},
$$

we obtain

$$
g(n)\sim
2e^{-1/2}\frac{e^{2\sqrt N}}{2\sqrt\pi N^{3/4}}
\sim
\boxed{\frac{e^{2\sqrt n}}{\sqrt{\pi e}\,n^{3/4}}}.
$$

This provides a direct explanation for the otherwise slightly mysterious factor $e^{-1/2}$: it is the finite-population correction to the factorial ratio at the saddle $k\sim\sqrt n$.

The argument can be made rigorous by normalizing the Bessel summands into a probability distribution. Its index $K$ satisfies $K/\sqrt N\to1$ in probability, and the product above is bounded by $1$, so bounded convergence applies.

This proof avoids the Wong–Li difference-equation theory entirely.

A related minor addition is the correctly indexed ordinary generating function:

$$
\boxed{
\sum_{n\ge1}g(n)z^{n-1}
=1-z+2z\exp\left(\frac{z}{1-z}\right).
}
$$

It reconciles the original initial conditions $g(1)=g(2)=1$ with the Laguerre representation, which applies from $n=3$ onward. The generating function in the first MathOverflow answer has an indexing/initial-condition mismatch, as its own correction notice suggests.

## 2. Second-moment asymptotics

Write $F_n=f(n)$, and put

$$
H_n=\sum_{j=1}^{n-1}F_j,
\qquad
Q_n=\sum_{j=1}^{n-1}F_j^2.
$$

Introduce the four deterministic sequences

$$
a_n=\mathbb E F_n^2,\quad
b_n=\mathbb E(F_nH_n),\quad
c_n=\mathbb E H_n^2,\quad
d_n=\mathbb E Q_n.
$$

Conditional expectation gives the exact closed system

$$
\boxed{
\begin{aligned}
a_{n+1}&=a_n+\frac{2b_n+d_n}{n-1},\\
b_{n+1}&=b_n+a_n+\frac{b_n+c_n}{n-1},\\
c_{n+1}&=c_n+2b_n+a_n,\\
d_{n+1}&=d_n+a_n,
\end{aligned}
}
\qquad n\ge2,
$$

with $a_2=b_2=c_2=d_2=1$.

The remarkable point is that this system leads to an algebraic stretched-exponential growth constant.

Proposition. Define

$$
\alpha=\sqrt{\frac{5+\sqrt{17}}2}.
$$

Then

$$
\boxed{
\log\mathbb E[F_n^2]
=2\alpha\sqrt n+O(\log n).
}
$$

### Proof

Normalize the moment vector by setting

$$
V_n=
\begin{pmatrix}
a_n\\ b_n/\sqrt n\\ c_n/n\\ d_n/\sqrt n
\end{pmatrix}.
$$

The exact recurrence implies

$$
V_{n+1}=
\left(I+\frac{M}{\sqrt n}+O(n^{-1})\right)V_n,
$$

where

$$
M=
\begin{pmatrix}
0&2&0&1\\
1&0&1&0\\
0&2&0&0\\
1&0&0&0
\end{pmatrix}.
$$

Its characteristic polynomial is

$$
\det(\lambda I-M)=\lambda^4-5\lambda^2+2.
$$

The Perron eigenvalue is exactly $\alpha$.

Let $u$ be a strictly positive left Perron eigenvector and set $T_n=u^TV_n$. Because every component of $V_n$ is nonnegative,

$$
T_{n+1}
=\left(1+\frac{\alpha}{\sqrt n}
+O(n^{-1})\right)T_n.
$$

Consequently,

$$
\log T_n=2\alpha\sqrt n+O(\log n).
$$

Finally, monotonicity of $F_n$ gives

$$
F_i\le F_n\qquad(i\le n),
$$

and hence each component of $V_n$ is at most a polynomial factor times $a_n$. Conversely $a_n$ is itself a component of $V_n$. Thus

$$
\log a_n=\log T_n+O(\log n),
$$

proving the proposition.

### Consequence: the expectation conceals enormous fluctuations

Your original asymptotic gives

$$
\log(\mathbb EF_n)^2=4\sqrt n+O(\log n).
$$

Combining this with the proposition,

$$
\boxed{
\log\left(
\frac{\operatorname{Var}(F_n)}
{(\mathbb EF_n)^2}
\right)
=
(2\alpha-4)\sqrt n+O(\log n).
}
$$

The relative variance therefore diverges at a stretched-exponential rate.

This is an important qualitative addition to the post. Its relative standard deviation grows like

$$
\exp\bigl(0.1357792050\ldots\sqrt n+O(\log n)\bigr).
$$

It does not by itself prove that a typical realization has a different exponential growth constant, but it makes that question particularly interesting.

### A sharper expansion

The same matrix admits a second-order expansion

$$
V_{n+1}=
\left(I+\frac{M}{\sqrt n}+\frac Nn+O(n^{-3/2})\right)V_n,
$$

with

$$
N=
\begin{pmatrix}
0&0&0&0\\
0&1/2&0&0\\
1&0&-1&0\\
0&0&0&-1/2
\end{pmatrix}.
$$

Formal projection onto the Perron eigenspace gives the following proposed refinement

$$
\boxed{
\mathbb EF_n^2
\sim C_2\,n^{-\frac32-\frac{9}{4\sqrt{17}}}
e^{2\alpha\sqrt n},
}
$$

for some positive constant $C_2$ determined by the initial conditions.

The power of $n$ comes from the left-right Perron projection of $N$, minus $\alpha^2/2$ from expanding the logarithm of the leading recurrence factor. This refinement requires a standard asymptotic diagonalization argument; the preceding logarithmic theorem has the self-contained proof above.

Numerical iteration of the exact moment recurrence gives $C_2$ approximately $0.365$. That numerical value is not an identified closed form.

## 3. Almost-sure growth bounds for the random sequence

There is another result that follows from a relatively simple block argument.

Proposition. Assuming the random choices are independent, we have, almost surely,

$$
\boxed{
0.767248\ldots
\le
\liminf_{n\to\infty}\frac{\log F_n}{\sqrt n}
\le
\limsup_{n\to\infty}\frac{\log F_n}{\sqrt n}
\le 2.
}
$$

Thus the original random sequence has stretched-exponential growth almost surely, not merely in expectation.

### Upper bound

For every $\varepsilon>0$, Markov's inequality and your asymptotic formula give

$$
\begin{aligned}
\mathbb P\left(
F_n\ge e^{(2+\varepsilon)\sqrt n}
\right)
&\le
e^{-(2+\varepsilon)\sqrt n}\mathbb EF_n\\
&=O\left(n^{-3/4}e^{-\varepsilon\sqrt n}\right).
\end{aligned}
$$

The right-hand side is summable. Therefore Borel–Cantelli gives

$$
\limsup_{n\to\infty}\frac{\log F_n}{\sqrt n}\le2
\quad\text{a.s.}
$$

### Lower bound

Fix $c>0$ and partition the indices into blocks with endpoints

$$
m_k=\lfloor c^2k^2\rfloor.
$$

Let $X_k$ count the times, during the block from $m_k$ to $m_{k+1}-1$, that the randomly chosen index falls in the preceding block $[m_{k-1},m_k-1]$.

Every such choice contributes at least $F_{m_{k-1}}$, so

$$
F_{m_{k+1}}
\ge F_{m_k}+X_kF_{m_{k-1}}.
$$

The random variables $X_k$ are independent, and a standard Poisson approximation gives

$$
X_k\xrightarrow{d}\operatorname{Poisson}(4c^2).
$$

In particular, applying the preceding inequality to alternate blocks,

$$
F_{m_{2j+2}}
\ge (1+X_{2j+1})F_{m_{2j}}.
$$

Multiplying these inequalities, taking logarithms, and using a strong law for the independent variables $\log(1+X_{2j+1})$, we obtain

$$
\liminf_{n\to\infty}
\frac{\log F_n}{\sqrt n}
\ge
\frac{\mathbb E\log(1+P_x)}{\sqrt x},
$$

where $P_x$ is Poisson with mean $x=4c^2$.

This holds for every fixed $x>0$. Hence

$$
\boxed{
\liminf_{n\to\infty}
\frac{\log F_n}{\sqrt n}
\ge
\sup_{x>0}
\frac{\mathbb E\log(1+\operatorname{Poisson}(x))}
{\sqrt x}
\approx0.767248.
}
$$

The numerical maximum occurs near $x=5.5071$.

This is a fully probabilistic theorem obtained without special functions or general random-recurrence machinery.

## 4. The natural remaining question

Your original post asks how large $F_n$ should be. The mean is now completely understood, but the preceding results suggest that a more interesting target is the *quenched growth exponent*:

$$
\boxed{
\text{Does }\quad
\frac{\log F_n}{\sqrt n}\longrightarrow\gamma
\quad\text{almost surely}
}
$$

for some deterministic $\gamma$?

If so, determine $\gamma$, and in particular whether $\gamma<2$.

The second-moment result does not establish that strict inequality: a rapidly growing relative variance is compatible with several different forms of typical behavior.

There is also a combinatorial interpretation worth mentioning. Construct a directed acyclic graph by giving vertex $n+1$ two outgoing edges, one to $n$ and one to the uniformly selected earlier vertex. Then $F_n$ counts the directed paths from vertex $n$ terminating at vertices $1$ or $2$. The first moment counts paths on average, while the second moment counts ordered pairs of paths and detects correlations arising from shared edges.

That interpretation suggests developing a higher-moment hierarchy, with a finite-dimensional matrix for each positive integer moment and an associated Perron growth exponent. It also connects the question to the broader study of random recursive directed acyclic graphs.

Some related random-sequence models were studied by Austin and Rodgers in *Growth of Random Sequences* (2006), although I have not verified whether they cover this exact recurrence or its almost-sure growth.
