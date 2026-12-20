"""Finite diagnostics for Arithmetic_kernel.md, independent of the exact
interval proof in certify_channels.py. Requires Python 3.10+, NumPy and SciPy.
All floating-point results are diagnostics only, never proof by extrapolation.
"""
from math import gcd, log, exp, sqrt
from itertools import product
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.special import roots_legendre


def phi(n):
    values=np.arange(n+1)
    for p in range(2,n+1):
        if values[p]==p:
            values[p::p]-=values[p::p]//p
    return values


def top(A):
    n=len(A)
    eig,vec=eigh(A,subset_by_index=[n-1,n-1])
    return eig[0],abs(vec[:,0])


def sections():
    n=256
    a=np.arange(1,n+1)
    g=np.gcd.outer(a,a)
    d=g/np.sqrt(np.multiply.outer(a,a))
    f=phi(n)
    r=f[g]*(g>1)/np.maximum.outer(a,a)
    expected=np.where(g>1,f[g]/g,0)*d*np.exp(-.5*abs(np.subtract.outer(np.log(a),np.log(a))))
    assert np.max(abs(r-expected))<1e-14
    # Kernel on even indices is the compression used in the lower bound.
    k=n//2
    h=g[:k,:k]
    assert np.allclose(r[1::2,1::2],f[2*h]/(2*h)*d[:k,:k]*
                       np.exp(-.5*abs(np.subtract.outer(np.log(a[:k]),np.log(a[:k])))))
    for m in [32,64,128,256]:
        lr=top(r[:m,:m])[0]
        ld=top(d[:m,:m])[0]
        ray=r[:m,:m].sum()/m
        assert ray<=lr<=ld
        print(f"N={m:3d}  constant Rayleigh={ray:.8f}  lambda_R={lr:.8f}  lambda_D={ld:.8f}")


def pressure():
    primes=[2,3,5,7]
    exps=[3,3,2,2]
    ints=np.array([np.prod([p**j for p,j in zip(primes,js)],dtype=int)
                   for js in product(*(range(n+1) for n in exps))])
    base=np.gcd.outer(ints,ints)/np.sqrt(np.multiply.outer(ints.astype(float),ints.astype(float)))
    for t in [.02,.11,.3,.79]:
        T=np.ones((1,1));v=np.ones(1);lnorm=0.;mean=0.;var=0.
        for p,m in zip(primes,exps):
            idx=np.arange(m+1);rho=1/sqrt(p);h=t*log(p)
            a=np.exp(-.5*log(p)*(abs(np.subtract.outer(idx,idx))+t*np.add.outer(idx,idx)))
            lam,u=top(a)
            assert lam-1<=rho**2/(np.expm1(h)*(1-rho**2*exp(-h)))+1e-13
            assert np.linalg.norm(idx*u)<=2*rho/(1-rho)/(2*np.sinh(h/2))+1e-13
            ell=idx*log(p);prob=u*u;mu=ell@prob
            mean+=mu;var+=((ell-mu)**2)@prob
            lnorm+=log(lam)
            T=np.kron(T,a);v=np.kron(v,u)
        damp=ints**(-t/2)
        assert np.max(abs(T-base*np.outer(damp,damp)))<5e-15
        assert np.linalg.norm(T@v-exp(lnorm)*v)<2e-13
        ell=np.log(ints)
        assert abs(ell@(v*v)-mean)<1e-12
        assert abs(((ell-mean)**2)@(v*v)-var)<1e-12
        for j in range(int(ell.max())+1):
            xx=v*(np.floor(ell)==j)
            assert xx@T@xx+1e-13>=exp(lnorm)*(xx@xx)**2
    print("PASS. Damped multiplicative tensor, moment identities and localized projections.")


def F(u,m):
    """Top of a finite Jacobi truncation. Only used in a numerical diagnostic."""
    return eigh_tridiagonal(-u*np.arange(m),np.ones(m-1),eigvals_only=True,
                            select='i',select_range=(m-1,m-1))[0]


def constants(m):
    # Gauss-Legendre integration on (0,1), with substitution u=1/v above 1.
    nodes,weights=roots_legendre(100)
    integral=log_moment=0.
    for v,w in zip((nodes+1)/2,weights/2):
        a=F(v,m)
        b=F(1/v,m)
        for u,y in [(v,a),(1/v,b)]:
            assert 2/(sqrt(u*u+4)+u)-1e-8<=y<=min(2,1/u)+1e-8
        c=(b-v)/v**2
        integral+=w*(a+c)
        log_moment+=w*log(v)*(a-c)
    C=2*integral
    D=-2*C-8*log_moment
    assert 1<C<2+2*log(2)
    print(f"Jacobi approximation m={m:3d}, C approximately {C:.5f}, D approximately {D:.4f}")
    return C,D


def transfer():
    # Construct f=(z-K)x on the infinite half-line with compact support by
    # forcing both terminal prefix sums of x to vanish.
    n=90;z=1.1+0.65j
    a=np.arange(1,n+1)
    v=np.column_stack((np.ones(n),a%2==0)).astype(float)
    x=((a*37)%19-9).astype(complex)
    x[-2]=-x[:-2:2].sum();x[-1]=-x[1:-2:2].sum()
    assert not (v.T@x).any()
    H=1/np.maximum.outer(a,a)
    y=H@(v*x[:,None]);b=(v*x[:,None]).cumsum(axis=0)/a[:,None]
    f=z*x-(H*(v@v.T))@x
    assert np.max(abs(z*x-(y*v).sum(axis=1)-f))<1e-12
    for k in range(1,n):
        assert np.linalg.norm(y[k]-y[k-1]+b[k-1]/(k+1))<1e-12
        assert np.linalg.norm((k+1)*b[k]-k*b[k-1]-v[k]*(v[k]@y[k]+f[k])/z)<1e-12
    u=np.vstack((np.zeros((1,2)),y*a[:,None],np.zeros((1,2))))
    residual=2*u[1:-1]-u[:-2]-u[2:]
    forcing=v*(x/a)[:,None]
    assert np.max(abs(residual-forcing))<2e-12
    B=v.T@v/n
    assert np.allclose(np.linalg.eigvalsh(4*B),[3-sqrt(5),3+sqrt(5)])
    print("PASS. Prefix states, transfer recurrence, second differences and thresholds.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    sections()
    pressure()
    c,d=constants(80)
    c1,d1=constants(160)
    assert abs(c1-c)<.001 and abs(d1-d)<.05
    transfer()
    print("PASS. All floating-point diagnostics.")
