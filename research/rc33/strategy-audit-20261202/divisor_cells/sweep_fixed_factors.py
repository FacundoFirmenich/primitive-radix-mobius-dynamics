#!/usr/bin/env python3
"""Exhaust all admissible signed u,w for fixed canonical A_+=b,C_+=d.

Factor only the four linear factors, using an integer SPF table.  The bounds
on u,w are consequences of the open geometric inequalities.  No height cap
is imposed.  Candidate cores are checked independently against the original
four divisibilities, six CRT congruences, and ten rational-map edges.
"""
import argparse
import bisect
import json
import time
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path

from cell_enumerator import crt_base, verify_maps


def build_spf(n):
    spf = [0]*(n+1)
    for p in range(2, isqrt(n)+1):
        if spf[p] == 0:
            for m in range(p*p, n+1, p):
                if spf[m] == 0:
                    spf[m] = p
    return spf


def run(b, d, quiet=False):
    if b < 3 or d < 3 or b%2 == 0 or d%2 == 0 or gcd(b,d) != 1:
        raise ValueError("b,d must be odd, >=3, and coprime")
    started = time.monotonic()
    spf = build_spf(6*b*d)

    @lru_cache(maxsize=None)
    def factor(n):
        n = abs(n)
        pairs = []
        while n > 1:
            p = spf[n] or n
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            pairs.append((p,e))
        return tuple(pairs)

    def product_divisors(x, y):
        powers = Counter(dict(factor(x)))
        powers.update(dict(factor(y)))
        ds = [1]
        for p,e in powers.items():
            old = ds[:]
            q = 1
            for _ in range(e):
                q *= p
                ds.extend(v*q for v in old)
        return sorted(ds)

    counters = Counter()
    by_j = {}
    results = []
    for j in (1,-1):
        stats = Counter()
        us = [u for u in range(-b, b+1)
              if u != 0 and ((-b < 4*u < b) if j==1 else (-2*b < 4*u < -b))]
        for u in us:
            for w in range(1,(d+1)//2):
                stats["cells_in_geometric_cofactor_box"] += 1
                # Canonical split implies these two coprimalities.
                if gcd(b,u) != 1 or gcd(d,w) != 1:
                    continue
                stats["canonical_cofactor_cells"] += 1
                s = j*b-4*u
                assert 0 < s < 2*b
                F1,F2 = d*s-2*w*b, d*s+2*w*b
                G1,G2 = d*s-8*w*b, d*s+8*w*b
                F,G = F1*F2,G1*G2
                assert F != 0 and G != 0
                qds = product_divisors(F1,F2)
                dds = product_divisors(G1,G2)
                stats["all_divisor_pairs_represented"] += len(qds)*len(dds)
                # Q,D are coprime to A,C and to w | D-Q.
                other = b*d*w
                qs = [Q for Q in qds if Q > 1 and gcd(Q,other)==1]
                ds = [D for D in dds if D > 1 and gcd(D,other)==1]
                stats["pairs_after_necessary_gcd_filters"] += len(qs)*len(ds)
                for Q in qs:
                    lo = bisect.bisect_right(ds,Q)
                    hi = bisect.bisect_left(ds,2*Q)
                    stats["Q_lt_D_lt_2Q_pairs"] += hi-lo
                    for D in ds[lo:hi]:
                        if (2*Q-D) % s:
                            continue
                        stats["integral_a"] += 1
                        a = (2*Q-D)//s
                        if (D-Q) % (2*w):
                            continue
                        c = (D-Q)//(2*w)
                        A,C = a*b,c*d
                        E = (D+j*A)//2
                        if (D+j*A) % 2:
                            continue
                        if not (A < C < Q < 2*A and 2*A < D < 2*C and A < E < 2*A):
                            continue
                        if E==Q or E%2==0:
                            continue
                        stats["full_geometry_and_odd_E"] += 1
                        core = [A,C,D,Q]
                        if any(v%2==0 for v in core):
                            continue
                        if any(gcd(x,y)!=1 for x,y in combinations(core,2)) or gcd(A,E)!=1:
                            continue
                        stats["primitive_geometry"] += 1
                        if ((E*E-Q*Q)%A or (D*D-Q*Q)%C or
                            (C*C-4*A*A)%D or (C*C-A*A)%Q):
                            continue
                        stats["four_divisibilities"] += 1
                        if not (gcd(A,E-Q)==a and gcd(A,E+Q)==b and
                                gcd(C,D-Q)==c and gcd(C,D+Q)==d):
                            continue
                        if E-Q!=2*u*a or D-Q!=2*w*c:
                            continue
                        stats["canonical_core"] += 1
                        bm = crt_base(A,C,D,Q,E)
                        if bm is None:
                            continue
                        stats["CRT_realizable"] += 1
                        B0,modulus = bm
                        B = B0 if B0>=2 else B0+modulus
                        maps = verify_maps(A,C,D,Q,E,B)
                        assert all(maps["T_pass"]) and all(maps["S_pass"])
                        results.append({"j":j,"b":b,"d":d,"u":u,"w":w,
                            "A":A,"C":C,"D":D,"Q":Q,"E":E,
                            "F":F,"G":G,"s":s,"B_residue":B0,
                            "B_min_for_core":B,"B_modulus":modulus,
                            "g":gcd(E,C),"h":gcd(E,Q),"maps":maps})
        by_j[str(j)] = dict(stats)
        counters.update(stats)
        if not quiet:
            print(json.dumps({"completed_j":j,"elapsed_seconds":time.monotonic()-started,
                              "stats":dict(stats)},sort_keys=True),flush=True)
    return {"fixed_factors":{"A_plus":b,"C_plus":d},
            "scope":"All primitive realizable cores at these canonical factors, both j signs; no height bound",
            "total_counters":dict(counters),"by_j":by_j,"cores":results,
            "elapsed_seconds":time.monotonic()-started,
            "linear_factor_cache_entries":factor.cache_info().currsize}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--b",type=int,default=361)
    ap.add_argument("--d",type=int,default=277)
    ap.add_argument("--output",type=Path,
                    default=Path(__file__).with_name("fixed_361_277_result.json"))
    args = ap.parse_args()
    report=run(args.b,args.d)
    args.output.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps({"saved":str(args.output),"cores":len(report["cores"]),
                      "elapsed_seconds":report["elapsed_seconds"]}),flush=True)
