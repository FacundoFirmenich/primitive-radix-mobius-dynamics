"""Independent divisor-pair replay and exact dynamical checks for the r=3 atlas.

This program deliberately does not use the C++ CRT for D, projective-window
filter, or prefiltered gcd support. It enumerates both divisors Q|F and D|G.
Only the elementary outer ranges for s,t and the full original contract are
shared. Run with --box 20 and the matching C++ JSONL, or --records FILE.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from functools import lru_cache
from math import gcd,lcm
from pathlib import Path
import json
from sympy import divisors

def merge(rows):
    a,m=0,1
    for b,n in rows:
        g=gcd(m,n)
        if (b-a)%g: return None
        nn=n//g
        k=((b-a)//g*pow(m//g,-1,nn))%nn if nn>1 else 0
        a=(a+m*k)%lcm(m,n)
        m=lcm(m,n)
    return (a if a>=2 else a+m),m

def original(A,C,D,Q,E,j):
    if not (A<C<Q<2*A and 3*A<D<2*C and A<E<2*A):return None
    if D!=3*E-j*A or E==Q or gcd(3,A*C*D*Q*E)>1:return None
    if any(gcd(x,y)!=1 for x,y in [(A,Q),(C,Q),(C,D),(A,D),(A,E)]):return None
    if 2%gcd(A,C) or 2%gcd(D,Q):return None
    if any(n%m for m,n in [(A,D*D-9*Q*Q),(C,D*D-Q*Q),(D,C*C-9*A*A),(Q,C*C-A*A)]):return None
    rows=[(E*pow(Q,-1,A)%A,A),(D*pow(Q,-1,C)%C,C),
          (3*A*pow(C,-1,D)%D,D),(C*pow(A,-1,Q)%Q,Q),(1,E),(0,3)]
    return merge(rows)

def edges(A,C,D,Q,E,B):
    raw=[(A,Q),(C,Q),(C,D),(3*A,D),(A,E)]
    states=[Fraction(p,q) for p,q in raw]
    assert len(set(states))==5 and all(Fraction(1,2)<x<1 for x in states)
    assert all(gcd(p,q)==1 for p,q in raw)
    T=[1,0,3,2,4];S=[4,2,1,0,0]
    for i,(p,q) in enumerate(raw):
        assert Fraction(B*p%q,q)==states[T[i]]
        assert Fraction(p,p+(B*q%p))==states[S[i]]
        assert gcd(B,q)==1
        assert gcd(B,p)==(3 if i==3 else 1)

@lru_cache(maxsize=None)
def ds(n):return tuple(map(int,divisors(n)))

def independent_box(bound):
    found=[];cells=0;pairs=0
    for b in range(2,bound+1):
        for d in range(2,bound+1):
            if b%3==0 or d%3==0:continue
            pairs+=1
            for j in (1,2):
                # Direct p range: -2b/3<p<-b/6 (j=1),
                # -b/3<p<b/6 (j=2). No p/b support filtering.
                for p in range(-b,b+1):
                    s=j*b-3*p
                    if p==0 or not 3*b<2*s<6*b:continue
                    for t in range(d//2+1,d):
                        cells+=1
                        F=(d*s)**2-(b*t)**2
                        G=81*(b*t)**2-(d*s)**2
                        assert F>0 and G>0
                        for Q in ds(F):
                            for D in ds(G):
                                if D<=Q or D>=3*Q:continue
                                if (3*Q-D)%s or (D-Q)%t:continue
                                a=(3*Q-D)//s;c=(D-Q)//t
                                A=a*b;C=c*d
                                if not A<C<Q<2*A or not 3*A<D<2*C:continue
                                if (D+j*A)%3:continue
                                E=(D+j*A)//3
                                if gcd(A,abs(E-Q))!=a or gcd(C,D-Q)!=c:continue
                                crt=original(A,C,D,Q,E,j)
                                if crt is None:continue
                                B,M=crt;edges(A,C,D,Q,E,B)
                                found.append(dict(A=A,C=C,D=D,Q=Q,E=E,j=j,
                                      b=b,d=d,s=s,t=t,CRT=True,base=str(B),period=str(M)))
    return {"bound":bound,"pairs_without_support_filter":pairs,
            "cells_without_support_filter":cells,"realized":found}

def verify_records(path):
    rows=[json.loads(line) for line in Path(path).read_text().splitlines() if line]
    for row in rows:
        A,C,D,Q,E,j=(row[k] for k in ['A','C','D','Q','E','j'])
        crt=original(A,C,D,Q,E,j)
        assert (crt is not None)==row['CRT']
        a=gcd(A,abs(E-Q));c=gcd(C,D-Q)
        assert A//a==row['b'] and C//c==row['d']
        assert (D-Q)//c==row['t']
        assert (3*Q-D)//a==row['s']
        if crt:
            B,M=crt;assert (B,M)==(int(row['base']),int(row['period']))
            edges(A,C,D,Q,E,B)
    return rows

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--box',type=int)
    ap.add_argument('--records',nargs='*',default=[]);ap.add_argument('--compare')
    args=ap.parse_args();out={'verified_files':{},'dynamical_edges':0}
    for p in args.records:
        rows=verify_records(p);out['verified_files'][p]=len(rows)
        out['dynamical_edges']+=10*sum(r['CRT'] for r in rows)
    if args.box:
        box=independent_box(args.box);out['independent_box']=box
        if args.compare:
            cpp=verify_records(args.compare)
            key=lambda r:tuple(r[k] for k in ['A','C','D','Q','E','j','b','d','s','t'])
            assert sorted(map(key,cpp))==sorted(map(key,box['realized']))
            out['independent_box']['matches_cpp']=True
    print(json.dumps(out,indent=2,sort_keys=True))
