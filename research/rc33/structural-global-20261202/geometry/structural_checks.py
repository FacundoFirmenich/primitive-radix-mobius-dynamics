#!/usr/bin/env python3
"""Exact identities supporting the written geometry proofs; no global census."""
from __future__ import annotations
from itertools import product,combinations
from math import gcd
import json
from pathlib import Path
import argparse
import sympy as S

def plucker(M):
    P=S.zeros(4)
    for i,k in combinations(range(4),2):
        others=[n for n in range(4) if n not in (i,k)]
        p=(-1)**(i+k+1)*M[:,others].det()
        P[i,k]=p;P[k,i]=-p
    return P

def kappas(P,r=2):
    return [P[0,2]**2-r*r*P[0,3]**2,P[1,2]**2-P[1,3]**2,
            P[2,1]**2-r*r*P[2,0]**2,P[3,1]**2-P[3,0]**2]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args()
    A,C,D,Q,a,c,d,q,j=S.symbols('A C D Q a c d q j',nonzero=True)
    E=(D+j*A)/2
    factors=[(a,A/a),(c,C/c),(d,D/d),(q,Q/q)]
    terms=[(E-Q,E+Q,2),(D-Q,D+Q,2),(2*A-C,2*A+C,1),(C-A,C+A,2)]
    cofactors=[];identities=[]
    for (minus,plus),(left,right,mult) in zip(factors,terms):
        u=left/(mult*minus);v=right/(mult*plus);cofactors.extend([u,v])
        identities.extend([S.cancel(mult*u*minus-left),S.cancel(mult*v*plus-right)])
    identities.extend([S.cancel(x*y-z) for (x,y),z in zip(factors,(A,C,D,Q))])
    identities.append(S.cancel(2*E-j*A-D));assert all(x==0 for x in identities)
    symbols=S.symbols('m0:8');M=S.Matrix(2,4,symbols);P=plucker(M)
    assert all(S.expand(x)==0 for x in M*P)
    z=S.Matrix(S.symbols('z0:4'));x=P*z
    checked=0
    for i,k,l in product(range(4),repeat=3):
        assert S.expand(P[i,k]*x[l]-P[i,l]*x[k]+P[k,l]*x[i])==0;checked+=1
    sign_obstructions=[]
    for alpha,beta,gamma,delta in product((-1,1),repeat=4):
        residual=beta*delta-4*alpha*gamma;assert residual!=0
        sign_obstructions.append({'signs':[alpha,beta,gamma,delta],'residual':residual})
    numeric=[];core=[1089859,1627375,3121631,2087631];A0,C0,D0,Q0=core;E0=2105745
    for eps,eta,theta,zeta in product((-1,1),repeat=4):
        aa=gcd(A0,E0-eps*Q0);b=A0//aa;u=(E0-eps*Q0)//(2*aa);s=b-4*u
        cc=gcd(C0,D0-eta*Q0);dd=C0//cc;w=(D0-eta*Q0)//(2*cc)
        de=gcd(D0,2*A0-theta*C0);ee=D0//de;v=(2*A0-theta*C0)//de
        qf=gcd(Q0,C0-zeta*A0);ff=Q0//qf;t=(C0-zeta*A0)//(2*qf)
        rows=[[s,0,b,-2*eps*b],[0,-2*w,dd,-eta*dd],
              [2*ee,-theta*ee,-v,0],[-zeta*ff,ff,0,-2*t]]
        fac=[b,dd,ee,ff]
        for i,k in combinations(range(4),2):
            mm=S.Matrix([rows[i],rows[k]]);assert mm.rank()==2
            assert mm*S.Matrix(core)==S.zeros(2,1)
            pp=plucker(mm);kk=list(map(int,kappas(pp)))
            assert kk[i]==kk[k]==0 and any(kk)
            assert all(h%coordinate==0 for h,coordinate in zip(kk,core))
            assert all(abs(int(h))<32*fac[i]*fac[k] for h in pp)
            assert A0<5120*fac[i]**2*fac[k]**2
            numeric.append({'signs':[eps,eta,theta,zeta],'pair':[i,k],
                            'factors':[fac[i],fac[k]],'kappas':kk})
    M3=S.Matrix([[16,0,7,-21],[0,-3,4,-4]])
    x3=[406,712,1265,731];partners=[2,2,0,0]
    assert M3*S.Matrix(x3)==S.zeros(2,1)
    assert all(gcd(x3[i],x3[k])==1 for i,k in enumerate(partners))
    P3=plucker(M3);K3=list(map(int,kappas(P3,3)))
    assert K3==[0,0,-31625,3655]
    assert all(h%coordinate==0 for h,coordinate in zip(K3,x3))
    factor_three={'matrix':[[int(y) for y in row] for row in M3.tolist()],
                  'core':x3,'coprime_partners':partners,
                  'plucker':[[int(y) for y in row] for row in P3.tolist()],
                  'kappas':K3,'quotients':[h//coordinate for h,coordinate in zip(K3,x3)]}
    report={'status':'PASS','incidence_rational_inverse_identities':len(identities),
            'generic_kernel_identity':'M*P=0','generic_plucker_identities':checked,
            'all_16_sign_obstructions':sign_obstructions,
            'known_core_all_96_factor_pair_checks':numeric,
            'normal_factor_three_control':factor_three,
            'scope':'Exact symbolic identities and all orientations/pairs of the authentic control; universal conclusions rely on the written proofs.',
            'sympy_version':S.__version__}
    text=json.dumps(report,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    else:print(text,end='')

if __name__=='__main__':main()
