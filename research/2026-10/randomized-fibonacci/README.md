# Randomized Fibonacci moments and coupling

Start with two ones. At step n, add the current term to one of the first n−1 terms chosen uniformly and independently. The [moment note](moments.md) derives a four-variable recurrence, its leading exponential rate and almost-sure growth bounds. The [coupling proof](coupling.md) compares the process to the inclusive sampling convention. The sharper prefactor in the moment note is a proposed refinement. The typical growth constant remains open in these notes.

Run `python3 check_moments.py` for an independent finite check written during recovery. It enumerates the sampling histories through n = 10, checks all four moments and the first-moment formula with rational arithmetic, and tests the pathwise coupling bounds.

Krasikov, Rodgers and Tripp derived the second-moment exponent for the inclusive model in 2004. [Growing Random Sequences](https://bura.brunel.ac.uk/bitstream/2438/419/1/Growing%20Random%20Sequences.pdf)
