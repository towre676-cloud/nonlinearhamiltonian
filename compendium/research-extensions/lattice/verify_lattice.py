"""Rational-interval checks for Lattice.md. Python 3.10+ standard library.
Run without -O. Floats appear only in the final human-readable summary.
"""
from fractions import Fraction as F
from math import comb
from itertools import product

if not __debug__:
    raise SystemExit("Run without -O")


class I:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(hi) if hi is not None else self.lo
        assert self.lo <= self.hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        b = iv(other)
        return I(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, other):
        b = iv(other)
        v = [x*y for x,y in product((self.lo,self.hi), (b.lo,b.hi))]
        return I(min(v), max(v))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = iv(other)
        assert b.lo*b.hi > 0
        return self * I(1/b.hi, 1/b.lo)

    def __rtruediv__(self, other):
        return iv(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        z = I(1)
        for _ in range(n):
            z *= self
        return z


def iv(x):
    return x if isinstance(x,I) else I(x)


def enclosed(x, low, high):
    assert F(low) < x.lo <= x.hi < F(high), (float(x.lo),float(x.hi))


def add(*P):
    return [sum((p[i] for p in P if len(p)>i), I(0)) for i in range(max(map(len,P)))]


def scale(p,c):
    return [x*c for x in p]


def mult(p,q):
    return add(*([[I(0)]*j+scale(p,x) for j,x in enumerate(q)]))


def deriv(p):
    return [p[i]*i for i in range(1,len(p))]


def val(p,x):
    z = I(0)
    for v in reversed(p):
        z = z*x+v
    return z


def remove_root(p,root):
    # Synthetic division. Exact divisibility follows from the contact identities.
    q = [I(0)]*(len(p)-1)
    for i in reversed(range(len(q))):
        q[i] = p[i+1] + (q[i+1]*root if i+1<len(q) else 0)
    r = p[0]+q[0]*root
    assert r.lo <= 0 <= r.hi
    return q


def positive(p, left, right):
    # Substitute t = left + (right-left)x, then change to Bernstein basis.
    l,r = F(left),F(right)
    n = len(p)-1
    q = [sum(p[i]*comb(i,j)*l**(i-j)*(r-l)**j for i in range(j,n+1)) for j in range(n+1)]
    for k in range(n+1):
        B = sum(q[j]*F(comb(k,j),comb(n,j)) for j in range(k+1))
        assert B.lo > 0, (left, right, k, float(B.lo))


P = lambda x: 16*x**3+195*x**2+48*x-16
assert all(P(i)%7 for i in range(7))
assert P(-20)<0<P(-2) and P(-1)>0>P(0)
a = I('0.18781789828710027575864004421129','0.18781789828710027575864004421130')
assert P(a.lo)<0<P(a.hi)
b = (2+a)/3
s = I('1.7320508075688772935274463415','1.7320508075688772935274463416')
assert s.lo**2 < 3 < s.hi**2
f = [I(4),-4*(1+2/a),4*(2/a+1/a**2),-4/a**2]
g = [I(0),I(0),6/b**2,-4/b**3]
enclosed(val(g,1),'0.96','0.98')
N = add([6],scale(f,-1),scale(g,2))
L = [I(0),I(0),-2*b,I(2)]
J = add(mult(deriv(N),L),scale(mult(N,deriv(L)),-1))
tau = I('0.86759293497105547975453','0.86759293497105547975454')
assert val(J,tau.lo).hi < 0 < val(J,tau.hi).lo
lam = val(N,tau)/val(L,tau)
enclosed(lam,'12.36998624597','12.36998624599')
h = add(g,scale(L,-lam/2))
Dneg = add(N,scale(L,-lam))
assert val(Dneg,0).lo>0 and val(Dneg,1).lo>0
assert val(remove_root(remove_root(Dneg,tau),tau),1).lo>0
positive(add(f,[-2]),0,'.03')
positive(add([I('4.01')],scale(f,-1)),0,'.03')
positive(add([I('.02')],scale(h,-1)),0,'.03')
positive(h[2:],0,'.84')
positive(add([3],scale(f,-1),scale(h,-3)),'.03','.24')
positive(add(f,[-3],scale(h,-5)),'.84',1)
positive(scale(h,-1),'.90',1)
w = add(f,[-3],scale(h,-1))
E = add(scale(mult(h,add([3],scale(h,-1))),8),scale(mult(w,w),-1))
Ered = remove_root(remove_root(E,b),b)
positive(Ered,'.24','.84')
ma = 4*b/(3*a*(b-a)*(1-a))
mb = 8*a/(3*b*(b-a)*(1-b))
mc = 4*a*b/(3*(1-a)*(1-b))
A,B,G = 8*b*(1-a)/a**2,48/b,12*s*b**2
X,Y,Z = (3*A+B+s*G*lam)/4,(A+3*B-s*G*lam)/4,((A-B)*s-G*lam)/4
enclosed(X,176,177)
enclosed(Y,23,24)
enclosed(Z,-5,-4)
enclosed(mb*G/8,'6.47','6.48')
enclosed(32*b/3,'7.77','7.79')
U = ma-mb/2+mc
V = ma/a+mb/b+mc
K = (-f[1]*5*U/3-4*f[2]+32*h[2]/3-4*V)/8
c = -f[1]/6
enclosed(c,'7.7657415977','7.7657415978')
enclosed(K,'13.7109375761','13.7109375762')
print("Polynomial and interval checks passed.")
for name in "a b tau lam ma mb mc c K".split():
    print(name,format(float(globals()[name].lo),'.13g'))


def witness():
    # Independent finite test on seven full square-symmetry orbits.
    R = 10**6
    points = [(1,0),(1,1),(433380,0),(739564,426987),(739564,426988),
              (R,0),(658632,658632)]
    def col(x,y):
        z = x*x+y*y
        assert 0 < z <= R*R
        h4 = z*z-8*x*x*y*y
        h8 = 2*h4*h4-z**4
        return z,h4,z*h4,z*z*h4,h8,z**3*h4,z*h8

    columns = [col(*z) for z in points]
    target = [2,0,0,0,0,0,0]
    matrix = [list(map(F,row)) for row in zip(*columns,target)]
    for i in range(7):
        j = next(j for j in range(i,7) if matrix[j][i])
        matrix[i],matrix[j] = matrix[j],matrix[i]
        matrix[i] = [v/matrix[i][i] for v in matrix[i]]
        for j in range(7):
            if j != i:
                matrix[j] = [v-matrix[j][i]*w for v,w in zip(matrix[j],matrix[i])]
    weights = [row[-1] for row in matrix]
    assert min(weights)>0
    assert [sum(w*v for v,w in zip(row,weights)) for row in zip(*columns)] == target
    cost = F(3,8)*sum(w*row[0]**2 for w,row in zip(weights,columns))
    actual = (cost-1)*R**4-c*R**2

    # Bracket a square root by bisection at rational endpoints.
    def root(x):
        L,H = F(0),F(1)
        for _ in range(90):
            m = (L+H)/2
            if m*m <= x.lo: L=m
            elif m*m >= x.hi: H=m
            else: break
        assert L*L <= x.lo and H*H >= x.hi
        return I(L,H)
    da = 433380-R*root(a)
    enclosed(da,'-.5','.5')
    x,y = 739564-s*R*root(b)/2,426987-R*root(b)/2
    # Line s(v)=0 hits the vertical edge at fraction q of its length.
    q = x/s-y
    enclosed(q,0,1)
    def form(i,j):
        xx,yy = x+i,y+j
        return X*xx**2+2*Z*xx*yy+Y*yy**2
    bottom,top = form(0,0),form(0,1)
    assert (s*(bottom-form(-1,0))+top-bottom).hi<0
    assert (s*(form(1,1)-top)+top-bottom).lo>0
    mean = (1-q)*bottom+q*top
    predicted = K+(16*ma*(1-a)/a*da**2+mb*mean)/8
    print("R =",R,"feasible",float(actual.lo),float(actual.hi),
          "predicted",float(predicted.lo),float(predicted.hi))
    enclosed(actual,'40.6840646581','40.6840646582')
    enclosed(predicted,'40.6840779407','40.6840779408')
    enclosed(actual-predicted,'-.00002','.00002')


witness()
print("Finite witness passed.")
