#!/usr/bin/env python3
"""Verify all symbolic minors and declared weighted boundary controls."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sympy as sp
from conic_ideal_matrix import matrix, matrix_general, r

ROOT=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path);args=ap.parse_args()
    certified=json.loads((ROOT/'SYMBOLIC_MINORS.json').read_text())
    cases=[]
    for data in certified:
        n=data['n'];mons,keys,M=matrix(n,r)
        assert [list(e) for e in mons]==data['columns_monomials']
        assert [list(k[:2])+[list(k[2])] for k in keys]==data['rows']
        assert list(M.shape)==data['shape']
        kernel_index=mons.index((n,n,n,n))
        assert M[:,kernel_index]==sp.zeros(M.rows,1)
        covered=[]
        factor_records=[]
        for block in data['blocks']:
            rows,cols=block['rows'],block['columns']
            det=sp.factor(M.extract(rows,cols).det(method='domain-ge'))
            assert sp.expand(det-sp.sympify(block['determinant']))==0
            coefficient,factors=sp.factor_list(det,r)
            assert coefficient==block['coefficient']
            assert [[str(f),int(e)] for f,e in factors]==block['factors']
            assert coefficient!=0
            # Every factor is a nonzero polynomial positive or negative on r>=2.
            for f,mul in factors:
                assert f.subs(r,2)!=0
                assert sp.Poly(f,r).count_roots(2,sp.oo)==0
            covered.extend(cols)
            factor_records.append({'parity':block['parity'],'size':len(cols),'determinant':str(det)})
        assert len(covered)==len(set(covered))==M.cols-1
        assert set(covered)==set(range(M.cols))-{kernel_index}
        cases.append({'uniform_multiplicity':n,'degree':4*n,'matrix_shape':list(M.shape),
                      'rank_for_all_r_at_least_2':M.cols-1,'kernel_dimension':1,
                      'kernel_monomial_exponents':[n]*4,'minors':factor_records})
    weighted=[]
    domains=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
             (1,1,0,0),(0,0,1,1),(2,0,1,0),(0,2,0,1),(2,1,1,0),(1,2,0,1),
             (2,2,1,1),(1,1,2,2)]
    for m in domains:
        total=sum(m)
        mons,keys,M=matrix_general(m,total,sp.Integer(2))
        kernel=M.nullspace()
        assert len(kernel)==1
        expected=sp.zeros(len(mons),1);expected[mons.index(m),0]=1
        assert kernel[0]==expected
        below=None
        if total:
            lowmons,_,low=matrix_general(m,total-1,sp.Integer(2))
            below=low.rank()
            assert below==len(lowmons)
        weighted.append({'multiplicities':list(m),'r':2,'critical_degree':total,
                         'critical_dimension':1,'degree_below_dimension':0 if total else None})
    unit_weight=[]
    for n,expected_dimension in [(1,4),(2,9)]:
        mons,_,M=matrix(n,sp.Integer(1))
        kernel=M.nullspace()
        assert len(kernel)==expected_dimension
        unit_weight.append({'r':1,'multiplicity':n,'degree':4*n,'dimension':len(kernel),
                            'within_theorem_hypotheses':False})
    # Verify the four-corner elimination symbolically for generic constants
    # u=(-r²)^a,v=(-r²)^b,alpha=(-1)^a,beta=(-1)^b.
    u,v,alpha,beta,cA=sp.symbols('u v alpha beta c_A')
    cD=u*cA;cQ=cA;cC=beta*cQ
    corner_residual=sp.expand(alpha*cC-v*cD)
    assert sp.expand(corner_residual-(alpha*beta-u*v)*cA)==0
    result={'status':'PASS','arithmetic':'Exact rational and polynomial coefficient matrices; no floating linear algebra',
            'sympy_version':sp.__version__,'uniform_symbolic_cases':cases,
            'nonvanishing_domain':'Every listed minor factor has no real root on [2,infinity), checked exactly by real-root counting.',
            'weighted_finite_controls':weighted,'unit_weight_boundary_controls':unit_weight,
            'generic_corner_residual':str(corner_residual),
            'universal_theorem':'For every nonnegative four-entry multiplicity vector m and r>=2, the degree sum(m) intersection is spanned by the corresponding coordinate monomial; lower degrees are zero.',
            'scope':'The all-multiplicity conclusion is proved by the written induction, not inferred from the finite controls.',
            'core_search_executed':False,'global_uniqueness_claimed':False}
    text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(text)
    else:print(text,end='')

if __name__=='__main__':main()
