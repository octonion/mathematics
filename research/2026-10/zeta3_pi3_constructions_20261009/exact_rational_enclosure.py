#!/usr/bin/env python3
"""Certify selected saved primitive-polynomial values using rational intervals.

Standard library only; paths are relative to this file unless --data-dir is
given.  Every decision uses integers/Fraction.  Decimal arithmetic is used
only for the explicitly labelled logarithm display.

Constants:
  pi = 16 atan(1/5) - 4 atan(1/239),
  zeta(3) = (5/2) sum_{k>=1} (-1)^(k-1)/(k^3 binom(2k,k)),
  h = 28 zeta(3)/pi^3,  tau = 3 zeta(3)/pi^3.

Each alternating series is enclosed between two consecutive partial sums.
Its positive terms decrease strictly to zero.  Constants and target ratios
are then rounded OUTWARD to multiples of 10^(-decimal_places), before exact
interval Horner evaluation.  The output records small certified powers of
ten rather than the much larger intermediate rational endpoints.
"""

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import reduce
from hashlib import sha256
import json
from math import comb, gcd
from pathlib import Path

F = Fraction


def ordered(a, b):
    return (min(a, b), max(a, b))


def arctan_inverse_interval(q, threshold):
    """N terms, followed by the exact first omitted alternating term."""
    total = F(0)
    power = q
    n = 0
    while True:
        term = F(1, (2*n+1)*power)
        if n and term <= threshold:
            other = total + (-1)**n * term
            return ordered(total, other), n
        total += (-1)**n * term
        n += 1
        power *= q*q


def zeta3_interval(threshold):
    total = F(0)
    k = 1
    while True:
        term = F(1, k**3 * comb(2*k, k))
        if k > 1 and term <= threshold:
            other = total + (-1)**(k-1) * term
            a, b = ordered(total, other)
            return (F(5, 2)*a, F(5, 2)*b), k-1
        total += (-1)**(k-1) * term
        k += 1


def outward(interval, scale):
    a, b = interval
    lo = (a.numerator*scale)//a.denominator
    hi = -((-b.numerator*scale)//b.denominator)
    result = F(lo, scale), F(hi, scale)
    assert result[0] <= a <= b <= result[1]
    return result


def exact_decimal(q, places):
    """Render a multiple of 10^(-places), with no floating conversion."""
    v = q * 10**places
    assert v.denominator == 1
    n = v.numerator
    sign = '-' if n < 0 else ''
    whole, fractional = divmod(abs(n), 10**places)
    return sign + str(whole) + '.' + str(fractional).zfill(places)


def constants(places, guard):
    threshold = F(1, 10**(places+guard))
    a5, n5 = arctan_inverse_interval(5, threshold)
    a239, n239 = arctan_inverse_interval(239, threshold)
    zr, nz = zeta3_interval(threshold)
    pir = (16*a5[0]-4*a239[1], 16*a5[1]-4*a239[0])
    scale = 10**places
    pi = outward(pir, scale)
    zeta = outward(zr, scale)
    assert pi[0] > 0 and zeta[0] > 0
    ratio = zeta[0]/pi[1]**3, zeta[1]/pi[0]**3
    h = outward((28*ratio[0], 28*ratio[1]), scale)
    tau = outward((3*ratio[0], 3*ratio[1]), scale)
    intervals = {'pi': pi, 'zeta3': zeta, 'h': h, 'tau': tau}
    metadata = {
        'alternating_next_term_threshold': '10^(-%d)' % (places+guard),
        'arctan_1_over_5': {
            'terms': n5, 'first_omitted_index_zero_based': n5,
            'first_omitted_absolute_term': '1/((2*N+1)*5^(2*N+1))',
        },
        'arctan_1_over_239': {
            'terms': n239, 'first_omitted_index_zero_based': n239,
            'first_omitted_absolute_term': '1/((2*N+1)*239^(2*N+1))',
        },
        'apery_zeta3': {
            'terms': nz, 'first_omitted_index_one_based': nz+1,
            'first_omitted_absolute_term_before_factor_5_over_2':
                '1/((N+1)^3*binom(2*N+2,N+1))',
        },
        'outward_rounding': {
            'decimal_places': places,
            'lower_rule': 'floor(10^places * exact_lower)/10^places',
            'upper_rule': 'ceil(10^places * exact_upper)/10^places',
            'stages': ['pi and zeta3 after exact series enclosure',
                       'h and tau after monotone rational division'],
        },
        'exact_decimal_enclosures': {
            name: {'lower': exact_decimal(a, places),
                   'upper': exact_decimal(b, places)}
            for name, (a, b) in intervals.items()
        },
    }
    return intervals, metadata


def interval_multiply(a, b):
    return min(x*y for x in a for y in b), max(x*y for x in a for y in b)


def interval_horner(coefficients, x):
    result = F(0), F(0)
    for c in reversed(coefficients):
        a, b = interval_multiply(result, x)
        result = a+c, b+c
    return result


def display_log(value, normalizer):
    """Diagnostic only: this routine participates in no certification test."""
    with localcontext() as context:
        context.prec = 60
        value = Decimal(value.numerator)/Decimal(value.denominator)
        return format(value.ln()/normalizer, '.18f')


def certify(coefficients, interval, label, variable, normalizer, source):
    assert coefficients and coefficients[-1] > 0
    assert reduce(gcd, coefficients, 0) == 1, 'Polynomial is not primitive.'
    lo, hi = interval_horner(coefficients, interval)
    if lo > 0:
        sign = 1
        lower, upper = lo, hi
    elif hi < 0:
        sign = -1
        lower, upper = -hi, -lo
    else:
        raise AssertionError(label + ': interval contains zero')
    assert lower > 1, label + ': lower bound does not exceed one'
    # Exact integer arithmetic finds an easily reportable strict power bound.
    exponent = len(str(lower.numerator//lower.denominator))-1
    if lower <= 10**exponent:
        exponent -= 1
    assert exponent >= 0 and lower > 10**exponent
    assert upper-lower < lower*F(1, 10**80), 'Enclosure unexpectedly wide.'
    canonical = '\n'.join(map(str, coefficients)).encode()
    return {
        'id': label, 'variable': variable,
        'primitive_degree': len(coefficients)-1,
        'polynomial_coefficients_sha256': sha256(canonical).hexdigest(),
        'source': source, 'certified_sign': sign,
        'certified_strict_absolute_lower_bound': '10^%d' % exponent,
        'certified_absolute_value_greater_than_one': True,
        'certified_relative_interval_width_less_than': '10^-80',
        'normalizer': normalizer,
        'log_absolute_value_divided_by_normalizer_display_only':
            display_log((lower+upper)/2, normalizer),
    }


def run(data_dir, places=300, guard=24):
    assert places >= 220 and guard >= 8
    intervals, metadata = constants(places, guard)
    results = []
    inputs = []
    selected = [
        ('binet_filter_8_baseline.json', 'binet_N8_S1'),
        ('binet_filter_12_baseline.json', 'binet_N12_S1'),
        ('binet_filter_8_central_half.json', 'binet_N8_central_degree4'),
    ]
    for filename, label in selected:
        raw = (data_dir/filename).read_bytes()
        data = json.loads(raw)
        summary = data['summary']
        coefficients = list(map(int, data['primitive_coefficients_ascending']))
        assert len(coefficients)-1 == summary['degree_Q'] <= summary['N']
        results.append(certify(coefficients, intervals['h'], label, 'h',
                               summary['N']**2, filename))
        inputs.append({'path': filename, 'sha256': sha256(raw).hexdigest()})
    filename = 'wilson_results.json'
    raw = (data_dir/filename).read_bytes()
    data = json.loads(raw)
    inputs.append({'path': filename, 'sha256': sha256(raw).hexdigest()})
    seen = set()
    for row in data['results']:
        if (row.get('kind') != 'coupled_square_wilson'
                or row.get('n') not in (4, 8, 12)
                or F(row.get('alpha', '-1')) not in (0, 2)):
            continue
        n, alpha = row['n'], int(F(row['alpha']))
        assert row['degree'] == n
        assert (n, alpha) not in seen
        seen.add((n, alpha))
        a, b = int(row['primitive_a']), int(row['primitive_b'])
        label = 'coupled_wilson_alpha%d_n%d' % (alpha, n)
        results.append(certify([-a, b], intervals['tau'], label,
                               'tau', n, filename))
    assert seen == {(n, alpha) for n in (4, 8, 12) for alpha in (0, 2)}
    return {
        'description': 'Exact rational enclosures for nine selected primitive values; no parameter search.',
        'decision_arithmetic': 'integers and fractions.Fraction only',
        'display_arithmetic': 'decimal.Decimal is used only for labelled logarithm displays',
        'target_definitions': {'h': '28*zeta(3)/pi^3',
                               'tau': '3*zeta(3)/pi^3 = 3*h/28'},
        'constant_certificate': metadata,
        'input_files': inputs, 'certificates': results,
        'all_absolute_values_certified_greater_than_one': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    here = Path(__file__).resolve().parent
    parser.add_argument('--data-dir', type=Path, default=here)
    parser.add_argument('--output', type=Path, default=here/'exact_enclosure_certificate.json')
    parser.add_argument('--decimal-places', type=int, default=300)
    parser.add_argument('--guard-digits', type=int, default=24)
    args = parser.parse_args()
    certificate = run(args.data_dir, args.decimal_places, args.guard_digits)
    args.output.write_text(json.dumps(certificate, indent=2)+'\n')
    for row in certificate['certificates']:
        print(row['id'] + ': |Q| > ' + row['certified_strict_absolute_lower_bound']
              + '; log/normalizer = '
              + row['log_absolute_value_divided_by_normalizer_display_only'])
    print('All nine strict inequalities certified. Output: ' + str(args.output))


if __name__ == '__main__':
    main()
