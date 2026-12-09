# Coefficient-field and dicyclic refinements for CM period comparisons

November 2026 research draft.

## 1. A stronger coefficient theorem for abelian CM

The proposed extension concerns the rational-coefficient restriction in the abelian CM period comparison.

### Proposed theorem

Let $E/\mathbb Q$ be a finite abelian CM field. Let $B/\overline{\mathbb Q}$ be isogenous to a product of abelian varieties with CM by fields embedded in $E$.

Let $L\subseteq\overline{\mathbb Q}$ be the Betti coefficient field, and suppose that

$$
E\cap L=\mathbb Q
\qquad\text{or}\qquad
E\cap L\text{ is imaginary quadratic}.
$$

Then

$$
\boxed{
G_{\mathrm{dRB},L}(B)=\operatorname{MT}(B)_L.
}
$$

Here the geometric base field remains $\overline{\mathbb Q}$; $L$ changes the Betti coefficients. The statement permits finite or infinite algebraic $L$.

The established inputs are already available with these coefficients. Kreutz–Shen–Vial’s Theorem 5.12 gives connectedness and reductivity, the inclusion in $\operatorname{MT}(B)_L$, equality of endomorphism algebras, and determinant surjectivity for arbitrary $L$. 

### Why the disjoint case follows immediately

Write

$$
G=\operatorname{Gal}(E/\mathbb Q).
$$

For the product $A_E$ over all CM types of $E$, the character calculation in the paper gives

$$
X^*(\operatorname{MT}(A_E))_{\mathbb Q}
\simeq
\mathbb Q\,1_G\oplus\mathbb Q[G]^-,
$$

where complex conjugation acts by $-1$ on the second summand.

Let $\Lambda$ be the lattice of characters trivial on $G_{\mathrm{dRB},L}(A_E)$. Its Galois stability is now under

$$
\operatorname{Gal}(\overline{\mathbb Q}/L).
$$

The image of this group on $E$ is

$$
\operatorname{Gal}(E/(E\cap L)).
$$

Consequently, when $E\cap L=\mathbb Q$, **the relation lattice has exactly the same $G$-stability as in the rational proof**. The character lattice remains an integral lattice, and its rational span remains a $\mathbb Q[G]$-module; extending the Betti coefficient field does not change this point.

The rest of the proof carries over:

- determinant surjectivity excludes the constant character component;
- multiplicity freeness makes a nonzero relation space contain an entire simple component;
- the small-coefficient lemma produces a difference of two CM-type weights inside that component;
- this would create an extra endomorphism of $H^1$, contradicting full faithfulness.

This already strengthens the main theorem in every dimension.

### The imaginary quadratic case is stronger still

Suppose

$$
E\cap L=K
$$

is imaginary quadratic, and put

$$
H=\operatorname{Gal}(E/K).
$$

Complex conjugation $c$ does not belong to $H$. Since $G$ is abelian,

$$
G=H\times\langle c\rangle.
$$

Restriction to $H$ therefore gives

$$
\left(\mathbb Q\,1_G\oplus\mathbb Q[G]^-\right)\big|_H
\simeq
\mathbb Q\oplus\mathbb Q[H].
$$

Every nontrivial rational simple $H$-module occurs once. The only repeated component is the two-dimensional trivial component

$$
W_0=\operatorname{span}_{\mathbb Q}\{1_H,1_{cH}\}.
$$

That exception has a geometric explanation which supplies the missing arithmetic input. The CM type $H\subset G$ is induced from $K$, so its abelian variety is isogenous to a power of a $K$-CM elliptic curve $C$. The character space pulled back from $\operatorname{MT}(C)$ is precisely $W_0$.

Chudnovsky’s theorem gives the full de Rham–Betti group of this CM elliptic curve with arbitrary algebraic coefficients. Thus no nonzero relation can survive in $W_0$. This single-elliptic-curve input is explicitly recorded in KSV’s proof of Theorem 5.13. 

For the other components, the small-coefficient construction still works. Choose a character of $H$ with cyclic quotient $C_n$, and in that quotient form

$$
y=\prod_{p\mid n}(1-h_p),
$$

where $h_p$ has order $p$. Its Fourier support consists exactly of the faithful characters, and its coefficients lie in $\{0,\pm1\}$. Pull it back to $H$, obtaining $f$, and extend it to $G$ by

$$
x(h)=f(h),\qquad x(ch)=-f(h).
$$

Then $x$ is a difference of two CM-type indicators. The original endomorphism contradiction excludes the corresponding relation component.

This eliminates every possible component of $\Lambda_{\mathbb Q}$.

### Why this is a meaningful improvement

For example, take

$$
E=\mathbb Q(\zeta_7),\qquad
L=\mathbb Q(\sqrt{-7}).
$$

The theorem now supplies equality with these nonrational Betti coefficients for all the relevant CM factors and their products inside this common field.

The distinction between imaginary and real quadratic intersection matters. An imaginary quadratic intersection leaves only the two-dimensional exceptional component above, which an actual CM elliptic factor controls. A real quadratic intersection generally produces repeated nontrivial components instead.

For common CM fields of degree greater than two, this still does not reach $L=\overline{\mathbb Q}$. But it materially improves the paper’s stated coefficient boundary.

---

## 2. The nonabelian extension reaches every dicyclic group

The earlier $Q_8$ observation can be expanded considerably.

### Proposed theorem

Let $E/\mathbb Q$ be a Galois CM field with

$$
\operatorname{Gal}(E/\mathbb Q)\simeq
\operatorname{Dic}_n
=
\langle a,b\mid
a^{2n}=1,\quad b^2=a^n,\quad bab^{-1}=a^{-1}
\rangle,
\qquad n\ge2.
$$

Let $B$ have CM factors whose CM fields embed in this **one common field $E$**. Then

$$
\boxed{
G_{\mathrm{dRB}}(B)=\operatorname{MT}(B).
}
$$

The same equality holds with coefficients $L$ whenever

$$
E\cap L=\mathbb Q.
$$

This includes the generalized quaternion groups $Q_8,Q_{16},Q_{32},\ldots$, as well as the other dicyclic groups.

### The geometric calculation already works without commutativity

The relevant identity from the all-types construction is

$$
w([\tau]_\Psi)(s)
=
1_\Psi(s^{-1}\tau)
=
1_{\tau\Psi^{-1}}(s).
$$

It does not require $G$ to be abelian.

Because complex conjugation $c$ is central, inversion and translation preserve CM types. Every CM-type indicator still occurs among the weights, so

$$
X^*(\operatorname{MT}(A_E))_{\mathbb Q}
=
\mathbb Q\,1_G\oplus\mathbb Q[G]^-.
$$

The remaining question is representation theoretic: does every possible nonzero relation submodule contain a difference of CM-type weights?

For dicyclic groups, the answer is yes.

### The odd group algebra is a product of division algebras

Put

$$
C=\langle a\rangle,\qquad c=a^n.
$$

The $c$-odd part of $\mathbb Q[C]$ has cyclotomic components

$$
L_d=\mathbb Q(\zeta_d),
\qquad
d\mid 2n,\quad \frac{2n}{d}\text{ odd}.
$$

The condition on $d$ says exactly that $c$ acts as $-1$.

The corresponding full block in $\mathbb Q[G]$ is

$$
D_d=L_d\oplus L_db,
$$

with multiplication determined by

$$
b^2=-1,\qquad bu=\bar u b.
$$

For $d>2$, this is a quaternion algebra over the totally real field

$$
L_d^+=\mathbb Q(\zeta_d+\zeta_d^{-1}).
$$

Its reduced norm is

$$
\operatorname{Nrd}(u+vb)=u\bar u+v\bar v.
$$

Under every real embedding of $L_d^+$, this becomes

$$
|u|^2+|v|^2.
$$

It is nonzero whenever $u+vb\ne0$. Hence $D_d$ is a division algebra. When $d=2$, the block is the field $\mathbb Q(i)$, which has the same required simplicity property.

Therefore

$$
\mathbb Q[G]^-
$$

is a direct sum of pairwise nonisomorphic simple rational left modules, each occurring once.

This is the crucial replacement for the abelian group-algebra argument.

### Each block has the required small-coefficient vector

Apply the cyclic small-coefficient lemma inside $C$, selecting the order-$d$ cyclotomic component. It produces

$$
0\ne x_d\in \mathbb Q[C]e_d\subseteq D_d
$$

with coefficients in $\{0,\pm1\}$.

Since $cx_d=-x_d$, it is a difference of two CM-type indicators. Thus every nonzero odd relation component contains the exact kind of weight difference needed for the full-faithfulness contradiction.

The determinant excludes the constant component; the weight-difference argument excludes every odd component. This proves the asserted equality.

### Scope of the improvement

This gives an infinite family of nonabelian Galois groups using the same transcendence inputs as the original paper. For example, the odd block for $Q_{16}$ is a quaternion division algebra over $\mathbb Q(\sqrt2)$, of dimension eight over $\mathbb Q$.

The common-field hypothesis is essential to this argument. Products whose CM fields have separate dicyclic Galois closures may have a compositum with a different group. The theorem applies when the factors lie in a common $E$ of the stated type.

Also, the statement is about any Galois CM field with this group; the argument above does not construct such a field for every $n$.

---
