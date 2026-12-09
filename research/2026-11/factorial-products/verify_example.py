"""Check the dyadic example in proof.md. Requires mpmath."""
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 70
slopes = (1, 2, 4, 8, 16, 32)
powers = (-4, 20, -37, 32, -13, 2)
# The logarithms of these dyadic slopes are integer multiples of log(2).
for moments in (slopes, [c * j for j, c in enumerate(slopes)], [1] * 6,
                list(range(6)), [Fraction(1, c) for c in slopes]):
    assert sum(d * m for d, m in zip(powers, moments)) == 0

log_g = log_gamma = mp.mpf(0)
for c, d in zip(slopes, powers):
    log_gamma -= d * mp.log(c) / (12 * c)
    for k in range(1, c + 1):
        x = mp.mpf(k) / c
        log_g -= d * mp.log(mp.barnesg(1 + x))
        log_gamma -= d * x * mp.loggamma(x)
assert abs(log_g - log_gamma) < mp.mpf('1e-60')
value = mp.exp(log_gamma)
assert abs(value - mp.mpf('1.00504271115234230676')) < mp.mpf('1e-17')
print(mp.nstr(value, 42))
