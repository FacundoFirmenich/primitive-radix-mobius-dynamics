"""Exact rational classification of the terminal core produced by mixed_scan.

This verifies geometry and all rational candidates of the reported core.
It does NOT independently repeat the complete interval enumeration.
"""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,hashlib
from exact_arithmetic import geometry_graph,terminal_components
from verify_mixed_v3 import rational_candidates

def verify(B,p):
    raw=Path(p).read_bytes();history=[];records=[]
    for line in raw.decode().splitlines():
        z=line.split()
        if len(z)==4:history.append(list(map(int,z)))
        else:
            assert len(z)==6
            i,l,u,g,k,j=z;records.append((int(i),Q(l),Q(u),int(g),int(k),int(j)))
    assert history and history[-1][3]==0
    assert history[-1][2]==len(records)
    records.sort();idx={r[0]:i for i,r in enumerate(records)}
    xs=[(r[1],r[2]) for r in records]
    if not records:
        return dict(B=B,history=history,status='PASS',closed_points=[],components=[],nonpermutational_components=0,
                    result_sha256=hashlib.sha256(raw).hexdigest(),scope='terminal core only; full enumeration supplied by C++')
    good,edges,digits=geometry_graph(B,xs)
    assert good==set(range(len(records)))
    choice={}
    for i,rec in enumerate(records):
        old,l,u,g,k,j=rec
        assert g in [0,1] and digits[g][i]==k
        assert edges[g][i]==[idx[j]],(B,old,edges[g][i],j)
        choice[str(i)]='T' if g==0 else 'S'
    points=rational_candidates(B,xs,good,edges,digits,choice)
    comps,closed=terminal_components(B,points)
    return dict(B=B,history=history,status='PASS',core_count=len(records),
                selected_S=sum(r[3] for r in records),rational_candidates=sorted(map(str,points)),
                closed_points=closed,components=comps,nonpermutational_components=sum(not c['permutational'] for c in comps),
                result_sha256=hashlib.sha256(raw).hexdigest(),
                scope='all rational candidates in the terminal core; full enumeration supplied by C++')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--base',type=int,required=True);ap.add_argument('--input',required=True);ap.add_argument('--output',required=True);args=ap.parse_args()
    result=verify(args.base,args.input)
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
