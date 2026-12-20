"""Exact modular Krylov certificate for labels 1,...,N.
Python 3.10+, NumPy. No floating-point linear algebra is used.
"""
from math import isqrt
import numpy as np
LIMIT = 320
PRIMES = (1000003,)

def setup(n):
    phi=np.arange(n+1,dtype=np.int64)
    for p in range(2,n+1):
        if phi[p]==p:
            phi[p::p]-=phi[p::p]//p
    primes=(phi==np.arange(n+1)-1)
    phi[1]=0
    return phi,primes


def laplacian(vertices,phi,p):
    inv=np.array([0]+[pow(j,-1,p) for j in range(1,LIMIT+1)],dtype=np.int64)
    g=np.gcd.outer(vertices,vertices)
    R=phi[g]*inv[np.maximum.outer(vertices,vertices)]%p
    return (np.diag(R.sum(axis=1))-R)%p


def cyclic(L,i,p):
    # Orthogonal Krylov basis without normalization by square roots.
    x=np.zeros(len(L),dtype=np.int64)
    x[i]=1
    v=np.zeros_like(x);old=1
    for j in range(len(L)):
        xx=int(x@x)%p
        if xx==0:
            return False
        if j+1==len(L):
            return True
        y=(L@x)%p
        a=(int(x@y)%p)*pow(xx,-1,p)%p
        b=xx*pow(old,-1,p)%p
        v,x,old=x,(y-a*x-b*v)%p,xx


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    phi,prime=setup(LIMIT)
    assert 4*LIMIT*max(PRIMES)**2<2**63-1
    for p in PRIMES:
        assert LIMIT<p and all(p%j for j in range(2,isqrt(p)+1))
    counts=dict.fromkeys(PRIMES,0)
    failed=[]
    for n in range(4,LIMIT+1):
        core=np.array([k for k in range(2,n+1) if k<=n//2 or not prime[k]],dtype=np.int64)
        assert core[0]==2
        for p in PRIMES:
            if cyclic(laplacian(core,phi,p),0,p):
                counts[p]+=1
                break
        else:
            failed.append(n)
    print("Prime witnesses by count",counts)
    print("Uncertified",failed)
    assert not failed and sum(counts.values())==LIMIT-3

if __name__=="__main__":
    main()
