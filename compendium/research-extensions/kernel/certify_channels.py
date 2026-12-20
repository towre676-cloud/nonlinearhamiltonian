"""Exact outward-rounded fixed-point interval certificate for the two-divisor model.
Python 3.10+ standard library. Every endpoint stored as an integer / S.
"""
from math import isqrt

S = 10**16
N = 24
CELLS = 1024

class Interval:
    def __init__(self, a, b=None):
        self.lo = a
        self.hi = a if b is None else b
        assert isinstance(self.lo,int) and isinstance(self.hi,int) and self.lo <= self.hi

    def __add__(self, y):
        y = box(y)
        return Interval(self.lo + y.lo, self.hi + y.hi)
    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) + (-self)

    def __mul__(self, y):
        y = box(y)
        values = [a*b for a in (self.lo,self.hi) for b in (y.lo,y.hi)]
        return Interval(min(values)//S, -((-max(values))//S))
    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        assert y.lo > 0
        values = [(S*a,b) for a in (self.lo,self.hi) for b in (y.lo,y.hi)]
        return Interval(min(a//b for a,b in values), max(-((-a)//b) for a,b in values))

def box(a):
    if isinstance(a,Interval):
        return a
    assert isinstance(a,int)
    return Interval(a*S)

def Q(x):
    return [x[1]/2, (x[0]+x[1])/2]

def B(x):
    return [x[0]+x[1]/2, (x[0]+x[1])/2]

def cell(beta):
    root = isqrt(5*S*S)
    rt5 = Interval(root,root+1)
    tau = beta*(1-beta)/((3-rt5)/4)
    assert 0 <= tau.lo and tau.hi < 3*S//2
    a0 = [box(1),-(1+rt5)/2]
    b2 = [tau*q/4 for q in Q(a0)]
    h = (beta-2)*(beta-3)
    rhs = [-(tau*q + beta*(beta-1)*h*a/12) for q,a in zip(Q(b2),a0)]
    # Solve (h I + tau B) a2 = rhs.
    d, e, f = h+tau, tau/2, h+tau/2
    det = d*f - e*e
    a2 = [(f*rhs[0]-e*rhs[1])/det, (d*rhs[1]-e*rhs[0])/det]
    b4 = [(tau*(x+y)-h*z)/4 for x,y,z in zip(B(b2),Q(a2),b2)]
    for c in a2+b2+b4:
        assert -S <= c.lo <= c.hi <= S

    # Divide the entire state by N**beta. Consecutive partial sums
    # enclose (1+1/N)**beta by the decreasing alternating binomial tail.
    val = term = box(1)
    for j in range(1,6):
        term = term*(beta+1-j)/(N*j)
        val = val+term
    ratio = Interval(val.lo, (val-term).hi)

    def lead(n):
        s = (-1)**n
        return [a+(b+s*c)/n**2+s*d/n**4 for a,b,c,d in zip(a0,a2,b2,b4)]
    x = lead(N)
    slope = [a-ratio*b for a,b in zip(x,lead(N+1))]
    x = [a+Interval(-6*S,6*S)/N**4 for a in x]
    slope = [a+Interval(-18*S,18*S)/N**5 for a in slope]
    for n in range(N,0,-1):
        p = [x[0],box(0)] if n%2 else [x[0]+x[1]]*2
        slope = [a-tau*b/n**2 for a,b in zip(slope,p)]
        x = [a+b for a,b in zip(x,slope)]
    return x[1].hi

def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    bound = max(cell(Interval(j*S,(j+1)*S)/(2*CELLS)) for j in range(CELLS))
    print("Covering [0,1/2] with",CELLS,"closed cells. N =",N)
    print("Upper bound for second coordinate at zero, divided by N**beta =",bound,"/",S)
    assert bound < 0
    print("PASS. The square-summable tail fails the required left boundary condition.")

if __name__ == '__main__':
    main()
