"""Exact certificate for the canonical-line theorem for K_{6,n}, n >= 6.

Run with Python 3.9 or later. Only the standard library is required.

The coefficient identity tested at 20 points has degree at most 19 in n
after clearing c_0. See check_identity and the accompanying proof.
"""
from fractions import Fraction
from math import comb, factorial, prod

# Row j gives the coefficients of n^j in the two quadratics:
# A(u) = a*u^2 - b*u + c and B(u) = e*u^2 - f*u + g.
ROWS = (
    (1512, 62160, 304968, 1512, 31248, 40968),
    (1650, 94340, 612970, 3150, 67116, 95142),
    (1405, 66150, 431645, 1905, 42366, 70929),
    (490, 21100, 125290, 470, 10420, 21174),
    (63, 2490, 12807, 35, 850, 2187),
)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def quadratics(n):
    return tuple(sum(row[k] * n**j for j, row in enumerate(ROWS))
                 for k in range(6))


def cross_coefficients(n):
    g = [Fraction(comb(2*j, j) * comb(5, j) * comb(n-1, j), 4**j)
         for j in range(6)]
    return [sum(comb(j, i) * g[j] for j in range(i, 6))
            for i in range(6)]


def multiply_by_y(coeffs, n):
    """Use y*P_(n+j) = P_(n+j+1) + (n+j)^2 P_(n+j-1)."""
    result = {}
    for j, value in coeffs.items():
        result[j+1] = result.get(j+1, 0) + value
        result[j-1] = result.get(j-1, 0) + (n+j)**2 * value
    return result


def add_powers(target, n, start, scalars):
    coeffs = {start: 1}
    for exponent, scalar in enumerate(scalars):
        for j, value in coeffs.items():
            target[j] = target.get(j, 0) + scalar * value
        if exponent + 1 < len(scalars):
            coeffs = multiply_by_y(coeffs, n)


def check_identity():
    # Coefficients in the formal P_(n+j) basis.
    # LHS degrees <= 5 + 4 + 2*5 = 19 after multiplying by c_0.
    # RHS degrees <= 4 + 5 + 2*i <= 19. Twenty exact points suffice.
    for n in range(6, 26):
        a, b, c, e, f, g = quadratics(n)
        cross = cross_coefficients(n)
        target = {}
        add_powers(target, n, 0, (0, c, 0, -b, 0, a))
        add_powers(target, n, -1, (-5*n*g, 0, 5*n*f, 0, -5*n*e))
        expected = {}
        for i in range(6):
            falling = prod(n+5-j for j in range(2*i))
            expected[5-2*i] = a * cross[i] * falling
        actual = {j: cross[0]*value for j, value in target.items() if value}
        require(actual == expected, f"Cross-basis identity failed at n={n}")


def check_signs():
    # Minimum signed coefficient in the ordinary monomial basis in n.
    tests = (("A", 4, 1, 3855), ("A", 12, -1, 8001),
             ("A", 25, -1, 10068), ("B", 0, 1, 2187),
             ("B", 4, -1, 653), ("B", 12, -1, 2973),
             ("B", 25, 1, 2812))
    for name, u, sign, minimum in tests:
        k = 0 if name == "A" else 3
        coefficients = [sign*(row[k]*u*u - row[k+1]*u + row[k+2])
                        for row in ROWS]
        require(min(coefficients) == minimum and minimum > 0,
                f"Sign certificate failed for {name}({u})")
    require(all(row[0] > 0 and row[3] > 0 for row in ROWS),
            "Leading-coefficient check failed")


def check_original_ehrhart():
    # A distinct check of the rotations and normalization against the h* series.
    # At each listed n the d+1 dilations determine the entire polynomial.
    for n in (6, 7, 11, 25):
        d = n+5
        h = [0]*(d+1)
        for j in range(6):
            gamma = comb(2*j, j)*comb(5, j)*comb(n-1, j)
            for k in range(d-2*j+1):
                h[k+j] += gamma*comb(d-2*j, k)
        a, b, c, e, f, g = quadratics(n)
        c0 = cross_coefficients(n)[0]
        for s in range(d+1):
            ehrhart = sum(h[j]*comb(s+d-j, d) for j in range(s+1))
            x = 2*s+1
            previous, current = 1, x  # i^k P_k(-i*x) for k=0,1.
            for k in range(1, n):
                previous, current = current, x*current + k*k*previous
            u = -x*x
            value = x*(a*u*u-b*u+c)*current + 5*n*(e*u*u-f*u+g)*previous
            require(a*factorial(d)*ehrhart == c0*value,
                    f"Original Ehrhart check failed at n={n}, s={s}")


if __name__ == "__main__":
    check_identity()
    print("All six coefficient identities hold in Q[n] (degree bound 19).")
    check_signs()
    print("All seven coefficient minima and both leading signs are certified.")
    check_original_ehrhart()
    print("Direct h* reconstruction agrees at n = 6, 7, 11, 25.")
