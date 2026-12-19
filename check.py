"""Independent diagnostics, not a premise. Exact rational polynomial test and dense matrix test."""
from itertools import product,combinations
import sympy as sp
import numpy as np
from math import prod
x=sp.Symbol('x')
def poly(n,w):
    y=sp.Poly(x**n,x,domain=sp.QQ)
    for a in w:y-=y.diff().mul_ground(sp.Rational(a,n))
    return y
def polynomial():
    cases=0
    for n in [2,3,4,5,6,7,8,12,21,22,37]:
        for k in range(1,16):
            for w in ([1]*k,[1+(5*i*i+4*i)%9 for i in range(k)]):
                y=poly(n,w)
                left=y.diff()*sp.Poly(x,x)-y.mul_ground(n)
                right=sum(poly(n,w[:i]+w[i+1:]).diff().mul_ground(sp.Rational(a,n)) for i,a in enumerate(w))
                assert (left-right).is_zero
                cases+=1
    print('PASS commutator',cases,'exact QQ[x] identities')
def diagnostics(P,w,equality=False):
    k,n,d=P.shape[:3]
    eye=np.eye(d)
    assert np.max(abs(P@P-P))<1.e-12 and np.max(abs(P.sum(axis=1)-eye))<1.e-12
    largest=0
    for a in product(range(n),repeat=k):
        largest=max(largest,np.linalg.eigvalsh(sum(P[i,b]*w[i] for i,b in enumerate(a)))[-1])
    root=max(float(z.real) for z in np.roots(np.array(poly(n,w).all_coeffs(),float)))
    assert largest>=root-1.e-10
    if equality:assert abs(largest-root)<1.e-10
    x0=largest+.31
    F={}
    worst=0
    count=0
    for j in range(k+1):
        for J in combinations(range(k),j):
            y=poly(n,[w[i] for i in J])
            g=float(y.diff().eval(x0)/y.eval(x0)/n)
            S=np.zeros((n**j,d,d),complex)
            for row,a in enumerate(product(range(n),repeat=j)):
                for i,b in zip(J,a):S[row]+=w[i]*P[i,b]
            val=F[J]=np.trace(np.linalg.inv(x0*eye-S),axis1=1,axis2=2).mean().real/d
            count+=len(S)
            rhs=1.
            for i in J:
                c=w[i]*F[tuple(k0 for k0 in J if k0!=i)]
                assert 0<c<1
                rhs+=c/(n*(1-c))
            worst=min(worst,x0*val-rhs,val-g)
            if equality:assert abs(val-g)<1.e-9 and abs(x0*val-rhs)<1.e-9
    assert worst>=-1.e-10
    print('PASS k n d',k,n,d,'sum weights',sum(w),'partial sums',count,'max-root',round(largest-root,8),'min slack',round(worst,12))
def samples():
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    A=[]
    for i in range(3):
        for M in (X,Y):
            p=np.array([[1]])
            for j in range(3):p=np.kron(p,Z if j<i else M if i==j else np.eye(2))
            A.append(p)
    P=np.array([[(np.eye(8)+s*B)/2 for s in (-1,1)] for B in A])
    for w in ([1]*6,[1,3,1,2,1,2]):diagnostics(P,w,True)
    rng=np.random.default_rng(24523111)
    for k,n,d in [(5,4,5),(4,5,3),(6,3,8),(5,4,12),(4,7,7),(3,8,4)]:
        P=np.zeros((k,n,d,d),complex)
        for i in range(k):
            U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            for a,b in enumerate(rng.integers(n,size=d)):
                P[i,b]+=np.outer(U[:,a],U[:,a].conj())
        for w in ([1]*k,[1+(3*i)%5 for i in range(k)]):diagnostics(P,w)
if __name__=='__main__':
    polynomial()
    samples()
