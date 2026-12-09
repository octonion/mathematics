# Equidistribution and cyclic rank matching

The October discussion of integer parity led to a converse question. Given a coloring of the nonnegative integers with $m$ colors, when does some permutation rotate the colors by one, with controlled displacement? These working notes give the one-dimensional proofs. Higher-dimensional matching was left open in the discussion.

Let $A_j(N)$ count the integers of color $j$ in $[0,N)$. For a color occurring infinitely often let $a_{j,k}$ be the position of its $k$th occurrence, with $k$ starting at one and positions starting at zero.

**Bounded discrepancy.** If $|A_j(N)-N/m|\le D$ for all $j,N$, then $A_j(a_{j,k}+1)=k$ implies $|a_{j,k}+1-mk|\le mD$. Hence the rank matching $T(a_{j,k})=a_{j+1,k}$, with indices cyclic modulo $m$, is a bijection with $|T(n)-n|\le 2mD$.

Conversely, suppose $T$ rotates the colors and has displacement at most $C$. At most $C$ integers cross the right boundary of $[0,N)$ in either direction. Consequently $|A_j(N)-A_{j+1}(N)|\le C$. Comparing around the color cycle and averaging gives uniformly bounded discrepancy for each color.

**Optimal displacement.** When all colors occur infinitely often, the least possible supremum displacement over all color-rotating bijections is
$$\sup_{j,k}|a_{j,k}-a_{j+1,k}|,$$
allowing the value $+\infty$. Indeed, a bijection of displacement at most $C$ must map the first $k$ members of class $j$ into the first $a_{j,k}+C+1$ positions, so $a_{j+1,k}\le a_{j,k}+C$. Apply the same argument to its inverse for the reverse bound. The rank matching attains both bounds simultaneously.

**Natural densities.** All color classes have density $1/m$ exactly when some color-rotating bijection satisfies $T(n)-n=o(n)$. In one direction $a_{j,k}=mk+o(k)$ gives the required rank matching. In the other direction, given $0<\epsilon<1$, choose $M$ such that $|T(n)-n|\le\epsilon n$ for all $n\ge M$. Beyond the finitely many exceptions, points crossing the boundary $N$ must lie between $N/(1+\epsilon)$ and $N/(1-\epsilon)$. The number of crossing points is $O(\epsilon N)+O_M(1)$ for $\epsilon\le 1/2$. Letting $N$ increase and then $\epsilon$ decrease gives $A_{j+1}(N)-A_j(N)=o(N)$. Their sum is $N$. More generally, the rank matching between classes of positive densities $d_i,d_j$ satisfies $a_{j,k}/a_{i,k}\to d_i/d_j$.

**Approximate symmetry.** Let a group act transitively on $m$ points. Let $S$ be generators whose Schreier graph has undirected diameter $D$. Push a probability measure $\mu$ on the group forward by the orbit map to obtain $p$. If $\max_{s\in S}\|s_*\mu-\mu\|_{\rm TV}\le\epsilon$, pushforward contraction bounds each edge difference $|p(sx)-p(x)|$ by $\epsilon$. Summing along paths and then averaging over the other endpoint gives $|p(x)-1/m|\le D\epsilon$ and $\|p-u\|_{\rm TV}\le mD\epsilon/2$.

**Digit sums and moments.** The parity example also gives the classical Prouhet identity. For $m\ge2$, $0\le n<m^k$, color $n$ by its base-$m$ digit sum modulo $m$. Each nontrivial $m$th root character $\omega^\ell$ gives
$$\sum_{n<m^k}\omega^{\ell s_m(n)}z^n=\prod_{r=0}^{k-1}\sum_{a=0}^{m-1}\omega^{\ell a}z^{a m^r}.$$
Each factor vanishes at $z=1$. Applying $(z\,d/dz)^h$ for $0\le h<k$ and evaluating at $1$ gives zero. Finite Fourier inversion yields equal $h$th power sums in every class.

Run `python3 verify.py` for exhaustive finite matching and prefix checks and integer digit-sum moment checks.
