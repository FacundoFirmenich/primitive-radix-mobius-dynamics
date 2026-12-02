#!/usr/bin/env python3
"""Independent exact verification of every atlas candidate, using original gates.

No search code is imported. This program checks the original integer contract,
the six generalized CRT congruences, and all ten rational-map edges.
"""
import argparse
import json
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path


def merge(r, m, z, n):
    g = gcd(m, n)
    if (z-r) % g:
        return None
    nn = n//g
    k = 0 if nn == 1 else ((z-r)//g)*pow(m//g, -1, nn) % nn
    return (r+m*k) % lcm(m, n), lcm(m, n)


def verify(row):
    j, A, C, D, Q, E = (row[k] for k in ('j', 'A', 'C', 'D', 'Q', 'E'))
    eps, eta = row.get('eps', 1), row.get('eta', 1)
    assert eps in (-1, 1) and eta in (-1, 1)
    assert j in (-1, 1)
    assert A < C < Q < 2*A and 2*A < D < 2*C and A < E < 2*A
    assert D == 2*E-j*A and E != Q
    assert all(v % 2 for v in (A, C, D, Q, E))
    assert all(gcd(x, y) == 1 for x, y in combinations((A, C, D, Q), 2))
    assert gcd(A, E) == 1
    dividends = (E*E-Q*Q, D*D-Q*Q, C*C-4*A*A, C*C-A*A)
    divisors = (A, C, D, Q)
    assert all(x % y == 0 for x, y in zip(dividends, divisors))
    a, b = gcd(A, E-eps*Q), gcd(A, E+eps*Q)
    c, d = gcd(C, D-eta*Q), gcd(C, D+eta*Q)
    assert a*b == A and c*d == C
    u, w = (E-eps*Q)//(2*a), (D-eta*Q)//(2*c)
    assert E-eps*Q == 2*u*a and D-eta*Q == 2*w*c
    s = j*b-4*u
    assert row['b'] == b and row['d'] == d and row['u'] == u and row['w'] == w
    F, G = d*d*s*s-4*w*w*b*b, d*d*s*s-64*w*w*b*b
    assert F % Q == G % D == 0
    gxy = gcd(d*abs(s), 2*w*b)
    assert gxy in (1, 3) and (15*gxy*gxy) % gcd(abs(F), abs(G)) == 0
    congruences = [
        (E*pow(Q, -1, A) % A, A),
        (D*pow(Q, -1, C) % C, C),
        (2*A*pow(C, -1, D) % D, D),
        (C*pow(A, -1, Q) % Q, Q),
        (1, E), (0, 2),
    ]
    r, m = 0, 1
    for z, n in congruences:
        combined = merge(r, m, z, n)
        if combined is None:
            return {**row, 'primitive_four_gate_candidate': True, 'CRT_realizable': False}
        r, m = combined
    B = r if r >= 2 else r+m
    assert all(B % n == z for z, n in congruences)
    X = [Fraction(A, Q), Fraction(C, Q), Fraction(C, D), Fraction(2*A, D), Fraction(A, E)]
    assert len(set(X)) == 5
    assert all(Fraction(1, 2) < x < 1 for x in X)
    T = [Fraction(B*x.numerator % x.denominator, x.denominator) for x in X]
    S = [Fraction(x.numerator, x.numerator+B*x.denominator % x.numerator) for x in X]
    T_target, S_target = (1, 0, 3, 2, 4), (4, 2, 1, 0, 0)
    assert T == [X[t] for t in T_target]
    assert S == [X[t] for t in S_target]
    return {
        **row, 'primitive_four_gate_candidate': True, 'CRT_realizable': True,
        'B_residue': r, 'B_modulus': m, 'B_min_for_core': B,
        'base_congruences': [{'residue': z, 'modulus': n} for z, n in congruences],
        'all_six_congruences_verified': True,
        'four_gate_quotients': [x//y for x, y in zip(dividends, divisors)],
        'selected_complement_factors': {'a': a, 'c': c},
        'canonical_factors': {'A_minus': gcd(A, E-Q), 'A_plus': gcd(A, E+Q),
                              'C_minus': gcd(C, D-Q), 'C_plus': gcd(C, D+Q)},
        'E_C_gcd': gcd(E, C), 'E_Q_gcd': gcd(E, Q),
        'states': [str(x) for x in X],
        'T_targets': list(T_target), 'S_targets': list(S_target),
        'T_images': [str(x) for x in T], 'S_images': [str(x) for x in S],
        'all_ten_edges_verified': True,
    }


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('inputs', nargs='+', type=Path)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    rows = []
    seen = set()
    for path in args.inputs:
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            key = tuple(row[k] for k in ('j', 'A', 'C', 'D', 'Q', 'E'))
            if key not in seen:
                seen.add(key)
                rows.append(verify(row))
    report = {'inputs': [str(p) for p in args.inputs], 'unique_candidates': len(rows),
              'realizable_cores': sum(r['CRT_realizable'] for r in rows), 'cores': rows}
    args.output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'unique_candidates': len(rows), 'realizable_cores': report['realizable_cores'],
                      'output': str(args.output)}, sort_keys=True))
