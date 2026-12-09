# A conditional-expectation bound for star gluings

Application to [Exponential Parallel Repetition for All Multiplayer Games](https://github.com/google/gemini-math/tree/main/multi-player-parallel-repetition). The underlying probability inequality has not been checked for priority.

## 3. A concrete sharpening we can make

Here is the strongest mathematical takeaway from the examination.

### A conditional-expectation inequality

On a finite probability space, let $F\ge0$, let
$$
a=\mathbb EF>0,
$$
and let $Z_1,\dots,Z_L$ be arbitrary observations. Define
$$
g_i=\mathbb E[F\mid Z_i].
$$

Then
$$
\boxed{
\mathbb E\!\left[F\prod_{i=1}^{L}g_i\right]
\ge
(\mathbb EF)^{L+1}.
}
$$

No independence among the $Z_i$ is required.

**Proof.** Put
$$
J=\mathbb E\!\left[F\prod_i g_i\right].
$$
On points with positive probability where $F>0$, each $g_i>0$. Define $F/g_i=0$ when $g_i=0$. Hölder gives
$$
\begin{aligned}
a
&=
\mathbb E\!\left[
\left(F\prod_{i=1}^{L}g_i\right)^{1/(L+1)}
\prod_{i=1}^{L}
\left(\frac{F}{g_i}\right)^{1/(L+1)}
\right]\\
&\le
J^{1/(L+1)}
\prod_{i=1}^{L}
\left(\mathbb E\frac{F}{g_i}\right)^{1/(L+1)}.
\end{aligned}
$$
But
$$
\mathbb E\frac{F}{g_i}
=
\Pr(g_i>0)\le1.
$$
Hence $a\le J^{1/(L+1)}$, proving the claim.

### Applying it to the paper’s star gluing

Take $F=1_E$, where $E$ is success of the central copy. Write $a=\Pr(E)$. Under the paper’s sampling scheme, success of the center and all $L$ leaves has probability
$$
P_\star
=
\mathbb E\!\left[
1_E\prod_{i=1}^{L}\Pr(E\mid Z_i)
\right].
$$

The displayed Cauchy–Schwarz iteration in the paper yields $P_\star\ge a^{2^L}$. The inequality above gives the stronger estimate
$$
\boxed{P_\star\ge a^{L+1}.}
$$

For example, with ten leaves the exponent becomes $11$, instead of $1024$.

This is an elementary sharpening of the paper’s estimate. I would not claim that the underlying probability inequality is new to the literature: information-theoretic gluing arguments have substantial antecedents, including Szegedy’s work on Sidorenko-type inequalities.

### It simplifies the entire construction

The paper tracks three quantities: configuration size $|H|$, density exponent $w$, and minimum-mass exponent $p$.

With the improved gluing inequality, its recursively constructed configurations can maintain
$$
\boxed{w=p=|H|.}
$$

The base case has this property. Products preserve it. A star with $L$ leaves multiplies all three quantities by $L+1$.

Thus, writing $h=|H|$, the synchronization recursion can be expressed with one size parameter:
$$
L=\left\lfloor h^{h+1}\log d\right\rfloor+1,
\qquad
h_{\mathrm{new}}=(L+1)h^L.
$$
The coordinate-hitting rate becomes
$$
\gamma\ge \frac{\mu_{\min}^{h}}{h}.
$$

**This improves the finite estimates and simplifies the bookkeeping. It does not eliminate tower growth.** The large power needed at each synchronization stage remains.

### A stronger entropy form gives stability

The same inequality has a useful quantitative refinement.

Define a tilted probability measure by
$$
\frac{d\widehat P}{dP}=\frac{F}{a}.
$$
The likelihood ratio of the $Z_i$-marginal under $\widehat P$ relative to its original marginal is $g_i/a$. Consequently,
$$
\frac{J}{a^{L+1}}
=
\mathbb E_{\widehat P}
\exp\!\left(\sum_i\log\frac{g_i}{a}\right).
$$
Jensen therefore gives
$$
\boxed{
\log\frac{J}{a^{L+1}}
\ge
\sum_{i=1}^{L}
D\!\left(\widehat P_{Z_i}\,\middle\|\,P_{Z_i}\right).
}
$$

For an event $E$, this becomes
$$
\boxed{
P_\star
\ge
\Pr(E)^{L+1}
\exp\!\left[
\sum_i
D\!\left(
\mathcal L(Z_i\mid E)\,\middle\|\,\mathcal L(Z_i)
\right)
\right].
}
$$

Thus, if
$$
\log\frac{P_\star}{\Pr(E)^{L+1}}\le\delta,
$$
then every interface satisfies
$$
\left\|
\mathcal L(Z_i\mid E)-\mathcal L(Z_i)
\right\|_{\rm TV}
\le\sqrt{\delta/2}.
$$

Equality holds precisely when success is independent of each interface observation.

This gives an explicit interpretation of near equality: **conditioning on success barely changes the distribution of the information shared with each leaf.**
