"""Exact certificates for K_(m,n), n >= m, widths 7 through 10.

Run with Python 3.9 or newer. All proof checks use integers or rational
numbers. In WIDTH7 each row contains coefficients of two polynomials in u,
highest power first, at the indicated power of n.
"""
from fractions import Fraction
from math import comb, factorial, prod

WIDTH7 = (
    (55440, -3956400, 46110960, -46990800, 166320, -6804000, 32946480),
    (72428, -6666980, 98416052, -122491260, 407484, -16972200, 85557276),
    (69848, -5855840, 86924792, -121018320, 343444, -14530680, 77748596),
    (36445, -2843135, 39443835, -58561065, 142185, -5999590, 33732785),
    (10115, -750275, 9657425, -14834025, 30350, -1291060, 7556670),
    (1407, -100085, 1211593, -1885635, 3171, -138530, 839419),
    (77, -5285, 61103, -94815, 126, -5780, 36334),
)
SEPARATORS = {
    7: (4, 9, 25, 49),
    8: (4, 9, 16, 36, 64),
    9: (4, 9, 16, 36, 49, 100),
    10: (4, 9, 16, 25, 49, 64, 144),
}


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def evaluate(coeffs, x):
    """Evaluate a polynomial with coefficients in descending order."""
    total = 0
    for coefficient in coeffs:
        total = total*x + coefficient
    return total


def falling(n, k):
    return prod(n-i for i in range(k))


def cross(r, n):
    terms = [Fraction(comb(2*j, j)*comb(r, j)*comb(n-1, j), 4**j)
             for j in range(r+1)]
    return [sum(comb(j, i)*terms[j] for j in range(i, r+1))
            for i in range(r+1)]


def add_powers(target, n, start, scalars):
    """Expand sum scalars[k]*y^k*P_(n+start) in the P basis."""
    vector = {start: 1}
    for k, scalar in enumerate(scalars):
        for j, value in vector.items():
            target[j] = target.get(j, 0) + scalar*value
        if k+1 < len(scalars):
            following = {}
            for j, value in vector.items():
                following[j+1] = following.get(j+1, 0) + value
                following[j-1] = following.get(j-1, 0) + (n+j)**2*value
            vector = following


def check_width7_identity():
    # After clearing c_0, each coordinate has degree <= 6+6+12=24.
    for n in range(7, 32):
        a, b, c, d, e, f, g = [evaluate(col[::-1], n) for col in zip(*WIDTH7)]
        target = {}
        add_powers(target, n, 0, (d, 0, c, 0, b, 0, a))
        add_powers(target, n, -1, (0, -2*n*g, 0, -2*n*f, 0, -2*n*e))
        coeffs = cross(6, n)
        actual = {j: coeffs[0]*v for j, v in target.items() if v}
        expected = {6-2*i: a*ci*falling(n+6, 2*i) for i, ci in enumerate(coeffs)}
        require(actual == expected, f"Width-seven identity at n={n}")


def check_width7_signs():
    for u, sign_a, min_a, sign_b, min_b in (
        (0, -1, 94815, +1, 36334),
        (4, +1, 69965, +1, 15230),
        (9, +1, 83160, -1, 5480),
        (25, -1, 667240, -1, 29416),
        (49, -1, 731080, +1, 55640),
    ):
        require(min(sign_a*evaluate(row[:4], u) for row in WIDTH7) == min_a,
                f"Cubic sign minimum at {u}")
        require(min(sign_b*evaluate(row[4:], u) for row in WIDTH7) == min_b,
                f"Quadratic sign minimum at {u}")
    require(all(row[0] > 0 and row[4] > 0 for row in WIDTH7), "Leading signs")


def isolate(coeffs, lower, upper):
    """Tighten an interval already containing exactly one simple root."""
    a, b = Fraction(lower), Fraction(upper)
    at_a = evaluate(coeffs, a)
    require(at_a*evaluate(coeffs, b) < 0, "Initial root bracket")
    for _ in range(24):
        mid = (a+b)/2
        value = evaluate(coeffs, mid)
        if value == 0:
            return mid, mid
        if at_a*value < 0:
            b = mid
        else:
            a, at_a = mid, value
    return a, b


def check_width7_bands():
    # Coefficient polynomials in x=n-7, still descending in u.
    shifted = [[sum(comb(k,j)*7**(k-j)*WIDTH7[k][c] for k in range(j,7))
                for c in range(7)] for j in range(7)]
    # Rounded endpoint values in millionths. The note displays fewer digits.
    for part, bounds, direction, endpoints, cuts in (
        (slice(0,4), (0,4), 1, (1757319, 1835259), (1768,1789,1805,1818,1828,1833)),
        (slice(4,7), (4,9), 1, (6964415, 7518391), (7013,7109,7203,7295,7384,7474)),
        (slice(0,4), (9,25), -1, (14100836, 12313856), (13931,13593,13265,12959,12679,12431)),
        (slice(4,7), (25,49), 1, (35990417, 38354624), (36060,36235,36492,36853,37344,37990)),
        (slice(0,4), (49,80), -1, (57879001, 54487249), (57555,56933,56358,55812,55279,54751)),
    ):
        intervals = [isolate(row[part], *bounds) for row in shifted]
        for (a,b), (c,d), cut in zip(intervals, intervals[1:], cuts):
            threshold = Fraction(cut,1000)
            require(b < threshold < c if direction == 1 else d < threshold < a,
                    "Coefficient root order and separating cut")
        for (a,b), approx in zip((intervals[0], intervals[-1]), endpoints):
            require(Fraction(approx-3, 10**6) < a <= b < Fraction(approx+3, 10**6),
                    "Endpoint approximation")


def check_ehrhart_series():
    # At each listed n, d+1 Ehrhart values determine the whole polynomial.
    for n in (7, 8, 13, 20):
        d = n+6
        h = [0]*(d+1)
        for j in range(7):
            gamma = comb(2*j, j)*comb(6, j)*comb(n-1, j)
            for k in range(d-2*j+1):
                h[k+j] += gamma*comb(d-2*j, k)
        coeffs = [evaluate(col[::-1], n) for col in zip(*WIDTH7)]
        cubic, quadratic = coeffs[:4], coeffs[4:]
        a = cubic[0]
        c0 = cross(6,n)[0]
        for s in range(d+1):
            ehrhart = sum(h[j]*comb(s+d-j, d) for j in range(s+1))
            z = 2*s+1
            previous, current = 1, z  # i^k*P_k(-i*z)
            for k in range(1,n):
                previous, current = current, z*current+k*k*previous
            u = -z*z
            # i^6=-1 and i^7*(-i)=-1.
            value = -evaluate(cubic, u)*current
            value += 2*n*z*evaluate(quadratic, u)*previous
            require(a*factorial(d)*ehrhart == c0*value, "Direct series check")


def scaled_pair(m, n):
    """Ascending y coefficients of H,L in M*c0*Q=H*P_n-L*P_(n-1).
    Multiplying by M clears every backward-recurrence denominator.
    """
    r = m-1
    c = cross(r, n)
    multiplier = falling(n-1, r-1)**2
    weights = [multiplier*ci*falling(n+r, 2*i) for i,ci in enumerate(c)]
    result = []
    for component in (0, 1):
        # Fixed arrays suffice: for -r <= j <= r these degrees are <= r.
        one = [1]+[0]*r
        zero = [0]*(r+1)
        basis = {0: one, -1: zero} if component == 0 else {0: zero, -1: one}
        for j in range(r):
            require(basis[j][-1]==0, "Forward polynomial degree")
            shifted = [0]+basis[j][:-1]
            basis[j+1] = [s-(n+j)**2*t for s,t in zip(shifted,basis[j-1])]
        for j in range(-1,-r,-1):
            require(basis[j][-1]==0, "Backward polynomial degree")
            shifted = [0]+basis[j][:-1]
            basis[j-1] = [Fraction(s-t,(n+j)**2) for s,t in zip(shifted,basis[j+1])]
        poly = [sum(weights[i]*basis[r-2*i][k] for i in range(r+1))
                for k in range(r+1)]
        result.append(poly if component == 0 else [-p for p in poly])
    return result


def differences(values):
    """Newton coefficients at the initial integer, including trailing zeros."""
    result = []
    while values:
        result.append(values[0])
        values = [b-a for a,b in zip(values,values[1:])]
    return result


def check_general_width(m):
    r = m-1
    # Each root slot between consecutive nodes belongs alternately to H or L.
    # The even polynomial owns the first slot, and H owns the last slot.
    nodes = (0,) + SEPARATORS[m]
    channels = {}
    ten_quartics = []
    for n in range(m, m+7*r+1):  # conservative degree bound for M*c0*Q
        for component, poly in enumerate(scaled_pair(m, n)):
            degree = r-component
            parity = degree%2
            require(all(v==0 for i,v in enumerate(poly) if i>degree or i%2!=parity),
                    "Parity or degree in the reduction")
            coeffs = poly[parity:degree+1:2][::-1]
            channels.setdefault((component,"leading"),[]).append(coeffs[0])
            for index,u in enumerate(nodes):
                # Number of positive roots to the right if the intended slots hold.
                above = sum((slot%2==parity) for slot in range(index,len(nodes)))
                signed = (-1)**above * evaluate(coeffs,u)
                channels.setdefault((component,u),[]).append(signed)
            if m==10 and component==1:
                ten_quartics.append(coeffs)
    for key, values in channels.items():
        newton = differences(values)
        require(newton[0] > 0 and all(v>=0 for v in newton),
                f"Width {m}, Newton sign check at {key}")
    if ten_quartics:
        # Recover the n -> infinity polynomial up to a positive scalar.
        # The highest Newton coefficient is degree! times the leading one.
        columns = [differences(list(values)) for values in zip(*ten_quartics)]
        degree = max(i for i,v in enumerate(columns[0]) if v)
        require(all(not any(col[degree+1:]) for col in columns), "Limiting degree")
        limit = [col[degree] for col in columns]
        require(limit[0] > 0, "Limiting normalization")
        # Prove the second root of the limit also lies in (9,16): one root in
        # each of four disjoint intervals accounts for the full quartic degree.
        for a,b in ((0,4),(9,16),(25,49),(64,144)):
            require(evaluate(limit,a)*evaluate(limit,b)<0, "Limiting quartic roots")
        probe = Fraction(1393,125)
        require(evaluate(ten_quartics[0],probe)<0<evaluate(ten_quartics[1],probe)
                and evaluate(ten_quartics[20],probe)<0 and evaluate(limit,probe)<0,
                "Width-ten change of direction")
        for polynomial, thousandths in ((ten_quartics[0],11145),(ten_quartics[1],11143),
                                       (ten_quartics[20],11157),(limit,11275)):
            a,b = isolate(polynomial,9,16)
            require(Fraction(2*thousandths-1,2000)<a<=b<Fraction(2*thousandths+1,2000),
                    "Width-ten endpoint approximation")


if __name__ == "__main__":
    check_width7_identity()
    check_width7_signs()
    check_width7_bands()
    check_ehrhart_series()
    print("Width 7: seven identities, all sign minima, endpoint bands and direct h* checks passed.")
    for width in SEPARATORS:
        check_general_width(width)
        print(f"Width {width}: all forward-difference certificates passed for {SEPARATORS[width]}.")
    print("Width 10: the second positive squared root of L crosses 11.144 in both directions.")
