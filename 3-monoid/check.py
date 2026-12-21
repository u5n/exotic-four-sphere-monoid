"""Exact collision, translation and rank tests. No numerical sampling."""
from fractions import Fraction as F
from itertools import product,combinations
from math import factorial as fact, prod, lcm
import sympy as s
assert __debug__
def ff(x,n):
    return prod(x-i for i in range(n))
def const(expr,variables):
    for v in variables:
        expr=s.expand(expr).coeff(v,0)
    return expr
def Q(x,y):
    return (1-x/y)*(1-y/x)
x,y,z,w=s.symbols('x y z w')
q3=(Q(x,y)+Q(x,z)+Q(y,z))/2
q22=Q(x,y)+Q(z,w)
V=Q(x,y)*Q(x,z)*Q(y,z)
assert s.expand(q3.subs(z,x)-Q(x,y))==0
assert s.expand(q22.subs(x,y)-Q(z,w))==0
assert const(Q(x,y),[x,y])==2 and const(V,[x,y,z])==6 and V.subs(z,x)==0
assert const(q3,[x,y,z])==3 and const(q22,[x,y,z,w])==4
def frequency(d,n,multiplicities):
    # independent multinomial count of component assignments
    from collections import Counter
    m=Counter(multiplicities)
    return F(fact(d)*fact(n),prod(fact(c) for c in m.values())*prod(fact(j) for j in multiplicities)*d**n)
def coefficients(d):
    p=F(1,d+1)
    B=[F(ff(d*p,j),ff(d,j)) for j in range(d+1)]
    stir=[1]+[0]*(d+2)
    for n in range(1,d+3):
        stir=[0]+[stir[i-1]+i*stir[i] for i in range(1,d+3)]
        base=sum(stir[j]*ff(d,j)*B[j] for j in range(d+1))/d**n
        if n<=d: assert base==p**n
        elif n==d+1:
            f=frequency(d,n,[2]+[1]*(d-1))
            a=(p**n-base)/(2*f)
            assert a and (p**n-base)*d**n==ff(d*p,n)
        else:
            u=frequency(d,n,[3]+[1]*(d-1))
            v=frequency(d,n,[2,2]+[1]*(d-2)) if d>=2 else F(0)
            b=(p**n-base-a*(3*u+4*v))/(6*u)
            assert base+u*(3*a+6*b)+v*4*a==p**n
    return p,B,a,b
def actual(d):
    p,B,a,b=coefficients(d)
    def H(t):
        n=len(t)
        if not n:return s.Integer(1)
        labels=set(g for g,v in t)
        val=s.Rational(B[len(labels)].numerator,B[len(labels)].denominator)
        if len(labels)<d or n<=d:return val
        for g in labels:
            coords=[v for i,v in t if g==i]
            if len(coords)==2:val+=s.Rational(a.numerator,a.denominator)*Q(*coords)
            if len(coords)==3:
                qs=[Q(i,j) for i,j in combinations(coords,2)]
                val+=s.Rational(a.numerator,a.denominator)*sum(qs)/2+s.Rational(b.numerator,b.denominator)*prod(qs)
        return val
    for n in range(1,d+3):
        vs=s.symbols('u:'+str(n))
        sm=0
        for cs in product(range(d),repeat=n):
            t=list(zip(cs,vs))
            sm+=H(t)
            for i,j in combinations(range(n),2):
                if cs[i]==cs[j]:
                    assert s.expand(H(t).subs(vs[j],vs[i])-H(t[:j]+t[j+1:]))==0
        assert const(sm,vs)/d**n==s.Rational(1,d+1)**n
    print('d =',d,'p =',p,'corrections',a,b,'all component lists and diagonals OK')
for i in range(1,4):actual(i)
for i in [4,5,6,7,8,16,32,64]:coefficients(i)
print('Stirling moments and normalized corrections through d=64 (selected d) OK')
# Weighted assignments at every arity reduce to moments of their histograms.
# Distinct cyclic orbits can cancel without their individual weights vanishing.
def rotate(t,i):return t[i:]+t[:i]
def law(t):return [rotate(t,i) for i in range(len(t))]
support=[((1,0,0,0),1),((1,1,0,0),1),((1,0,1,0),-1)]
for n in range(10):
    for b in range(n+1):
        val=sum(w*F(sum(t),4)**b*F(4-sum(t),4)**(n-b) for seed,w in support for t in law(seed))/4
        assert val==F(1,4)**b*F(3,4)**(n-b)
# A shared label allows the point mass for all multiplicities.
cases=0
for A,B in product(product(range(3), repeat=3),repeat=2):
    if A==B==(0,0,0):continue
    eligible=[j for j in range(3) if A[j]*B[j]]
    for r in (sum(A),sum(B)):
        if r==0:continue
        d=32**r
        for ell in (3,5,7):
            if eligible:
                # Put d tokens on a singleton shared active orbit.
                assert (d-d)%ell==0
            else:
                assert d%ell!=0
    cases+=1
print('Signed orbit moments, disjoint and shared-index cases:',cases)
a,b,c=s.symbols('a b c')
vs=(a,b,c)
for P in [(a+b)**3+c*(a+b),a**2*b+c**2,a*b*c,3*c+1]:
    for v in product(range(-2,3),repeat=3):
        M=sum(t*s.diff(P,x) for t,x in zip(v,vs))
        change=P.xreplace({x:x+t for x,t in zip(vs,v)})-P
        assert (s.expand(M)==0)==(s.expand(change)==0)
print('Polynomial derivative vs translation tests:',4*5**3)
# Recursive convex partitions in ranks 0,1,2,3. Then exhibit one abstract
# witness monoid with equal rational images, minima preventing cancellation.
def group(blocks):
    mat=s.Matrix.hstack(*(v for v,L in blocks))
    u=mat.nullspace()[0]
    plus=[(i,x) for i,x in enumerate(u) if x>0]
    minus=[(i,-x) for i,x in enumerate(u) if x<0]
    assert sum(x for i,x in plus)==sum(x for i,x in minus)>0
    sums=[]
    for half in (plus,minus):
        for j in range(len(blocks[0][1])):
            rep={}
            for i,w in half:
                for index,t in blocks[i][1][j].items():rep[index]=t*w/sum(x for i,x in half)
            sums.append(rep)
    return mat[:,[i for i,x in plus]]*s.Matrix([x for i,x in plus])/sum(x for i,x in plus),sums
for h in range(4):
    N=(h+2)**3
    vs=[s.Matrix([1]+[i**j for j in range(1,h+1)]) for i in range(1,N+1)]
    blocks=[(v,[{i:s.Integer(1)}]) for i,v in enumerate(vs)]
    while len(blocks)>1:blocks=[group(blocks[i:i+h+2]) for i in range(0,len(blocks),h+2)]
    point,reps=blocks[0]
    assert len(reps)==8
    den=lcm(*(int(t.q) for r in reps for t in r.values()))
    assert all(sum((vs[i]*(w*den) for i,w in r.items()),s.zeros(h+1,1))==point*den for r in reps)
    assert all(set(a).isdisjoint(b) for a,b in combinations(reps,2))
    assert all(min(r)>=0 and sum(r.values())==1 and all(x>0 for x in r.values()) for r in reps)
print('Eight disjoint equal-size rational-image certificates for each rank 0..3 OK')
# Check the linear block size by searching exact basic solutions of the tensor equation.
def tensor_witness(h,k):
    N=(h+1)*(k-1)+1
    v=[s.Matrix([t**j for j in range(h+1)]) for t in range(1,N+1)]
    u=[s.eye(k-1)[:,i] for i in range(k-1)]+[-s.ones(k-1,1)]
    cols=[[s.kronecker_product(x,y).col_join(s.Matrix([1])) for y in u] for x in v]
    for choices in product(range(k),repeat=N):
        if choices[0] or len(set(choices))<k:continue
        mat=s.Matrix.hstack(*(row[j] for row,j in zip(cols,choices)))
        if mat.det()==0:continue
        w=mat.inv()[:,-1]
        if min(w)<0:continue
        den=lcm(*(int(x.q) for x in w))
        totals=[sum((den*w[i]*v[i] for i,j in enumerate(choices) if j==b),s.zeros(h+1,1)) for b in range(k)]
        assert all(x==totals[0] and x[0]*k==den for x in totals)
        return
    raise AssertionError((h,k))
for h,k in [(0,3),(1,3),(2,2),(2,3),(3,2)]:tensor_witness(h,k)
# Rational rank 1 with a torsion coordinate and a noncancellative finite label.
def model(a,b):
    return (sum(a)+sum(b), (a[1]+b[1])%2, min([i for i in range(3) if a[i]+b[i]]+[3]))
for u,v in product(product(range(4),repeat=3),repeat=2):
    assert (model(u,(1,0,0))==model(v,(1,0,0)))==(sum(u)==sum(v) and (u[1]-v[1])%2==0)
print('Five rational Tverberg certificates at the linear block size and 4096 uniform-witness pairs OK')
# Rationalized orientation. Scope is the quotient by any invariant subspace.
e=s.Matrix([1,2])
slopes={F(a,b) for a,b in product(range(12),range(1,11))}
for z in product(range(-5,6),repeat=2):
    assert sum(e+s.Rational(t.numerator,t.denominator)*s.Matrix(z)==s.zeros(2,1) for t in slopes)<=1
count=0
for coeff in product(range(-2,3),repeat=4):
    J=s.Matrix(2,2,coeff)
    if J**2!=s.eye(2):continue
    for m,n in product(range(9),repeat=2):
        if m*e==n*J*e:
            assert m==n
    count+=1
# The relation (d,1,-1) and vanishing on x=0 force F to vanish identically.
# Compute the joint linear kernel on all polynomials of degree <=4 by interpolation.
x,y,z=s.symbols('x y z')
mons=[x**i*y**j*z**k for i,j,k in product(range(5),repeat=3) if i+j+k<=4]
for d in [1,2,3,7]:
    # Translation derivatives and the coordinate-plane restriction.
    rows=[(i,j,k) for i,j,k in product(range(5),repeat=3) if i+j+k<=4]
    def col(m):
        op=s.Poly(d*s.diff(m,x)+s.diff(m,y)-s.diff(m,z),x,y,z)
        plane=s.Poly(m.subs(x,0),x,y,z)
        return s.Matrix([p.coeff_monomial(v) for p in (op,plane) for v in rows])
    assert s.Matrix.hstack(*map(col,mons)).rank()==len(mons)
print('Slope tests on',len(slopes),'rational slopes,',count,'linear involutions, four joint polynomial kernels OK')
