#!/usr/bin/env python3
"""Exact arithmetic and symbolic hypothesis controls for the curve proof.

This does not certify Northcott or the universal curve theorem by enumeration.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sympy as sp


def quotients(r,x):
    a,c,d,q=x
    nums=[d*d-r*r*q*q,d*d-q*q,c*c-r*r*a*a,c*c-a*a]
    assert all(n%u==0 for n,u in zip(nums,x))
    return [n//u for n,u in zip(nums,x)]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    known=[]
    for r,x in [(2,[1089859,1627375,3121631,2087631]),
                (3,[406,712,1265,731])]:
        a,c,d,q=x;H=max(x)
        assert min(x)*4>=H
        cross=[gcd(a,d),gcd(a,q),gcd(c,d),gcd(c,q)]
        assert cross==[1,1,1,1]
        same=[gcd(a,c),gcd(d,q)]
        assert all((r*r-1)%z==0 for z in same)
        quotient=quotients(r,x)
        extended=x+quotient
        assert reduce(gcd,extended)==1
        height_ratio=Fraction(max(map(abs,extended)),H)
        assert 1<=height_ratio<=4*(1+r*r)
        pair_ratios=[]
        for i in range(4):
            for j in range(i+1,4):
                ratio=Fraction(max(x[i],x[j]),H*gcd(x[i],x[j]))
                assert Fraction(1,4*(r*r-1))<=ratio<=1
                pair_ratios.append({'pair':[i,j],'ratio':str(ratio)})
        known.append({'r':r,'core':x,'cross_gcds':cross,'same_side_gcds':same,
                      'quotients':quotient,'extended_height_ratio':str(height_ratio),
                      'pair_height_ratios':pair_ratios,'extended_vector_primitive':True})
    t=sp.symbols('t')
    controls=[]
    for label,r,x in [
        ('r_equals_one_is_essential',1,[2*t,4*t+1,2*t+1,6*t+1]),
        ('bilateral_cage_is_essential',2,[4*t+1,sp.Integer(1),8*t+3,2*t+1])]:
        a,c,d,q=x
        nums=[d*d-r*r*q*q,d*d-q*q,c*c-r*r*a*a,c*c-a*a]
        quotient=[]
        for n,u in zip(nums,x):
            v,rem=sp.div(n,u,t)
            assert rem==0
            assert all(co.q==1 for co in sp.Poly(v,t).all_coeffs())
            quotient.append(str(v))
        # Pairwise Bezout constants determine the sole possible common primes.
        determinants=[]
        for i in range(4):
            for j in range(i+1,4):
                det=sp.resultant(x[i],x[j],t)
                determinants.append(str(det))
                assert abs(det) in (1,2,4)
                if abs(det)>1:
                    assert any(sp.Poly(z,t).nth(0)%2==1 and sp.Poly(z,t).nth(1)%2==0 for z in (x[i],x[j]))
        if r==1:
            assert all(v in {'1','-1','2','-2','4','-4'} for v in determinants)
            assert all(z.subs(t,1)>0 for z in x)
            for z in x:
                delta=sp.Poly(4*z-(6*t+1),t)
                assert delta.degree()<=1 and delta.LC()>=0 and delta.eval(1)>=0
        controls.append({'control':label,'r':r,'coordinates':list(map(str,x)),
                         'quotients':quotient,'pairwise_resultants':determinants,
                         'meaning':'Explicit symbolic hypothesis control, not a new binary or ternary core.'})
    out={'status':'PASS_EXACT_CONTROLS','known_witnesses':known,'symbolic_hypothesis_controls':controls,
         'sympy_version':sp.__version__,
         'non_claims':['No scan of new core domains.',
                       'The universal curve theorem has a written proof using classical height theory and Weil reciprocity.',
                       'These finite checks do not replace that proof or constitute Lean certification.',
                       'No global uniqueness or uniform numerical height bound.']}
    txt=json.dumps(out,indent=2,ensure_ascii=False)+'\n'
    if args.output:args.output.write_text(txt)
    else:print(txt,end='')


if __name__=='__main__':main()
