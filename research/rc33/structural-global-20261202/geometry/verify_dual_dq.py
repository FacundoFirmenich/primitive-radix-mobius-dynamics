#!/usr/bin/env python3
"""Independent original-contract checks and optional small divisor-pair oracle."""
from __future__ import annotations
import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import gcd,isqrt,lcm
from pathlib import Path
import time

def crt(equations):
    r,m=0,1
    for a,n in equations:
        g=gcd(m,n)
        if (a-r)%g:return None
        k=((a-r)//g*pow(m//g,-1,n//g))%(n//g) if n//g>1 else 0
        r=(r+m*k)%(m*(n//g));m*=n//g
    return r,m

def check(row, require_crt=True):
    j,A,C,D,Q,E=[row[k] for k in ('j','A','C','D','Q','E')]
    if not(j in (-1,1) and A<C<Q<2*A and 2*A<D<2*C and A<E<2*A and E!=Q and D==2*E-j*A):return None
    if any(v%2==0 for v in (A,C,D,Q,E)):return None
    if any(gcd(x,y)!=1 for x,y in combinations((A,C,D,Q),2)) or gcd(A,E)!=1:return None
    if any(num%den for num,den in ((E*E-Q*Q,A),(D*D-Q*Q,C),(C*C-4*A*A,D),(C*C-A*A,Q))):return None
    if not require_crt:return True
    result=crt([(E*pow(Q,-1,A)%A,A),(D*pow(Q,-1,C)%C,C),
                (2*A*pow(C,-1,D)%D,D),(C*pow(A,-1,Q)%Q,Q),(1,E),(0,2)])
    if result is None:return None
    B,M=result
    states=[Fraction(A,Q),Fraction(C,Q),Fraction(C,D),Fraction(2*A,D),Fraction(A,E)]
    assert len(set(states))==5 and all(Fraction(1,2)<x<1 for x in states)
    edges=[]
    for x in states:
        v=B*x; T=v-v.numerator//v.denominator
        w=Fraction(B,1)/x; S=1/(1+w-w.numerator//w.denominator)
        assert T in states and S in states
        edges.append([states.index(T),states.index(S)])
    assert [x[0] for x in edges]==[1,0,3,2,4]
    assert [x[1] for x in edges]==[4,2,1,0,0]
    return {'j':j,'A':A,'C':C,'D':D,'Q':Q,'E':E,'base':str(B),'period':str(M),
            'states':[str(x) for x in states],'edges':edges}

def divs(n):
    n=abs(n);out=[]
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            if i%2:out.append(i)
            if n//i!=i and (n//i)%2:out.append(n//i)
    return out

def oracle(limit):
    four=set();real=set();cells=0;pair_divisors=0
    for e in range(3,limit+1,2):
      for f in range(3,limit+1,2):
       if gcd(e,f)!=1:continue
       for theta in (-1,1):
        for zeta in (-1,1):
         for v in range(1,2*e,2):
          if gcd(v,e)!=1 or not (2*v<e if theta==1 else e<v<2*e):continue
          for t in range(1,f):
           if gcd(t,f)!=1 or not (4*t<f if zeta==1 else f<2*t<2*f):continue
           F=(f*v)**2-(e*t)**2;G=(f*v)**2-16*(e*t)**2
           assert F and G
           aa,cc=divs(F),divs(G)
           for j in (-1,1):
            cells+=1
            for A in aa:
             for C in cc:
              pair_divisors+=1
              dn=e*(2*A-theta*C);qn=f*(C-zeta*A)
              if dn%v or qn%(2*t):continue
              D=dn//v;Q=qn//(2*t)
              if (D+j*A)%2:continue
              E=(D+j*A)//2
              row={'j':j,'A':A,'C':C,'D':D,'Q':Q,'E':E}
              if not check(row,False):continue
              if e!=D//gcd(D,2*A-theta*C) or f!=Q//gcd(Q,C-zeta*A):continue
              key=tuple(row[k] for k in ('j','A','C','D','Q','E'));four.add(key)
              if check(row):real.add(key)
    return {'limit':limit,'cofactor_cells':cells,'divisor_pairs':pair_divisors,
            'four_gates':sorted(four),'realizable':sorted(real)}

def main():
    p=argparse.ArgumentParser();p.add_argument('records',nargs='*',type=Path);p.add_argument('--oracle',type=int);p.add_argument('--compare',type=Path);p.add_argument('--output',type=Path);args=p.parse_args()
    start=time.monotonic();records=[]
    for path in args.records:
        records.extend(json.loads(line) for line in path.read_text().splitlines() if line.strip())
    known={'j':1,'A':1089859,'C':1627375,'D':3121631,'Q':2087631,'E':2105745}
    control=check(known);assert control and control['base']=='2720751096305053288157586672376'
    all_four=[];real={}
    for row in records:
        assert check(row,False),row
        all_four.append(tuple(row[k] for k in ('j','A','C','D','Q','E')))
        out=check(row)
        if out:real[tuple(out[k] for k in ('j','A','C','D','Q','E'))]=out
    report={'status':'PASS','candidate_records':len(records),'unique_four_gates':len(set(all_four)),
            'realizations':list(real.values()),'positive_control':control}
    if args.oracle:
        report['independent_oracle']=oracle(args.oracle)
        if args.compare:
            other={tuple(json.loads(x)[k] for k in ('j','A','C','D','Q','E')) for x in args.compare.read_text().splitlines() if x.strip()}
            assert other==set(map(tuple,report['independent_oracle']['four_gates']))
            report['independent_comparison']='PASS'
    report['seconds']=time.monotonic()-start
    text=json.dumps(report,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    else:print(text,end='')

if __name__=='__main__':main()
