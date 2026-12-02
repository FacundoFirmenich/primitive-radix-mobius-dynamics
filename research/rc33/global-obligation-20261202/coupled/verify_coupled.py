#!/usr/bin/env python3
"""Exact controls for simultaneous splitting matrices; no global core census."""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations, product
import json
from math import gcd
from pathlib import Path
import sympy as sp

KNOWN = (1089859, 1627375, 3121631, 2087631)
SIGNS = list(product((-1, 1), repeat=4))


def determinant(rows):
    n = len(rows)
    total = 0
    for pi in permutations(range(n)):
        sign = (-1) ** sum(pi[i] > pi[j] for i in range(n) for j in range(i+1, n))
        term = sign
        for i in range(n):
            term *= rows[i][pi[i]]
        total += term
    return total


def submatrix(matrix, rows, columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def adjugate(matrix):
    return [[(-1)**(i+j)*determinant(submatrix(matrix, [k for k in range(4) if k != j],
                                             [k for k in range(4) if k != i]))
             for j in range(4)] for i in range(4)]


def gates(x):
    A, C, D, Q = x
    return ((D*D-4*Q*Q) % A == 0 and (D*D-Q*Q) % C == 0
            and (C*C-4*A*A) % D == 0 and (C*C-A*A) % Q == 0)


def primitive(x):
    return all(gcd(x[i], x[j]) == 1 for i, j in combinations(range(4), 2))


def cage(x):
    A, C, D, Q = x
    return A < C < Q < 2*A and 2*A < D < 2*C


def splitting(x, signs):
    A, C, D, Q = x
    ep, et, th, ze = signs
    b = A//gcd(A, D-2*ep*Q)
    d = C//gcd(C, D-et*Q)
    e = D//gcd(D, 2*A-th*C)
    f = Q//gcd(Q, C-ze*A)
    nums = (b*(2*ep*Q-D), d*(D-et*Q), e*(2*A-th*C), f*(C-ze*A))
    assert all(n % z == 0 for n, z in zip(nums, x))
    a, c, v, q = (n//z for n, z in zip(nums, x))
    factors = (b, d, e, f)
    assert primitive(factors)
    assert all(gcd(n, z) == 1 for n, z in zip((a, c, v, q), factors))
    assert a % 2 == v % 2 == 1 and c % 2 == q % 2 == 0
    matrix = [[a, 0, b, -2*ep*b], [0, -c, d, -et*d],
              [2*e, -th*e, -v, 0], [-ze*f, f, 0, -q]]
    assert all(sum(row[i]*x[i] for i in range(4)) == 0 for row in matrix)
    return factors, matrix


def audit(x, signs, geometric=False):
    factors, matrix = splitting(x, signs)
    minors2 = [determinant(submatrix(matrix, rows, cols))
               for rows in combinations(range(4), 2) for cols in combinations(range(4), 2)]
    adj = adjugate(matrix)
    delta = reduce(gcd, (z for row in adj for z in row))
    assert reduce(gcd, minors2) == 1
    assert delta > 0
    ep, et, th, ze = signs
    assert abs(4*ep*th-et*ze) % delta == 0
    assert gcd(delta, 2*sp.prod(factors)) == 1
    assert all(adj[0][j] % (delta*x[0]) == 0 for j in range(4))
    y = [adj[0][j]//(delta*x[0]) for j in range(4)]
    assert reduce(gcd, y) == 1
    assert all(sum(y[i]*matrix[i][j] for i in range(4)) == 0 for j in range(4))
    assert all(adj[i][j] == delta*x[i]*y[j] for i in range(4) for j in range(4))
    assert tuple(z % 2 for z in y) == (1, 0, 1, 1)
    assert all(gcd(y[i], y[j]) == 1 for i in (0,1) for j in (2,3))
    assert (2-th*ze) % gcd(y[0], y[1]) == 0
    assert (2*ep-et) % gcd(y[2], y[3]) == 0
    exceptional_plus = abs(4*ep*th+et*ze)
    assert all(gcd(factors[i], y[j]) == 1 for i in range(4) for j in range(4) if i != j)
    assert all(gcd(factors[i], y[i]) == gcd(factors[i], exceptional_plus) for i in range(4))
    A,C,D,Q = x
    nums = [2*A*ze*(D-et*Q)-C*(2*D-et*th*ze*Q),
            -th*D*(ze*A-C)+2*ep*Q*(2*A-th*C),
            D*(ze*A-C)+Q*(2*ep*C-et*ze*A),
            D*(4*ep*A-et*th*C)+2*ep*et*Q*(th*C-2*A)]
    K, product_x = sp.prod(factors), sp.prod(x)
    assert all(delta*product_x*factors[i]*y[i] == K*x[i]*nums[i] for i in range(4))
    if geometric:
        assert cage(x)
        assert all(y)
        limits = (Fraction(11, 2), Fraction(11, 2), Fraction(7), Fraction(11))
        for i in range(4):
            bound = limits[i]*sp.prod(factors[k] for k in range(4) if k != i)
            assert abs(adj[0][i]) < bound
            assert delta*x[0] < bound
    return factors, y, delta


def symbolic_checks():
    A, C, D, Q = sp.symbols('A C D Q', nonzero=True)
    ep, et, th, ze = sp.symbols('ep et th ze', nonzero=True)
    M = sp.Matrix([[(2*ep*Q-D)/A, 0, 1, -2*ep],
                   [0, -(D-et*Q)/C, 1, -et],
                   [2, -th, -(2*A-th*C)/D, 0],
                   [-ze, 1, 0, -(C-ze*A)/Q]])
    nums = [2*A*ze*(D-et*Q)-C*(2*D-et*th*ze*Q),
            -th*D*(ze*A-C)+2*ep*Q*(2*A-th*C),
            D*(ze*A-C)+Q*(2*ep*C-et*ze*A),
            D*(4*ep*A-et*th*C)+2*ep*et*Q*(th*C-2*A)]
    x = (A, C, D, Q)
    for i in range(4):
        expected = x[i]*nums[i]/sp.prod(x[k] for k in range(4) if k != i)
        assert sp.factor(M.minor_submatrix(i, i).det()-expected) == 0
    assert all(sp.factor(z) == 0 for z in M*sp.Matrix(x))
    a, c, v, q = sp.symbols('a c v q')
    N = sp.Matrix([[a, 0, 1, -2*ep], [0, -c, 1, -et],
                   [2, -th, -v, 0], [-ze, 1, 0, -q]])
    pivot = N.extract([0, 2], [1, 3])
    schur = N.extract([1, 3], [0, 2])-N.extract([1, 3], [1, 3])*pivot.inv()*N.extract([0, 2], [0, 2])
    targets = sp.Matrix([[-(a*et*th+4*c*ep), 2*c*v*ep+2*ep*th-et*th],
                         [-(a*q*th+2*ep*th*ze-4*ep), -(2*v*ep+q*th)]])
    assert all(sp.factor(z) == 0 for z in 2*ep*th*schur-targets)
    W = sp.Matrix([[0, 0, 1, 2], [0, 0, 1, 1], [2, 1, 0, 0], [1, 1, 0, 0]])
    ds, hs = sp.symbols('d0:4'), sp.symbols('h0:4')
    allowed = []
    for pi in permutations(range(4)):
        V = W.T.extract(pi, pi)
        if any(bool(V[i, j]) != bool(W[i, j]) for i in range(4) for j in range(4)):
            continue
        equations = [hs[i]-ds[j]+int(V[i, j] == 2)-int(W[i, j] == 2)
                     for i in range(4) for j in range(4) if W[i, j]]
        solution = sp.solve(equations+[ds[0], ds[2]], list(ds)+list(hs), dict=True)
        if solution:
            allowed.append({'permutation': list(pi), 'column_two_exponents': [int(solution[0][d]) for d in ds]})
    assert len(allowed) == 4
    return {'principal_minor_identities': 4, 'Schur_identities': 4,
            'allowed_transpose_support_permutations': allowed,
            'exponent_polytope_volume': str(Fraction(1, 24)+Fraction(1, 72))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    known, dual, distribution = [], [], {}
    for signs in SIGNS:
        factors, y, delta = audit(KNOWN, signs, geometric=True)
        distribution[str(delta)] = distribution.get(str(delta), 0)+1
        known.append({'signs': signs, 'factors': factors, 'delta': delta, 'primitive_left_kernel': y})
        U, V, W, Z = (factors[i]*y[i] for i in range(4))
        candidates = ((U,V,Z,W), (V,2*U,2*W,Z), (W,Z,2*U,V), (Z,2*W,V,U))
        for kind, raw in enumerate(candidates):
            a,c,d,q = raw
            g1, g2 = gcd(a,c), gcd(d,q)
            x = (abs(a)//g1, abs(c)//g1, abs(d)//g2, abs(q)//g2)
            dual.append({'signs': signs, 'type': kind, 'candidate': x,
                         'all_odd': all(t%2 for t in x), 'pairwise_coprime': primitive(x),
                         'cage': cage(x), 'four_gates': gates(x)})
    assert len(dual) == 64 and not any(z['cage'] or z['four_gates'] for z in dual)
    small = []
    for A, C in product(range(1, 62, 2), repeat=2):
        if gcd(A, C) != 1:
            continue
        for D in range(1, 62, 2):
            if gcd(A,D) != 1 or gcd(C,D) != 1 or (C*C-4*A*A)%D:
                continue
            for Q in range(1, 62, 2):
                x = (A,C,D,Q)
                if primitive(x) and gates(x):
                    small.append(x)
                    for signs in SIGNS:
                        audit(x, signs)
    assert len(small) == 287
    result = {'status': 'PASS', 'symbolic': symbolic_checks(),
              'known_core': KNOWN, 'known_orientations': known,
              'known_delta_distribution': distribution,
              'small_four_gate_domain': {'positive_odd_coordinate_max': 61, 'tuples': len(small),
                                        'orientation_matrices': len(small)*16,
                                        'geometric_cage_imposed': False, 'tuples_checked': small},
              'dual_attempt': {'candidate_count': len(dual), 'cage_survivors': 0,
                               'four_gate_survivors': 0, 'candidates': dual},
              'non_claims': ['No global uniqueness or upper height bound.',
                             'The transpose attempt is checked only on the authentic core.',
                             'The small tuple domain checks Smith only, not the geometric triple theorem.',
                             'No global asymptotic follows from the exponent-polytope volume.']}
    text = json.dumps(result, indent=2, ensure_ascii=False)+'\n'
    if args.output:
        args.output.write_text(text)
        print(json.dumps({'status':'PASS','small_tuples':len(small),'matrices':len(small)*16,
                          'known_orientations':16,'dual_candidates':64,'output':str(args.output)}))
    else:
        print(text, end='')


if __name__ == '__main__':
    main()
