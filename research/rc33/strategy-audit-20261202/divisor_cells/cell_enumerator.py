#!/usr/bin/env python3
"""Exact divisor-cell enumeration for the primitive five-state core.

A_- = a, A_+ = b, C_- = c, C_+ = d,
E-Q = 2*u*a and D-Q = 2*w*c.  No height search is used.
All arithmetic and the ten map evaluations use exact integers/fractions.
"""
import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

from sympy import divisors, factorint


def crt_merge(r, m, s, n):
    g = gcd(m, n)
    if (s-r) % g:
        return None
    nn = n//g
    k = (((s-r)//g)*pow(m//g, -1, nn)) % nn if nn != 1 else 0
    return (r + m*k) % lcm(m, n), lcm(m, n)


def crt_base(A, C, D, Q, E):
    rows = [
        (E*pow(Q, -1, A) % A, A),
        (D*pow(Q, -1, C) % C, C),
        (2*A*pow(C, -1, D) % D, D),
        (C*pow(A, -1, Q) % Q, Q),
        (1, E), (0, 2),
    ]
    r, m = 0, 1
    for s, n in rows:
        sol = crt_merge(r, m, s, n)
        if sol is None:
            return None
        r, m = sol
    return r, m


def verify_maps(A, C, D, Q, E, B):
    X = [Fraction(A,Q), Fraction(C,Q), Fraction(C,D),
         Fraction(2*A,D), Fraction(A,E)]
    T = [B*x - (B*x).__floor__() for x in X]
    S = [1/(1 + B/x - (B/x).__floor__()) for x in X]
    ti, si = [1,0,3,2,4], [4,2,1,0,0]
    return {
        "states": [str(x) for x in X],
        "T_destinations": ti, "S_destinations": si,
        "T_pass": [T[i] == X[ti[i]] for i in range(5)],
        "S_pass": [S[i] == X[si[i]] for i in range(5)],
    }


def enumerate_cell(b, d, u, w, j, include_maps=True):
    if b <= 0 or d <= 0 or w <= 0 or j not in (-1, 1):
        raise ValueError("b,d,w must be positive; j must be ±1")
    if b % 2 == 0 or d % 2 == 0:
        raise ValueError("Canonical A_+ and C_+ are odd")
    t = 4*u-j*b
    F = d*d*t*t - 4*w*w*b*b
    G = d*d*t*t - 64*w*w*b*b
    assert t != 0 and F != 0 and G != 0
    qdivs = [int(x) for x in divisors(abs(F))]
    ddivs = [int(x) for x in divisors(abs(G))]
    stages = Counter()
    results = []
    for Q in qdivs:
        for D in ddivs:
            stages["divisor_pairs"] += 1
            if not (Q < D < 2*Q):
                continue
            stages["Q_lt_D_lt_2Q"] += 1
            if (D-2*Q) % t:
                continue
            a = (D-2*Q)//t
            if a <= 0:
                continue
            stages["positive_integer_a"] += 1
            if (D-Q) % (2*w):
                continue
            c = (D-Q)//(2*w)
            if c <= 0:
                continue
            A, C = a*b, c*d
            if (D+j*A) % 2:
                continue
            E = (D+j*A)//2
            stages["integral_A_C_E"] += 1
            if not (A < C < Q < 2*A and 2*A < D < 2*C and A < E < 2*A):
                continue
            if E == Q or E % 2 == 0:
                continue
            stages["geometry_odd_E"] += 1
            core = [A, C, D, Q]
            if any(x % 2 == 0 for x in core):
                continue
            if any(gcd(x,y) != 1 for x,y in combinations(core, 2)):
                continue
            if gcd(A,E) != 1:
                continue
            stages["primitivity"] += 1
            if ((E*E-Q*Q) % A or (D*D-Q*Q) % C or
                (C*C-4*A*A) % D or (C*C-A*A) % Q):
                continue
            stages["four_divisibilities"] += 1
            if not (gcd(A,E-Q) == a and gcd(A,E+Q) == b and
                    gcd(C,D-Q) == c and gcd(C,D+Q) == d):
                continue
            if E-Q != 2*u*a or D-Q != 2*w*c:
                continue
            stages["canonical_cell"] += 1
            bm = crt_base(A,C,D,Q,E)
            if bm is None:
                continue
            stages["CRT_realizable"] += 1
            B0, modulus = bm
            B = B0 if B0 >= 2 else B0 + modulus
            out = {"A": A, "C": C, "D": D, "Q": Q, "E": E,
                   "a":a, "b":b, "c":c, "d":d, "u":u, "w":w,
                   "j":j, "B_min_in_cell":B, "B_residue":B0,
                   "B_modulus":modulus,
                   "g":gcd(E,C), "h":gcd(E,Q)}
            if include_maps:
                out["map_verification"] = verify_maps(A,C,D,Q,E,B)
                assert all(out["map_verification"]["T_pass"])
                assert all(out["map_verification"]["S_pass"])
            results.append(out)
    return {"parameters":{"j":j,"b":b,"d":d,"u":u,"w":w},
            "t":t,"F":F,"G":G,
            "F_factors":{str(k):int(v) for k,v in factorint(abs(F)).items()},
            "G_factors":{str(k):int(v) for k,v in factorint(abs(G)).items()},
            "Q_divisors_count":len(qdivs), "D_divisors_count":len(ddivs),
            "stages":dict(stages),"cores":results}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--b",type=int,default=361)
    ap.add_argument("--d",type=int,default=277)
    ap.add_argument("--u",type=int,default=3)
    ap.add_argument("--w",type=int,default=88)
    ap.add_argument("--j",type=int,default=1,choices=(-1,1))
    args = ap.parse_args()
    print(json.dumps(enumerate_cell(args.b,args.d,args.u,args.w,args.j),indent=2))
