# Disjointness matrices and parity boundaries of downsets

The October 11 notes factor the disjointness matrix by the subset zeta transform and construct an inertia certificate when the unextendible faces all have one parity. They also give a Hall argument assuming the largest-star intersecting-family bound. The general spectral certificate is open in the source. No priority claim is made here.

**Empty set convention.** The displayed $K$ has a one at the empty-set diagonal. For the loopless graph on nonempty faces, take the principal submatrix omitting the empty set. Interlacing gives at most the star size in nonnegative eigenvalues and the independent star forces equality. A convention allowing an isolated singleton family consisting of the empty set must be treated separately.

Run `python3 check_inertia.py` to verify the zeta identity, full cross-block rank, and signed kernel form exactly on all downsets on at most three points.
