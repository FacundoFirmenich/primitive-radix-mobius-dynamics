"""Exact coefficient matrix for powers of the four specified conic ideals."""
import sympy as sp
from collections import defaultdict

r=sp.symbols('r')
A,C,D,Q=sp.symbols('A C D Q')
xs=(A,C,D,Q)

def exponents(total,length=4):
    if length==1:
        yield (total,)
    else:
        for i in range(total+1):
            for tail in exponents(total-i,length-1):yield (i,)+tail

def matrix_general(multiplicities,total,value):
    assert len(multiplicities)==4 and min(multiplicities)>=0 and total>=0
    monomials=list(exponents(total))
    rules=[(0,2,3,value**2),(1,2,3,sp.Integer(1)),
           (2,1,0,value**2),(3,1,0,sp.Integer(1))]
    sparse=defaultdict(dict)
    for column,exponent in enumerate(monomials):
        for xi,y,z,weight in rules:
            n=multiplicities[xi]
            k=exponent[xi]
            if k>=n:continue
            m=n-k
            # Remainder of y^b modulo (y²-weight*z²)^m.
            yy,zz=sp.symbols('yy zz')
            rem=sp.rem(yy**exponent[y],(yy**2-weight*zz**2)**m,yy)
            for (py,pz),coef in sp.Poly(rem,yy,zz).terms():
                if coef==0:continue
                out=list(exponent);out[y]=py;out[z]+=pz
                row=(xi,k,tuple(out))
                sparse[row][column]=sparse[row].get(column,0)+coef
    keys=sorted(sparse)
    M=sp.zeros(len(keys),len(monomials))
    for i,key in enumerate(keys):
        for j,c in sparse[key].items():M[i,j]=c
    return monomials,keys,M

def matrix(n,value):
    return matrix_general((n,n,n,n),4*n,value)

if __name__=='__main__':
    import time
    for n in (1,2):
        for value in (1,2,3):
            tick=time.monotonic();mons,keys,M=matrix(n,sp.Integer(value));null=M.nullspace()
            print({'n':n,'r':value,'shape':M.shape,'rank':len(mons)-len(null),'nullity':len(null),'seconds':time.monotonic()-tick},flush=True)
            for vec in null:
                F=sp.expand(sum(v*sp.prod(x**e for x,e in zip(xs,exp)) for exp,v in zip(mons,vec)))
                print(F,flush=True)
