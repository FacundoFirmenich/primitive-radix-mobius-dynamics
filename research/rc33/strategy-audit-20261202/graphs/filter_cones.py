"""Exact multiplicative high-cone audit after the complete graph census."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from collections import Counter, defaultdict
import json

HERE=Path(__file__).resolve().parent
def decode(n):
    a=[]
    for i in range(5): a.append(n%5);n//=5
    return a

def fibres(f,defects):
    adj=[[] for _ in range(5)]
    for i,j in enumerate(f):
        adj[i].append((j,Q(1,defects[i])))
        adj[j].append((i,Q(defects[i])))
    r=[None]*5; w=[None]*5
    for v in range(5):
        if r[v] is not None: continue
        r[v]=v;w[v]=Q(1);todo=[v]
        while todo:
            i=todo.pop()
            for j,c in adj[i]:
                if r[j] is None: r[j]=v;w[j]=w[i]*c;todo.append(j)
                elif r[j]!=v or w[j]!=w[i]*c: return None
    return r,w

def cone(p,q):
    roots=sorted({('p',r) for r in p[0]}|{('q',r) for r in q[0]})
    n=len(roots);index={r:i for i,r in enumerate(roots)}
    weights=[[Q(0) for _ in roots] for _ in roots]
    for i in range(5):
        pi=index['p',p[0][i]];qi=index['q',q[0][i]]
        weights[pi][qi]=max(weights[pi][qi],p[1][i]/q[1][i])
        weights[qi][pi]=max(weights[qi][pi],q[1][i]/(2*p[1][i]))
    for k in range(n):
        for i in range(n):
            for j in range(n):
                weights[i][j]=max(weights[i][j],weights[i][k]*weights[k][j])
        if any(weights[i][i]>=1 for i in range(n)): return False
    return True

def collision(p,q):
    for i in range(5):
        for j in range(i):
            if p[0][i]==p[0][j] and q[0][i]==q[0][j] and p[1][i]*q[1][j]==p[1][j]*q[1][i]: return True
    return False

def content_consistent(fib,ds):
    for i in range(5):
        for j in range(i):
            if fib[0][i]==fib[0][j] and fib[1][i]==fib[1][j] and ds[i]!=ds[j]:return False
    return True

counts=Counter(); survivors=[]
for line in (HERE/'canonical_cycle_injective.txt').read_text().splitlines():
    ai,bi,mask=map(int,line.split());t,s=decode(ai),decode(bi)
    strict=[e for e in range(10) if mask>>e&1];k=len(strict)
    for labels in product([2,3],repeat=k):
        defects=[[1]*5,[1]*5]
        for e,r in zip(strict,labels):defects[e%2][e//2]=r
        q=fibres(t,defects[0]);p=fibres(s,defects[1])
        if p is None or q is None: status='fibre_inconsistent'
        elif not content_consistent(p,defects[1]) or not content_consistent(q,defects[0]):status='content_inconsistent'
        elif not cone(p,q): status='high_cone_empty'
        elif collision(p,q): status='state_collision'
        else: status='survives'
        counts[k,status]+=1
        if status=='survives': survivors.append(dict(t=t,s=s,strict=[dict(letter='TS'[e%2],source=e//2,factor=r) for e,r in zip(strict,labels)],p_roots=p[0],p_weights=list(map(str,p[1])),q_roots=q[0],q_weights=list(map(str,q[1]))))
print(dict(sorted(counts.items())))
(HERE/'high_cone_counts.json').write_text(json.dumps({f'{k}_{status}':value for (k,status),value in sorted(counts.items())},indent=2)+'\n')
(HERE/'high_cone_survivors.json').write_text(json.dumps(survivors,indent=2)+'\n')
