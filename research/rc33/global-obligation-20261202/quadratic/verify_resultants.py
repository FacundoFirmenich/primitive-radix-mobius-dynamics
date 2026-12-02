#!/usr/bin/env python3
"""Exact controls for the four-resultant obstruction; no core census."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sympy as sp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    T, k = sp.symbols('T k')
    M = sp.Matrix([[1,-k,0,0],[0,0,1,-1],[-k,0,1,0],[0,-1,0,1]])
    determinant = sp.factor(M.det())
    assert sp.expand(determinant - (k*k-1)) == 0
    symmetry_domains = []
    for n in (1,2):
        a = sp.symbols(f'a0:{n+1}')
        b = sp.symbols(f'b0:{n+1}')
        F = sum(a[i]*T**i for i in range(n+1))
        G = sum(b[i]*T**i for i in range(n+1))
        FG = sp.resultant(F,G,T)
        GF = sp.resultant(G,F,T)
        assert sp.expand(FG-(-1)**(n*n)*GF) == 0
        symmetry_domains.append({'generic_degrees':[n,n], 'identity':'PASS'})
    a0,a1,a2,b0,b1,c0,c1 = sp.symbols('a0 a1 a2 b0 b1 c0 c1')
    F=a0+a1*T+a2*T*T;G=b0+b1*T;H=c0+c1*T
    assert sp.expand(sp.resultant(F,G*H,T)-sp.resultant(F,G,T)*sp.resultant(F,H,T)) == 0
    repeated = []
    A=3*(T-2)**2;Q=5*T*T+7*T+11
    for r in (2,3):
        D=sp.expand(r*Q+7*A)
        assert sp.rem(D*D-r*r*Q*Q,A,T) == 0
        RAD=sp.resultant(A,D,T);RAQ=sp.resultant(A,Q,T)
        assert RAD**2 == r**4*RAQ**2
        assert sp.gcd(A,Q) == 1
        repeated.append({'r':r,'A':str(A),'Q':str(Q),'D':str(D),
                         'resultant_AD':int(RAD),'resultant_AQ':int(RAQ),
                         'n':2,'root_multiplicity':2,'leading_A':3})
    def four_gates(polys,r):
        A,C,D,Q=polys
        numerators=[D*D-r*r*Q*Q,D*D-Q*Q,C*C-r*r*A*A,C*C-A*A]
        remainders=[sp.rem(sp.expand(num),den,T) for num,den in zip(numerators,polys)]
        assert remainders==[0,0,0,0]
        for i,j in [(0,2),(0,3),(1,2),(1,3)]:
            assert sp.degree(sp.gcd(polys[i],polys[j]),T)==0
        return {'coordinates':[str(x) for x in polys], 'r':r,
                'degrees':[int(sp.degree(x,T)) for x in polys],
                'remainders':[str(x) for x in remainders],
                'cross_gcds_constant':True,'genuine_normal_core_family':False}
    unequal = four_gates([T,sp.Integer(1),2*T+1,(T+1)/2],2)
    unit_weight = four_gates([T,2*T+1,3*T+1,T+1],1)
    result={'status':'PASS','arithmetic':'Exact SymPy polynomials and integer/rational resultants',
            'sympy_version':sp.__version__,'symbolic_matrix_determinant':str(determinant),
            'generic_symmetry_domains':symmetry_domains,
            'generic_multiplicativity_degrees':[2,1,1],
            'repeated_root_nonmonic_controls':repeated,
            'hypothesis_boundary_examples':{'unequal_degrees':unequal,'unit_weight':unit_weight},
            'universal_theorem':'Four cross-coprime equal-positive-degree polynomial coordinates satisfying all four gates force r^(4n)=1.',
            'limits':['The universal theorem is proved in the written argument, not inferred from these finite controls.',
                      'No global core enumeration or new core is claimed.',
                      'No uniform bound over all parameterized curves is claimed.']}
    text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    else:print(text,end='')


if __name__=='__main__':main()
