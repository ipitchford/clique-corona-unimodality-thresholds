"""Exact checks for "How large must the private cliques be?".

Run from the package root:  python3 code/verify.py [--output results/verification.json]
Standard library only (Python 3.10+). All comparisons are in integer or rational
arithmetic. The script never relies on `assert`; it exits with status 1 if any
check fails, also under `python -O`.
"""
import argparse
import json
import sys
from fractions import Fraction
from itertools import combinations
from math import comb

FAILURES = []


def check(condition, label):
    if not condition:
        FAILURES.append(label)
    return bool(condition)


# ---------------------------------------------------------------- polynomials
def two_factor_sequence(n, active, first, second):
    """Coefficients of (1+first*x)^active (1+second*x)^(n-active), in order."""
    previous, coefficient = 0, 1
    yield coefficient
    linear = active * first + (n - active) * second
    for k in range(n):
        numerator = (linear - k * (first + second)) * coefficient
        numerator += (n - k + 1) * first * second * previous
        successor, remainder = divmod(numerator, k + 1)
        if remainder:
            FAILURES.append(f'recurrence not integral at k={k}')
        previous, coefficient = coefficient, successor
        yield coefficient


def arm_polynomial(n, p, arm):
    """Coefficients of (1+px)^(n-k) * prod (1+(p+d)x)^c over the arm's (c, d), k = sum c.
    At most two clique sizes per arm: the larger exponent uses the two-factor recurrence,
    the smaller one is multiplied in one linear factor at a time (exact integers)."""
    arm = sorted([(c, d) for c, d in arm if c], reverse=True)
    if len(arm) > 2:
        FAILURES.append('arm with more than two clique sizes')
        return []
    k = sum(c for c, _ in arm)
    if not arm:
        return list(two_factor_sequence(n, 0, p, p))
    (c1, d1) = arm[0]
    small = arm[1] if len(arm) == 2 else (0, 0)
    degree = n - small[0]
    poly = list(two_factor_sequence(degree, c1, p + d1, p))
    for _ in range(small[0]):
        g = p + small[1]
        poly = [poly[0]] + [poly[i] + g * poly[i - 1] for i in range(1, len(poly))] + [g * poly[-1]]
    return poly


def corona_of_join(p, arms):
    """Coefficients of I(G o K_p; x) for G the join of arms; each arm is a list of
    (count, clique size) describing a disjoint union of cliques (identity (3) and the join rule)."""
    n = sum(c * d for arm in arms for c, d in arm)
    total = [0] * (n + 1)
    for arm in arms:
        for k, x in enumerate(arm_polynomial(n, p, arm)):
            total[k] += x
    for k, x in enumerate(arm_polynomial(n, p, [])):
        total[k] -= (len(arms) - 1) * x
    return n, total


def shape(seq, tilt=Fraction(1)):
    """Strict local maxima and minima (interior) and equal neighbours of seq_k * tilt^k."""
    num, den = tilt.numerator, tilt.denominator
    n = len(seq) - 1
    # compare seq_k num^k den^(n-k) without fractions: ratio test on neighbours
    def up(k):  # sign of t_k - t_{k-1}
        d = num * seq[k] - den * seq[k - 1]
        return (d > 0) - (d < 0)
    signs = [up(k) for k in range(1, n + 1)]
    peaks = [k for k in range(1, n) if signs[k - 1] > 0 and signs[k] < 0]
    valleys = [k for k in range(1, n) if signs[k - 1] < 0 and signs[k] > 0]
    equal = [k for k in range(1, n + 1) if signs[k - 1] == 0]
    return peaks, valleys, equal


# ---------------------------------------------------------------- small graphs
def independent(mask, edges):
    return all(mask & e != e for e in edges)


def exhaustive():
    count = 0
    for n in range(1, 6):
        pairs = [(1 << u) | (1 << v) for u, v in combinations(range(n), 2)]
        for pattern in range(1 << len(pairs)):
            edges = [e for i, e in enumerate(pairs) if pattern & (1 << i)]
            ind = [s for s in range(1 << n) if independent(s, edges)]
            for p in range(1, 4):
                q = Fraction(1, p)
                averages = []
                for k in range(n + 1):
                    # direct fibre completion: choose base set S, then fill T \ S with clique vertices
                    direct = sum(comb(n - s.bit_count(), k - s.bit_count()) * p**(k - s.bit_count())
                                 for s in ind if s.bit_count() <= k)
                    fsum = sum(q**s.bit_count() for t in range(1 << n) if t.bit_count() == k
                               for s in ind if s & t == s)
                    average = fsum / comb(n, k)
                    averages.append(average)
                    check(direct == average * comb(n, k) * p**k, f'identity (2) n={n} p={p} k={k}')
                for k in range(n):
                    f0, f1 = averages[k], averages[k + 1]
                    check(0 <= f1 - f0 <= q * f0, f'first difference n={n} p={p} k={k}')
                for k in range(n - 1):
                    f0, f1, f2 = averages[k:k + 3]
                    check(0 <= f2 - 2 * f1 + f0 <= q * (f1 - f0), f'second difference n={n} p={p} k={k}')
                    check(f2 * f0 <= f1 * f1 * (1 + Fraction(1, 4 * p * (p + 1))), f'curvature n={n} p={p} k={k}')
                count += 1
    return count


# ---------------------------------------------------------------- examples
TWO_ARM = [  # (p, a, m, z): join of 2m K_a and m K_{3a}, private K_p
    (1, 2, 1024, Fraction(1)),
    (2, 3, 3072, Fraction(1)),
    (2, 4, 2048, Fraction(1, 2)),
]

# Witnesses found by code/screen.py: join(u K_alpha, v K_beta + w K_(beta+1)), z = 1.
WITNESSES = [  # (p, alpha, u, beta, v, w)
    (1, 1, 606, 9, 18, 120),
    (2, 1, 2048, 12, 1, 351),
    (3, 1, 4620, 16, 10, 612),
]

BAKER = (1, [[(588, 1)], [(39, 11), (85, 12)]])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='results/verification.json')
    args = parser.parse_args()
    out = {}

    out['small_graph_cases'] = exhaustive()
    check(out['small_graph_cases'] == 3297, 'number of small-graph cases')
    print('labelled base/attachment combinations checked:', out['small_graph_cases'], flush=True)

    out['two_arm_examples'] = []
    for p, a, m, z in TWO_ARM:
        n = 5 * a * m
        seq = [x + y - w for x, y, w in zip(two_factor_sequence(n, 2 * m, p + a, p),
                                             two_factor_sequence(n, m, p + 3 * a, p),
                                             two_factor_sequence(n, 0, p, p))]
        check(all(x > 0 for x in seq), f'positivity two-arm {p},{a},{m}')
        peaks, valleys, equal = shape(seq, z)
        check(len(peaks) >= 2 and len(valleys) >= 1, f'two-arm example {p},{a},{m} not bimodal')
        row = dict(p=p, a=a, m=m, z=str(z), base_order=n, corona_order=(p + 1) * n,
                   strict_maxima=peaks, strict_minima=valleys, equal_neighbours=equal)
        out['two_arm_examples'].append(row)
        print(row, flush=True)
    main_example = out['two_arm_examples'][1]
    check(main_example['strict_maxima'] == [31500, 31733] and main_example['strict_minima'] == [31616]
          and main_example['equal_neighbours'] == [], 'Section 6 example shape')

    p, arms = BAKER
    n, seq = corona_of_join(p, arms)
    peaks, valleys, equal = shape(seq)
    out['baker'] = dict(p=p, base_order=n, corona_order=2 * n, strict_maxima=peaks, strict_minima=valleys,
                        equal_neighbours=equal)
    check(n == 2037 and 1095 in valleys, 'Baker example')
    print('baker', out['baker'], flush=True)

    out['witnesses'] = []
    for p, alpha, u, beta, v, w in WITNESSES:
        n, seq = corona_of_join(p, [[(u, alpha)], [(v, beta), (w, beta + 1)]])
        check(all(x > 0 for x in seq), f'positivity witness {p}')
        peaks, valleys, equal = shape(seq)
        check(len(valleys) >= 1, f'witness p={p} n={n} is unimodal')
        H = p * (p + 1)**2
        row = dict(p=p, alpha=alpha, u=u, beta=beta, v=v, w=w, base_order=n, corona_order=(p + 1) * n,
                   H=H, n_over_H=round(n / H, 1), strict_maxima=peaks, strict_minima=valleys,
                   equal_neighbours=equal)
        out['witnesses'].append(row)
        print('witness', row, flush=True)

    # constants used in Section 4 (exact rationals)
    K = Fraction(7 * 2**20, 45000)
    j1 = 1 - Fraction(49) / K - Fraction(1, 100)
    j2 = Fraction(4, 5) * (1 - Fraction(49) / K) - Fraction(1, 100)
    mid = Fraction(2 * 49, 4) / K + Fraction(1, 100)
    out['constants'] = dict(K_lower=float(K), J1_lower=float(j1), J2_lower=float(j2), Jmid_upper=float(mid))
    check(K > 163 and j1 > Fraction(68, 100) and j2 > Fraction(54, 100) and mid < Fraction(17, 100),
          'Section 4 constants')
    check(Fraction(2**20, 75) > 21, 'D lower bound')
    check(Fraction(2**20, 15) >= 2**16, 'm lower bound')
    # phi(u) = 1 - 2/u + 1/(u^2+1) >= 1/5 on [2,3]: check derivative bound and the endpoint
    check(Fraction(2, 9) - Fraction(4, 25) > 0, 'phi derivative bound')
    check(1 - Fraction(2, 2) + Fraction(1, 5) == Fraction(1, 5), 'phi(2)')
    print('constants', out['constants'], flush=True)

    out['failures'] = FAILURES
    out['status'] = 'PASS' if not FAILURES else 'FAIL'
    with open(args.output, 'w') as fh:
        json.dump(out, fh, indent=1)
    print(out['status'], f'({len(FAILURES)} failures)')
    return 0 if not FAILURES else 1


if __name__ == '__main__':
    sys.exit(main())
