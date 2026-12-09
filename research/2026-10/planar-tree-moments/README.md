# Boundary paths of planar uniform spanning trees

For a fixed boundary arc from $u$ to $v$, let $Y$ count its edges on the tree path between those endpoints. The [variance and grove identities](variance-and-groves.md) express the variance using the grounded graph Green function and all factorial moments using spanning-forest counts. The [marked-edge cut](marked-edge-cut.md) and [conditional energy calculation](conditional-energy.md) study a cubic bound, including a weighted-network obstruction and a strip special case. The general two-dimensional third-moment bound remains open in these notes.

The [avalanche-tail argument](avalanche-tail.md) records the proposed logarithmic improvement and the estimates it uses from Ahmed Bou-Rabee’s paper. This historical derivation and the continuum/asymptotic arguments have not received independent proof review here. [Original sandpile paper](https://arxiv.org/abs/2610.13940)

Run `python3 verify.py` with SymPy and NetworkX. It independently enumerates all spanning trees of small planar networks, locates each tree path, and compares its empirical moments under the exact uniform measure with the Green-function variance and the marked-edge forest counts.
