#!/usr/bin/env python3
"""Exact finite controls for the accompanying uniform proofs.

The tested branch domains are explicitly bounded; the universal graph
statements are proved in PRIME_POWER_GRAPH_ES.md, not by this enumeration.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt
import json


def T(B,x):
    z=B*x
    return z-z.numerator//z.denominator


def S(B,x):
    z=B/x
    return 1/(1+z-z.numerator//z.denominator)


def valuation(n,p):
    assert n>0
    v=0
    while n%p==0:
        n//=p;v+=1
    return v


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def order(a,m):
    assert gcd(a,m)==1
    x=a%m;k=1
    while x!=1:
        x=x*a%m;k+=1
        assert k<=m
    return k


def witness(r,j,A,C,D,Q,E,B,M):
    states=[Fraction(A,Q),Fraction(C,Q),Fraction(C,D),Fraction(r*A,D),Fraction(A,E)]
    assert len(set(states))==5 and all(Fraction(1,2)<x<1 for x in states)
    assert D==r*E-j*A
    expected_T=[1,0,3,2,4];expected_S=[4,2,1,0,0]
    for i,x in enumerate(states):
        assert T(B,x)==states[expected_T[i]]
        assert S(B,x)==states[expected_S[i]]
    for mod,coefficient,residue in [(A,Q,E),(C,Q,D),(D,C,r*A),(Q,A,C),(E,1,1),(r,1,0)]:
        assert (B*coefficient-residue)%mod==0
        assert M*coefficient%mod==0
    assert [gcd(B,x.denominator) for x in states]==[1]*5
    assert [gcd(B,x.numerator) for x in states]==[1,1,1,r,1]
    return {'states':[str(x) for x in states],'T':expected_T,'S':expected_S,
            'edges_verified':10,'base':B,'period':M}


def run():
    examples=[]
    for B,x,y,z,w in [(4,Fraction(14,15),Fraction(11,15),Fraction(7,9),Fraction(1,9)),
                      (9,Fraction(51,80),Fraction(59,80),Fraction(17,19),Fraction(1,19))]:
        assert T(B,x)==y and T(B,y)==x and S(B,x)==z and T(B,z)==w
        examples.append({'base':B,'T_cycle':[str(x),str(y)],'S_image':str(z),
                         'next_T':str(w),'is_common_component':False})
    branch_domains=[]
    for ell,e in [(2,2),(2,3),(3,2),(5,2)]:
        B=ell**e;fractions=0;branches=0
        expected={0:1,**{u:ell**u-ell**(u-1) for u in range(1,e)},e:B-B//ell}
        for P in range(2,41):
            if P%ell==0:continue
            for Q in range(P+1,2*P):
                if gcd(P,Q)!=1:continue
                y=Fraction(P,Q);preimages=[];counts=Counter()
                for k in range(B):
                    x=Fraction(B*P,Q+(B-1+k)*P)
                    assert Fraction(1,2)<x<1 and S(B,x)==y
                    preimages.append(x);counts[valuation(x.numerator,ell)]+=1
                    if valuation(x.numerator,ell)<e:
                        assert (k-1+Q*pow(P,-1,ell))%ell==0
                assert len(set(preimages))==B and dict(counts)==expected
                assert sum(n for u,n in counts.items() if u<e)==B//ell
                fractions+=1;branches+=B
        branch_domains.append({'prime':ell,'exponent':e,'base':B,
                               'numerator_upper_bound':40,'fractions':fractions,
                               'inverse_branches':branches,'valuation_counts_per_fraction':expected})
    binary=witness(2,1,1089859,1627375,3121631,2087631,2105745,
                   2720751096305053288157586672376,3245172386374697665101193455750)
    ternary=witness(3,1,406,712,1265,731,557,88011536665779,223336848698040)
    assert all(prime(p) for p in (19,277,557))
    obstructions=[]
    for label,wit,m,c in [('binary_square',binary,19,1),('binary_twice_square',binary,277,2),
                        ('ternary_square',ternary,8,1),('ternary_thrice_square',ternary,557,3)]:
        assert wit['period']%m==0
        target=wit['base']%m
        residues=sorted({c*z*z%m for z in range(m)})
        assert target not in residues
        obstructions.append({'name':label,'modulus':m,'coefficient':c,
                             'target_residue':target,'full_residue_set':residues})
    orders={'ord_19_2':order(2,19),'ord_277_2':order(2,277),
            'ord_8_3':order(3,8),'ord_557_3':order(3,557)}
    assert orders=={'ord_19_2':18,'ord_277_2':92,'ord_8_3':2,'ord_557_3':556}
    return {'status':'PASS','arithmetic':'Python integers and Fraction',
            'branch_domains':branch_domains,'separating_examples':examples,
            'known_witnesses':{'binary':binary,'ternary':ternary},
            'square_class_obstructions':obstructions,'exact_orders':orders,
            'scope':{'graph_theorems':'Uniform, proved in the accompanying document; not established by finite testing',
                     'fiber_exclusions':'All bases in the two specified known CRT families',
                     'new_MIN1_bound':False,'new_MIN5_bound':False,
                     'all_prime_power_bases_excluded':False}}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output')
    args=parser.parse_args()
    report=run();data=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        from pathlib import Path
        Path(args.output).write_text(data)
        print(json.dumps({'status':'PASS','output':args.output,
                          'fractions':sum(x['fractions'] for x in report['branch_domains']),
                          'inverse_branches':sum(x['inverse_branches'] for x in report['branch_domains']),
                          'known_edges':20}))
    else:print(data,end='')
