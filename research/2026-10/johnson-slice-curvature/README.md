# Curvature on a Johnson slice

The [stationary saddle family](stationary-saddles.md) disproves the proposed strict minimum-block curvature criterion for the Gaussian-smoothed Manickam–Miklós–Singhi problem. Two equal-sized coordinate blocks give a nonuniform but stationary vector where the collective curvature vanishes, including at $n=4k$. At full-support stationary points the tangent Hessian has trace zero. Excluding nonuniform local minima would require control of Hessian degeneracy. On a proper-support face the [reservoir correction](reservoir-identity.md) changes the trace calculation. The [swap identities](swap-tilt.md) explain the original extremal formulation.

Run `python3 verify.py` to group subsets by the squared magnitude of their centered sums and check the cancellations in every such group. This performs exact checks for any Gaussian bandwidth at the tested block sizes. The full Manickam–Miklós–Singhi conjecture is open in this argument.
