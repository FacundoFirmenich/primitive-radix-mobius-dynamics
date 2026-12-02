#!/usr/bin/env python3
"""Exact small-domain verification for the two specified cofactor mutations."""
import argparse
import json
from math import gcd
from pathlib import Path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    divisors=[d for d in range(1,256) if 255%d==0]
    rows=[]
    a_cases=q_positions=0
    for D in divisors:
        for A in range(1,(D+1)//2,2):
            if not 2*A<D<4*A or gcd(A,D)>1:
                continue
            for j in (-1,1):
                E=(D+j*A)//2
                if E%2==0 or not A<E<2*A:
                    continue
                a_cases+=1
                for C in range(A+2,2*A,2):
                    if not D<2*C or gcd(A,C)>1 or gcd(C,D)>1:
                        continue
                    if (C*C-4*A*A)%D:
                        continue
                    odd=C*C-A*A
                    while odd%2==0:
                        odd//=2
                    inside=[]
                    survivors=[]
                    for Q in range(C+2,2*A,2):
                        q_positions+=1
                        if odd%Q==0:
                            inside.append(Q)
                        if E==Q or any(gcd(Q,z)>1 for z in (A,C,D)):
                            continue
                        if (C*C-A*A)%Q==0:
                            survivors.append(Q)
                    rows.append({'D':D,'A':A,'C':C,'j':j,'E':E,
                                 'odd_part':odd,'divisors_in_interval':inside,
                                 'primitive_Q_survivors':survivors})
    assert a_cases==16 and q_positions==94 and len(rows)==7
    assert all(not row['primitive_Q_survivors'] for row in rows)
    second_pairs=[(a,c) for a in range(1,16,2) for c in range(1,16,2)
                  if 15%a==15%c==0 and a<c<2*a and gcd(a,c)==1]
    assert second_pairs==[(3,5)]
    second_tuples=[(a,c,q) for a,c in second_pairs for q in range(c+2,2*a,2)]
    assert not second_tuples
    A,C,D,Q=1089859,1627375,3121631,2087631
    aa=(D*D-4*Q*Q)//A
    cc=(D*D-Q*Q)//C
    dd=(C*C-4*A*A)//D
    qq=(C*C-A*A)//Q
    assert (cc*cc-aa*aa)%Q==0
    assert (cc*cc-4*aa*aa)%D == (-255*pow(Q,4,D)*pow(4*A*A,-1,D))%D !=0
    assert (dd*dd-4*qq*qq)%A == (-15*pow(C,4,A)*pow(4*Q*Q,-1,A))%A !=0
    assert (dd*dd-qq*qq)%C == (15*pow(A,4,C)*pow(Q*Q,-1,C))%C !=0
    result={'status':'PASS','D_divisors':divisors,'A_geometry_cases':a_cases,
            'Q_geometric_positions':q_positions,'rows':rows,
            'surviving_four_gate_tuples':0,'second_mutation_pairs':second_pairs,
            'known_core_residue_identities_checked':4,
            'scope':'Only the two specified simultaneous cofactor substitutions; arbitrary birational descents remain unclassified.'}
    text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.write_text(text)
    else:
        print(text,end='')


if __name__=='__main__':
    main()
