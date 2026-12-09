"""Finite checks added during recovery. The stable sum is truncated here."""
from fractions import Fraction
import mpmath as mp

law = [Fraction(w, 10) for w in (3, 1, 4, 2)]
tails = [sum(law[h+1:]) for h in range(len(law))]
assert sum(tails) == sum(i * p for i, p in enumerate(law))
gini = sum(abs(i-j) * p * q for i, p in enumerate(law) for j, q in enumerate(law))
assert 2 * sum(p * (1-p) for p in tails) == gini
mp.mp.dps = 60
a = [mp.mpf(1)/t for t in (1, 2, 5, 6, 9)]
def log_x(alpha):
    return -alpha * mp.log(sum(x ** (1 / alpha) for x in a))
for alpha in map(mp.mpf, ('0.2', '0.5', '0.8')):
    masses = [x ** (1 / alpha) for x in a]
    w = [v / sum(masses) for v in masses]
    mean = sum(p * mp.log(x) for p, x in zip(w, a))
    variance = sum(p * (mp.log(x) - mean) ** 2 for p, x in zip(w, a))
    assert abs(mp.diff(log_x, alpha) - sum(p * mp.log(p) for p in w)) < mp.mpf('1e-50')
    assert abs(mp.diff(log_x, alpha, 2) + variance / alpha**3) < mp.mpf('1e-50')
print("Threshold mean and variance, and six entropy derivative checks passed")
