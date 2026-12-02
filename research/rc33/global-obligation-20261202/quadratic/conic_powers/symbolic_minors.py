import json
from pathlib import Path
import time
import sympy as sp
from conic_ideal_matrix import matrix, r

def parity(e):return tuple(x%2 for x in e)

def main():
    result=[]
    for n in (1,2):
        mons,keys,M=matrix(n,r);N=M.subs(r,2)
        blocks=[]
        for par in sorted({parity(e) for e in mons}):
            cols=[i for i,e in enumerate(mons) if parity(e)==par and e!=(n,n,n,n)]
            if not cols:continue
            numeric=N[:,cols]
            rows=list(numeric.T.rref()[1])
            assert len(rows)==len(cols)
            tick=time.monotonic()
            det=sp.factor(M.extract(rows,cols).det(method='domain-ge'))
            factors=sp.factor_list(det,r)
            print({'n':n,'parity':par,'size':len(cols),'det':str(det),'seconds':time.monotonic()-tick},flush=True)
            blocks.append({'parity':list(par),'rows':rows,'columns':cols,
                           'determinant':str(det),'coefficient':int(factors[0]),
                           'factors':[[str(f),int(e)] for f,e in factors[1]]})
        result.append({'n':n,'shape':list(M.shape),'columns_monomials':[list(e) for e in mons],
                       'rows':[list(k[:2])+[list(k[2])] for k in keys],
                       'kernel_monomial':[n,n,n,n],'blocks':blocks})
    Path('SYMBOLIC_MINORS.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':main()
