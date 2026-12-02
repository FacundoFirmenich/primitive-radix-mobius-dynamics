"""Self-contained public Fraction primitives for the exported certificates.

This module replaces dependencies on the prior repository's helper files.
It uses no imported private document, external service, or third-party library.
"""
from fractions import Fraction as F
from bisect import bisect_right

HALF,ONE=F(1,2),F(1)

def maps(B,x):
    p,q=x.numerator,x.denominator
    return F((B%q)*p%q,q),F(p,p+(B%p)*(q-p)%p)

def T(x,B):return maps(B,x)[0]
def S(x,B):return maps(B,x)[1]

def member(intervals,starts,x):
    i=bisect_right(starts,x)-1
    return i>=0 and intervals[i][0]<x<intervals[i][1]

def map_interval(B,I,letter):
    l,u=I
    sample=(l+u)/2
    if letter=='T':
        k=(B*sample).__floor__()
        a,b=B*l-k,B*u-k
    else:
        k=(B*(1/sample-1)).__floor__()
        c=B-1+k
        assert B-c*l>0 and B-c*u>0
        a,b=l/(B-c*l),u/(B-c*u)
    assert HALF<=a<b<=ONE
    return a,b,k

def preimages_in_domain(B,targets,letter,domain):
    """Direct inverse branches intersected with an ordered open domain."""
    ends=[u for l,u in domain]
    fragments=[]
    for k in range(B):
        for l,u in targets:
            if letter=='T':a,b=(l+k)/B,(u+k)/B
            else:
                c=B-1+k
                a,b=B*l/(1+c*l),B*u/(1+c*u)
            a,b=max(a,HALF),min(b,ONE)
            if a>=b:continue
            j=bisect_right(ends,a)
            while j<len(domain) and domain[j][0]<b:
                low,high=max(a,domain[j][0]),min(b,domain[j][1])
                if low<high:fragments.append((low,high))
                j+=1
    merged=[]
    for a,b in sorted(fragments):
        if merged and a<merged[-1][1]:
            merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
        else:merged.append((a,b))
    return merged

def geometry_graph(B,intervals):
    """Exact branch incidence, followed by synchronous graph pruning."""
    ends=[u for l,u in intervals]
    successors=[[],[]];digits=[[],[]]
    for g,letter in enumerate(('T','S')):
        for cell in intervals:
            l,u,k=map_interval(B,cell,letter)
            j=bisect_right(ends,l)
            row=[]
            while j<len(intervals) and intervals[j][0]<u:
                assert l<intervals[j][1]
                row.append(j);j+=1
            successors[g].append(row);digits[g].append(k)
    live=set(range(len(intervals)))
    while True:
        keep={i for i in live
              if any(j in live for j in successors[0][i])
              and any(j in live for j in successors[1][i])}
        if keep==live:break
        live=keep
    trimmed=[[[j for j in row if j in live] for row in rows] for rows in successors]
    return live,trimmed,digits

def terminal_components(B,points):
    """Largest common closed subset and its terminal SCCs, exactly in Q."""
    vertices=set(points)
    while True:
        keep={x for x in vertices if all(y in vertices for y in maps(B,x))}
        if keep==vertices:break
        vertices=keep
    adjacency={x:maps(B,x) for x in vertices}
    reverse={x:[] for x in vertices}
    for x,images in adjacency.items():
        for y in images:reverse[y].append(x)
    visited=set();finish=[]
    for source in sorted(vertices):
        if source in visited:continue
        stack=[(source,0)];visited.add(source)
        while stack:
            x,k=stack[-1]
            if k==2:
                finish.append(x);stack.pop();continue
            stack[-1]=(x,k+1)
            y=adjacency[x][k]
            if y not in visited:visited.add(y);stack.append((y,0))
    assigned=set();answer=[]
    for source in reversed(finish):
        if source in assigned:continue
        block={source};assigned.add(source);pending=[source]
        while pending:
            for y in reverse[pending.pop()]:
                if y not in assigned:assigned.add(y);block.add(y);pending.append(y)
        if not all(y in block for x in block for y in adjacency[x]):continue
        permutation=all(len({adjacency[x][g] for x in block})==len(block) for g in (0,1))
        answer.append(dict(states=sorted(map(str,block)),size=len(block),permutational=permutation))
    return sorted(answer,key=lambda item:item['states']),sorted(map(str,vertices))

def components(B,points):
    return terminal_components(B,points.values())
