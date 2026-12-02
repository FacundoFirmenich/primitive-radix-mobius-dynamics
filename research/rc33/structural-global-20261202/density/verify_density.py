#!/usr/bin/env python3
"""Exact checks for the local-density, Jacobi and finite-prime results.

The universal results are proved in DENSITY_AND_RECIPROCITY_ES.md.
This program verifies the finite assertions recorded in its JSON output.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, prod, log, pi
from pathlib import Path


def sigma_truncated(p,n):
    r=Fraction(p-1,p)
    coefficient=8-Fraction(2,p-1)
    return r**4+coefficient*r**3*sum((Fraction(1,p**(2*k)) for k in range(1,n)),Fraction())+coefficient*r**2/Fraction(p**(2*n))


def jacobi(a,n):
    assert n>0 and n%2==1
    a%=n;answer=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):answer=-answer
        a,n=n,a
        if a%4==n%4==3:answer=-answer
        a%=n
    return answer if n==1 else 0


def four_gates(A,C,D,Q):
    values=(A,C,D,Q)
    return all(x>0 and x%2 for x in values) and all(gcd(x,y)==1 for x,y in combinations(values,2)) and (D*D-4*Q*Q)%A==0 and (D*D-Q*Q)%C==0 and (C*C-4*A*A)%D==0 and (C*C-A*A)%Q==0


def reciprocity_data(A,C,D,Q):
    assert four_gates(A,C,D,Q)
    plus=(gcd(A,D+2*Q),gcd(C,D+Q),gcd(D,C+2*A),gcd(Q,C+A))
    minus=(gcd(A,D-2*Q),gcd(C,D-Q),gcd(D,C-2*A),gcd(Q,C-A))
    assert tuple(x*y for x,y in zip(plus,minus))==(A,C,D,Q)
    left=jacobi(2,A*D)*jacobi(-1,prod(plus))
    right=(-1)**(((A*C-1)//2)*((D*Q-1)//2))
    assert left==right
    return {'plus':plus,'minus':minus,'left':left,'right':right}


def local_pass(A,C,D,Q,E,j,p):
    assert D==2*E-j*A
    vals=[A,C,D,Q]
    assert sum(x%p==0 for x in vals)<=1
    active=[(A,E*E-Q*Q),(C,D*D-Q*Q),(D,C*C-4*A*A),(Q,C*C-A*A)]
    for m,polynomial in active:
        modulus=1
        while m%p==0:modulus*=p;m//=p
        assert polynomial%modulus==0
    # In the constructed rays all listed primes are units except D at p=3,j=-1.
    if j==-1 and p==3:
        assert D%3==0 and D%9!=0 and (2*C-2*A)%3==0
        assert all(x%3 for x in (A,C,Q,E))
    else: assert all(x%p for x in (A,C,D,Q,E))


def sieve(n):
    a=bytearray(b'\x01')*(n+1);a[:2]=b'\x00\x00'
    for k in range(2,int(n**0.5)+1):
        if a[k]:a[k*k:n+1:k]=b'\x00'*(((n-k*k)//k)+1)
    return [k for k in range(2,n+1) if a[k]]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--counts',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    local=[]
    for line in args.counts.read_text().splitlines():
        row=json.loads(line);p=row['p'];n=row['n'];m=p**n
        expected=sigma_truncated(p,n)*m**4
        assert expected.denominator==1 and expected==row['accepted']
        assert sum(row['by_active_modulus'])==row['accepted']
        if n==1:assert row['accepted']==(p-1)**4+8*(p-1)**2-2*(p-1)
        local.append(row)
    known=reciprocity_data(1089859,1627375,3121631,2087631)
    checked=0;examples=[]
    for A in range(1,62,2):
        for C in range(1,62,2):
            if gcd(A,C)>1:continue
            for D in range(1,62,2):
                if gcd(A,D)>1 or gcd(C,D)>1 or (C*C-4*A*A)%D:continue
                for Q in range(1,62,2):
                    if four_gates(A,C,D,Q):
                        reciprocity_data(A,C,D,Q);checked+=1
                        if len(examples)<8:examples.append([A,C,D,Q])
    primes=sieve(101)
    ray=[]
    for j in (1,-1):
        step=(210 if j==1 else 42)*prod(primes)
        for scale in (1,2,7):
            t=scale*step
            if j==1:A,C,D,Q,E=20*t+1,30*t+1,44*t+1,36*t+1,32*t+1
            else:A,C,D,Q,E=20*t+1,34*t+1,66*t+3,38*t+1,23*t+1
            assert A<C<Q<2*A and 2*A<D<2*C and A<E<2*A and E!=Q and D==2*E-j*A
            assert all(x%2 for x in (A,C,D,Q,E)) and gcd(A,E)==1
            assert all(gcd(x,y)==1 for x,y in combinations((A,C,D,Q),2))
            for p in primes:
                if p!=2:local_pass(A,C,D,Q,E,j,p)
            residual=112 if j==1 else 315
            assert (20*20*(E*E-Q*Q)+residual)%A==0
            assert A>residual and (E*E-Q*Q)%A!=0
            ray.append({'j':j,'scale':scale,'t':str(t),'A':str(A),'finite_prime_bound':101,'first_gate_fails':True})
    # This product belongs to the explicitly defined independent-root MODEL.
    # Exact rational prefix and an elementary tail bound; no observed-core count.
    N=10000;correction=Fraction(1);coprime_correction=Fraction(1)
    for p in sieve(N):
        if p==2:continue
        correction*=Fraction(p**4+4*p**3-12*p*p+6*p+1,(p+1)**4)
        coprime_correction*=Fraction((p-1)**3*(p+7),(p+1)**4)
    lower=correction*(1-Fraction(18,N))
    coprime_lower=coprime_correction*(1-Fraction(24,N))
    a=log(2);b=log(Fraction(4,3))
    coprime_million=prod(((p-1)**3*(p+7)/(p+1)**4 for p in sieve(1000000) if p!=2))
    model_values=[]
    for H in (1000000,1000000000):
        raw=(2/pi**2)**4*((a**3-b**3)/12)*log(H)**5/5
        model_values.append({'H':H,'raw_leading_term_approx':raw,'with_only_coprimality_weight_approx':raw*coprime_million})
    out={
      'status':'PASS','local_residue_cases':local,'local_residues_examined':sum(x['residues_examined'] for x in local),
      'known_core_reciprocity':known,'small_four_gate_tuples_checked':checked,
      'small_four_gate_scope':'All positive odd A,C,D,Q <=61, pairwise coprime, satisfying the four homogeneous quadratic gates; no geometric claim.',
      'small_four_gate_examples':examples,'finite_prime_rays':ray,
      'formal_model_only':{'prime_prefix_bound':N,'unit_and_CRT_correction_prefix_approx':float(correction),'unit_and_CRT_correction_lower_bound_approx':float(lower),'unit_and_CRT_bound_formula':'P_N*(1-18/N) <= P_infinity <= P_N','coprimality_correction_prefix_approx':float(coprime_correction),'coprimality_correction_lower_bound_approx':float(coprime_lower),'coprimality_bound_formula':'P_N*(1-24/N) <= P_infinity <= P_N','I_plus_formula':'(log(2)^3-log(4/3)^3)/12','I_minus_formula':'log(4/3)^3/12','I_plus_approx':(a**3-b**3)/12,'I_minus_approx':b**3/12},
      'floating_model_control_only':{'coprimality_prime_prefix_bound':1000000,'coprimality_prefix_approx':coprime_million,'leading_term_evaluations':model_values,'not_an_actual_core_count':True},
      'non_claims':['No asymptotic for actual realizable cores','No probability of global uniqueness','No full global counterexample','No global minimum base result','No classification of all reciprocity constraints']}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':'PASS','local_cases':len(local),'residues_examined':out['local_residues_examined'],'jacobi_tuples':checked,'ray_controls':len(ray),'formal_product_interval_approx':[float(lower),float(correction)]}))


if __name__=='__main__':main()
