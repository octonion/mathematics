# Superadditivity of target heights

November 2026 proof draft for individual jumps on a finite board. The accompanying exhaustive test covers all directed jump systems on three holes and all subsets of the two-way line jumps on four holes.

In *A Stronger Model for Peg Solitaire*, Ramaré defines the height of a target as the minimum number of individual jumps required to put a peg there, starting from a given occupied set $I$. Other pegs may remain anywhere.

Writing $H_I(T)$ for the minimum number of jumps needed to occupy every hole in a target set $T$, his Conjecture 12.1, for distinct $a,b$, is

$$
H_I(\{a,b\})
\ge
H_I(\{a\})+H_I(\{b\}).
$$

The conjecture appears on printed page 47 of the 2021–2022 article. 

In fact, we can prove more.

### Theorem

For any finite board with a fixed collection of allowed jump triples, and pairwise disjoint target sets $T_1,\ldots,T_r$,

$$
\boxed{
H_I\!\left(\bigcup_{j=1}^{r}T_j\right)
\ge
\sum_{j=1}^{r}H_I(T_j).
}
$$

Unreachable targets have height $+\infty$.

The proof has two parts.

### Lemma: adding initial pegs cannot increase a target-reaching height

If $K\subseteq I$, then

$$
H_I(T)\le H_K(T).
$$

To see this, take a legal play from $K$ and simulate it starting from $I$, maintaining that the simulated configuration contains the original configuration.

Suppose the next original jump consumes pegs at $x,y$ and puts one at $z$.

- If $z$ is empty in the simulated configuration, execute the same jump. Both input pegs are present by the containment invariant.
- If $z$ is already occupied, skip the jump.

In either case, the simulated configuration contains the original successor configuration. Therefore it reaches all the target holes using no more jumps.

The condition that other pegs are unrestricted is essential here.

### Proof of the theorem by peg ancestry

Take any $k$-jump play from $I$ reaching a configuration containing $\bigcup_jT_j$.

Give every initial peg a distinct label. When a jump consumes two pegs and produces one, give the resulting peg the union of their label sets. Thus every surviving peg has a binary ancestry tree, and different surviving pegs have disjoint ancestries.

For each target group $T_j$, let $I_j\subseteq I$ be the initial pegs ancestral to its final pegs. Let $k_j$ be the number of jumps in those ancestral histories.

Retain only those initial pegs and those jumps, in their original order. This is still a legal play:

- Every retained jump has both of its input pegs.
- Its landing hole was empty in the full play, so removing unrelated histories cannot obstruct it.
- An omitted jump cannot consume a retained ancestral peg; if it did, it would belong to the same ancestry.

Consequently,

$$
H_{I_j}(T_j)\le k_j.
$$

By the lemma,

$$
H_I(T_j)\le H_{I_j}(T_j)\le k_j.
$$

The target groups have disjoint ancestral histories, so

$$
\sum_jk_j\le k.
$$

Summing and minimizing over all plays reaching the union proves the theorem. $\square$

For singleton target groups this yields

$$
H_I(T)\ge\sum_{a\in T}H_I(\{a\}),
$$

and the two-target case is Ramaré’s conjecture.

The subtle point is the monotonicity lemma. Merely retaining one target’s ancestral jumps while leaving all initial pegs present can fail because an unrelated peg may block a landing hole. Restricting the initial configuration first, then restoring additional pegs through the simulation argument, resolves that difficulty.

This theorem applies to both geometric and graph solitaire. It concerns **individual jumps**; it does not automatically extend to a cost convention in which an entire sweep counts as one move.
