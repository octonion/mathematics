# Word descriptions for the G, F, M and H recurrences

## 1. The four sequences as words

For a nondecreasing integer sequence $A(n)$ with increments in $\{0,1\}$, define

$$
a_n=A(n+1)-A(n).
$$

Then

$$
\boxed{A(n)=A(0)+\sum_{j=0}^{n-1}a_j.}
$$

Thus the original sequence becomes a prefix count of an infinite binary word.

### $G$: The Fibonacci word

Set

$$
g_n=G(n+1)-G(n).
$$

We obtain

$$
g=10110101101101011010\cdots
$$

This is the fixed point of

$$
\boxed{1\mapsto10,\qquad 0\mapsto1.}
$$

It is a Sturmian word, and

$$
G(n)=\sum_{j<n}g_j
=\lfloor\alpha(n+1)\rfloor,
\qquad \alpha^2+\alpha=1.
$$

Its prefix discrepancy is controlled exactly by a fractional part.

### $F,M$: Fibonacci words with local swaps

This is perhaps the most striking connection.

Recall the exact formulas

$$
\begin{aligned}
F(n)&=G(n)+\mathbf1_{\{n+1=F_{2k}\}},\\
M(n)&=G(n)-\mathbf1_{\{n+1=F_{2k+1}\}}.
\end{aligned}
$$

The indicator corrections occur at isolated Fibonacci indices.

Consider the increment words

$$
f_n=F(n+1)-F(n),\qquad
m_n=M(n+1)-M(n).
$$

A correction at $n=r$ changes exactly two adjacent increments:

$$
a_{r-1}\longmapsto a_{r-1}+1,\qquad
a_r\longmapsto a_r-1
$$

for a positive correction, and conversely for a negative correction.

Therefore:

- The Female word is obtained from the Fibonacci word by changing its initial $1$ to $0$, then replacing $01\mapsto10$ at the boundaries $r=F_{2k}-1$, $k\ge2$.
- The Male word is obtained by replacing $10\mapsto01$ at $r=F_{2k+1}-1$, $k\ge1$.

These really are valid swaps. The identity

$$
\alpha F_k=F_{k-1}+(-1)^{k-1}\alpha^k
$$

shows directly that the two letters straddling $F_k-1$ are $01$ when $k$ is even and $10$ when $k$ is odd.

Thus **the Female–Male sequences are sparse adjacent-transposition perturbations of a single Sturmian word**.

This gives a particularly transparent combinatorial interpretation of their Fibonacci corrections.

### $H$: A three-letter substitution

For $H$, consider

$$
3\mapsto31,\qquad 1\mapsto2,\qquad2\mapsto3.
$$

Its fixed point begins

$$
w=3123313123123312\cdots
$$

Replacing $1$ by $0$ and both $2,3$ by $1$ gives

$$
h=1011101011011101\cdots
$$

Then

$$
\boxed{H(n)=\sum_{j<n}h_j.}
$$

Unlike $G$'s word, this binary word is not Sturmian: it contains both $111$ and $010$, so it is not balanced.

Yet its prefix discrepancy still satisfies

$$
-1<H(n)-\alpha n<1,
\qquad \alpha^3+\alpha=1.
$$

This distinction is important. **Sturmian balance is sufficient for the particularly simple floor behavior of $G$, but it is not necessary for bounded prefix discrepancy.**

## 2. A general word representation for nested Hofstadter sequences

The most interesting observation is that the substitutions for $G$ and $H$ belong to a single family.

For $k\ge2$, consider

$$
\boxed{A_k(n)=n-A_k^{\circ k}(n-1),\qquad A_k(0)=0.}
$$

Thus $A_2=G$ and $A_3=H$.

Define a substitution on $\{1,\ldots,k\}$ by

$$
\boxed{
\sigma_k(i)=i+1\quad(i<k),\qquad
\sigma_k(k)=k1.
}
$$

Let $w_k$ be its infinite fixed point beginning with $k$.

Then the general identity is

$$
\boxed{
A_k(n)=\#\{0\le j<n:w_k(j)\ne1\}.
}
\tag{*}
$$

This family of morphic representations is known; it is developed systematically in Letouzey, Li and Steiner's 2026 paper, [Pointwise Order of Generalized Hofstadter Functions G, H, and Beyond](https://cs.uwaterloo.ca/journals/JIS/VOL29/Letouzey/letouzey3.html).

But the elementary reason (\*) holds is worth emphasizing.

Every substituted letter produces exactly one non-$1$ symbol, and the letter $k$ produces one additional $1$. Hence, if $X(n)$ counts non-$1$ symbols and $L(t)$ is the length of the substituted first $t$ letters,

$$
L(t)=t+\#\{\text{letters }k\text{ among the first }t\}.
$$

Successively counting letters at least $k,k-1,\ldots,2$ gives

$$
\#\{k\text{'s in the first }t\}=X^{\circ(k-1)}(t).
$$

The placement of the extra $1$ then implies

$$
X(n)=n-X^{\circ k}(n-1).
$$

So the nested recurrence emerges directly from the combinatorics of substitution lengths.

## 3. The unified remainder principle

For every one of these word representations, the corresponding remainder is a weighted prefix sum:

$$
\boxed{
A_k(n)-\alpha_k n
=
\sum_{j<n}
\left(\mathbf1_{\{w_k(j)\ne1\}}-\alpha_k\right),
}
$$

where

$$
\alpha_k^k+\alpha_k=1.
$$

That gives a natural hierarchy:

| Sequence | Word structure | Remainder mechanism |
|--------|--------|--------|
| $G$ | Fibonacci/Sturmian word | Fractional-part identity |
| $F,M$ | Sparse swaps of Fibonacci word | Fibonacci boundary corrections |
| $H$ | Three-letter substitution | Contracting signed block discrepancies |
| $A_k$ | $k$\-letter substitution | Higher-order discrepancy dynamics |

There is one important limitation: the sharp bounded-discrepancy phenomenon does not continue unchanged for all $k$. Letouzey's work finds a bound of size $2$ for $A_4$, but unbounded discrepancy for $A_5$.

That suggests a more fundamental research question than finding another floor formula:

**Which substitution systems have uniformly bounded weighted prefix sums, and can this be proved using an elementary signed-cancellation principle?**

Your floor-extraction trick and these word representations seem to be two views of the same mechanism. One works algebraically by removing the dominant term; the other works combinatorially by counting complete blocks and controlling their signed residues.

A particularly promising target would be a general elementary criterion on a substitution's finite blocks that guarantees

$$
\sup_n |A(n)-\alpha n|<\infty,
$$

and, ideally, gives the optimal bound using only finite inequalities. That would unify the proofs rather than merely the representations.
