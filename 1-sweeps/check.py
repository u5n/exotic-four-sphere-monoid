"""Independent finite checks. Requires SymPy. Run with assertions enabled."""
from itertools import product, permutations, combinations
from math import comb,gcd,prod
from collections import deque
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
assert __debug__
def trace(Bs):
    ans=0
    for perm in permutations(range(len(Bs))):
        seen=set()
        term=1
        for i in range(len(Bs)):
            if i in seen: continue
            j=i
            M=s.eye(Bs[0].rows)
            while j not in seen:
                M=M*Bs[j]
                seen.add(j)
                j=perm[j]
                if j!=i:term=-term
            term*=s.trace(M)
        ans+=term
    return ans
A,B,C=(s.Matrix(2,2,s.symbols(z+'0:4')) for z in 'abc')
assert s.expand(trace([A,B,C]))==0
assert s.expand(s.trace(A)**2-s.trace(A**2)-2*A.det())==0
for n in range(2,6):
    mats=[s.Matrix(n,n,lambda i,j:((2*i+3*j+i*j+k*(i+1)**2)%11)-4) for k in range(n+1)]
    assert trace(mats)==0
    G=s.eye(n)
    for i in range(n):G[i,(i+1)%n]+=i+2
    J=s.kronecker_product(G,G.inv().T)
    cs=J.charpoly().all_coeffs()
    Q=[s.trace(G**i)*s.trace(G**(-i)) for i in range(n*n+4)]
    for i in range(n*n,len(Q)):assert sum(x*Q[i-j] for j,x in enumerate(cs))==0
print('Polarized rank 2 symbolic, ranks 2..5 by permutation cycles and conjugation recurrence OK')
x,y=s.symbols('x y')
def S(v):return x**v[0]*y**v[1]+x**-v[0]*y**-v[1]
for v,w in product(list(product(range(-2,3),repeat=2)),repeat=2):
    assert s.expand(S(v)*S(w)-sum(S(tuple(a+sign*b for a,b in zip(v,w))) for sign in (1,-1)))==0
a,b=2,x+x**-1
for k in range(1,33):
    assert s.expand(b+2-(1+x**k)*(1+x**-k))==0
    a,b=b,s.expand((x+x**-1)*b-a)
X=s.Matrix([[1,2],[-1,-1]])
Y=s.Matrix([[0,3],[4,0]])
def jet(U,g):
    return s.Matrix.vstack(s.Matrix.hstack(s.kronecker_product(g,g.inv().T),U.reshape(4,1)),s.Matrix([[0,0,0,0,1]]))
g=s.Matrix([[2,1],[1,2]])
h=s.Matrix([[1,4],[-3,1]])
assert jet(X,g)*jet(Y,h)==jet(X+g*Y*g.inv(),g*h)
assert jet(X,2*g)==jet(X,g) and jet(X,s.eye(2))[:4,4]!=s.zeros(4,1)
print('625 torus products, 32 paired powers, first jet composition and projective descent OK')
# Graded currents in the adjoint module. Build the action on End(C^n).
# It kills the scalar summand and commutator images are trace-free.
def bracket(a,b):return a*b-b*a
for n in range(2,6):
    E=lambda i,j:s.eye(n)[:,i]*s.eye(n)[j,:]
    basis=[E(i,j) for i,j in product(range(n),repeat=2) if i!=j]+[E(i,i)-E(n-1,n-1) for i in range(n-1)]
    comm=[bracket(v,w).reshape(n*n,1) for v,w in combinations(basis,2)]
    assert s.Matrix.hstack(*comm).rank()==n*n-1
    ad=lambda v:s.kronecker_product(v,s.eye(n))-s.kronecker_product(s.eye(n),v.T)
    a,b=E(0,1),E(1,0)
    assert bracket(ad(a),ad(b))==ad(bracket(a,b))
    assert ad(a)*b.reshape(n*n,1)==bracket(a,b).reshape(n*n,1)
    assert ad(a)*s.eye(n).reshape(n*n,1)==s.zeros(n*n,1)
for mask in range(1,256):
    degrees=[i for i in range(8) if (mask>>i)&1]
    d=len(degrees)
    shift=s.Matrix(d,d,lambda i,j:int(degrees[i]==degrees[j]+1))
    m=max(b-a for a in degrees for b in degrees if a<=b and set(range(a,b+1))<=set(degrees))
    assert shift**(m+1)==s.zeros(d) and shift**m!=s.zeros(d)
    # Apply the tensor action to a generator at the start of a longest run.
    start=next(i for i in range(d) if degrees[i]+m in degrees and
               set(range(degrees[i],degrees[i]+m+1))<=set(degrees))
    target=(shift**m)*s.eye(d)[:,start]
    assert target==s.eye(d)[:,start+m]
    assert s.kronecker_product(target,ad(a)*b.reshape(n*n,1))!=s.zeros(d*n*n,1)
print('Perfect Lie brackets in ranks 2..5, adjoint action and all 255 grading supports in grades 0..7 OK')
count=0
for n in range(2,19):
    for r in range(1,n):
        t=n-r
        L=r*t
        assert sorted((t*i+j)%L for i in range(r) for j in range(t))==list(range(L))
        cycl=s.Poly(s.cyclotomic_poly(L,x),x,domain=s.ZZ)
        for k in range(1,L+1):
            sums=[sum(x**((k*d)%L) for d in ds) for ds in (range(0,L,t),range(t))]
            assert s.Poly(s.expand(prod(sums)),x,domain=s.ZZ).rem(cycl).as_expr()==(L if k==L else 0)
        count+=1
print('Sharp pole witnesses, exact cyclotomic remainders:',count)
for prime in (2,3,5,7):
    for n0 in range(1,5):
        for nodes in product(range(1,prime),repeat=n0):
            zero=all(sum(pow(u,k,prime) for u in nodes)%prime==0 for k in range(1,n0+1))
            assert zero==all(nodes.count(u)%prime==0 for u in set(nodes))
            if zero:assert n0%prime==0
print('Positive characteristic multiplicity criterion for nonzero nodes over F2,F3,F5,F7 through length four OK')
Y,Z=s.symbols('Y Z')
for j in range(1,20):
    assert s.expand((Y+Z)**j).coeff(Y,1)==j*Z**(j-1)
def check(A):
    r,m=A.shape
    if A.rank()<m:return False
    d=gcd(*(abs(int(A[list(ix),:].det())) for ix in combinations(range(r),m)))
    D=smith_normal_form(A,domain=s.ZZ)
    assert prod(abs(D[i,i]) for i in range(m))==d
    assert A.T.nullspace().__len__()==r-m
    assert (A.T*A).inv()*A.T*A==s.eye(m)
    # Direct finite quotient enumeration mod d, with row span by BFS.
    def add(x,y):return tuple((i+j)%d for i,j in zip(x,y))
    zero=(0,)*m
    def span(rows):
        seen={zero}
        q=deque([zero])
        while q:
            z=q.popleft()
            for row in rows:
                w=add(z,row)
                if w not in seen:seen.add(w);q.append(w)
        return seen
    rows=[tuple(map(int,A.row(i))) for i in range(r)]
    R=span(rows)
    assert d**m==len(R)*d
    # The two tangent systems are the additive constraint and log-linearized torus.
    assert s.diag(A.T,A.T).nullspace().__len__()*d==2*(r-m)*d
    # Saturation by unweighted steps on the quotient, no Smith representatives needed.
    seen=set(R)
    for _ in range(d-1):
        seen.update(add(z,v) for z in list(seen) for v in [tuple(map(int,s.eye(m).row(i))) for i in range(m)])
        if len(seen)==d**m:break
    assert len(seen)==d**m
    return True
cnt=sum(check(s.Matrix(3,2,t)) for t in product((-1,0,1),repeat=6))
for rows in [[[2,0],[0,4],[0,0]], [[2,2],[4,0],[0,4],[-2,2]],[[0],[6],[9]],[[3,0],[0,5]]]:
    assert check(s.Matrix(rows))
for m,n in product(range(1,6),range(7)):
    assert sum(sum(t)<=n for t in product(range(n+1),repeat=m))==comb(n+m,m)
print('Primitive coefficients 1..19, full-column signed ternary matrices:',cnt,'plus four torsion examples. Width counts OK')
