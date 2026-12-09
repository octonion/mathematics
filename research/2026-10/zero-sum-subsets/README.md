# A subset-sum lemma for Fermat exponents

The October review of Benjamin E. Diamond's [sextic Hodge computations](https://hodge.computer/) included a counting-free proof of the subset-sum assertion used for six exponents and a description of its obstruction for other degrees.

**Lemma.** Let $n\ge2$ and $b_1,\dots,b_n\in\{1,\dots,n-1\}$ with sum $jn$ for $j\in\{2,3\}$. A nonempty proper subset has ordinary integer sum $n$, except precisely when all $b_i=j$ and $\gcd(j,n)=1$.

**Proof.** First look for a nonempty proper subset summing to zero in the cyclic group of order $n$. If there is none, then in any ordering its first $n-1$ partial sums are nonzero and pairwise distinct. They exhaust the nonzero residues. Swapping two adjacent entries changes just one of these partial sums. It must still occupy the unique unused residue, so the adjacent entries are congruent. Every entry therefore equals the same integer, necessarily $j$. If $j$ is not coprime to $n$, the additive order of its residue is smaller than $n$, contradicting the absence of a proper zero-sum subset. Conversely a constant generator has no proper zero-sum subset.

For any proper zero-sum subset, positivity of the entries bounds its ordinary sum strictly between zero and $jn$. For $j=2$ it must equal $n$. For $j=3$ it can also equal $2n$, in which case its complement has sum $n$. This proves the stated equivalence.

For $n=6$ neither two nor three is coprime to six. Taking $b_i=a_i+1$ gives a subset of sum six whenever $0\le a_i\le4$ and $\sum a_i\in\{6,12\}$. For $n=8$ the constant tuple of threes gives the obstruction. The argument simplifies only the combinatorial lemma.

Run `python3 verify.py` to compare the criterion with exact subset-sum enumeration for every applicable multiset through $n=12$.
