"""Exact pointwise algebra for Orientation.md, independent of nonlinear PDE estimates."""
import sympy as s
from itertools import product
from math import comb
assert __debug__
I=s.I
eye=s.eye(2)
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
kp=s.kronecker_product
# Diagonal sl2 invariants in the four doublets. Compute the common kernel.
dims=[]
for k in range(1,5):
    ops=[sum((kp(*[X if i==j else eye for i in range(4)]) for j in range(k)),s.zeros(16)) for X in pauli]
    d=16-s.Matrix.vstack(*ops).rank()
    dims.append(d)
    assert d==(0 if k%2 else 2**(4-k)*(comb(k,k//2)-comb(k,k//2-1)))
assert dims==[0,4,0,2]
singlet=s.Matrix([0,1,-1,0])
for X in pauli:
    assert (kp(X,eye)+kp(eye,X))*singlet==s.zeros(4,1)
corr=s.Matrix(3,3,lambda j,k:(singlet.H*kp(pauli[j],pauli[k])*singlet)[0]/2)
assert corr==-s.eye(3) and sum(a*a for a in corr)==3
assert 3>8*s.Rational(1,24)==s.Rational(1,3)
# Minimum has zero triplet correlations by the exact sum of squares in D (3.4).
x,d0,d1,d2,d3=s.symbols('x d0 d1 d2 d3',nonnegative=True)
mom=(4*(s.Rational(1,3)+x)-1+(3*d0+d1+d2+d3)/4)/8
assert s.expand(mom-s.Rational(1,24))==x/2+(3*d0+d1+d2+d3)/32
print('Diagonal stabilizer dimensions',dims,'singlet correlation = -I, norm squared 3 versus minimum budget 1/3')
# Orthonormal coframe. Self-dual and anti-self-dual two-forms as skew matrices.
def E(a,b):
    M=s.zeros(4);M[a,b]=1;M[b,a]=-1
    return M
def family(sign):
    return [E(0,1)+sign*E(2,3),E(0,2)+sign*E(3,1),E(0,3)+sign*E(1,2)]
P,Q=family(1),family(-1)
for a,b in product(P,Q):
    assert a*b==b*a and a*a==b*b==-s.eye(4)
    assert (a*b).T==a*b and (a*b)**2==s.eye(4) and s.trace(a*b)==0
u,v,w=s.symbols('u v w')
omega=u*P[0]+v*P[1]+w*P[2]
W=s.Matrix(4,4,lambda i,l:sum(s.LeviCivita(i,j,k,l)*omega[j,k]
                                  for j in range(4) for k in range(j+1,4)))
assert s.expand(W.det()-(u*u+v*v+w*w)**2)==0
assert (omega**2+(u*u+v*v+w*w)*s.eye(4)).applyfunc(s.expand)==s.zeros(4)
print('Wedge map determinant = (u^2+v^2+w^2)^2, opposite complex structures commute and split 2+2')
# Ric = -g on the core. Consistency of scalar, energy, and spinor normalization.
assert 4**2*8==128 and s.Rational(3,2)*4==6 and s.Rational(6**2,24)*8==12
# Ordered versus unordered statistics for the affine degree.
seen={}
for m,n in product(range(17),repeat=2):
    oriented=(7*m,7*n)
    key=tuple(sorted(oriented))
    assert seen.setdefault(key,tuple(sorted((m,n))))==tuple(sorted((m,n)))
assert len(seen)==17*18//2
cone={}
for r0,s0 in product(range(101),repeat=2):
    u0,u1=sorted((r0+s0,s0))
    assert (u1-u0,u0)==(r0,s0)
    assert cone.setdefault((u0,u1),(r0,s0))==(r0,s0)
assert len(cone)==101**2
print('Core normalization, unordered pairs through 16 and 10201 unoriented E,H words OK')
print('These are algebra checks. The local differential estimate and global geometry are in Orientation.md.')

# Independent Pauli and partial trace calculation. A normalized tensor is a
# 16 x 3 matrix; columns are the three four-doublet components in a real frame.
from itertools import combinations
J=s.Matrix([[0,-1],[1,0]])
J4=kp(J,J,J,J)
P4=[[kp(*(X if j==k else eye for k in range(4))) for X in pauli] for j in range(4)]
Z=[]
for a,b in combinations(range(3),2):
    Y=s.zeros(3);Y[a,b]=2*I;Y[b,a]=-2*I
    Z.append(Y)
def measure(X):
    assert J4*X.conjugate()==X
    assert X.H*X==s.eye(3)/3
    vec=[Y*X for block in P4 for Y in block]
    cols=[Y.reshape(48,1) for Y in vec]
    # Hermitian single-site expectations, for the whole tensor.
    assert all(s.trace(X.H*Y)==0 for Y in vec)
    A=s.Matrix.hstack(*cols)
    C=(A.H*A).applyfunc(s.simplify)
    t={(j,k):sum(y**2 for y in C[3*j:3*j+3,3*k:3*k+3]) for j,k in combinations(range(4),2)}
    d=[sum(s.trace(X.H*Y*X*T.T)**2 for Y in block for T in Z) for block in P4]
    for j in range(4):
        assert (1+sum(t[pair] for pair in t if j not in pair))/8==s.Rational(1,6)+d[j]/16
    mu8=sum(t[0,j] for j in (1,2,3))+d[0]
    assert mu8==s.Rational(1,3)+(3*d[0]+sum(d[1:]))/4
    return t,d,mu8,A
# The six balanced binary words come in three complementary pairs.
unit=s.eye(16)
balanced=s.Matrix.hstack(*(unit[:,a]+unit[:,15-a] for a in (3,5,6)))/s.sqrt(6)
t,d,mu8,A=measure(balanced)
assert set(t.values())=={s.Rational(1,9)} and not any(d) and mu8==s.Rational(1,3)
assert A.rank()==11 and A[:,3:].rank()==9
G=A[:,2::3].H*A[:,2::3]
assert G==(4*s.eye(4)-s.ones(4))/3 and G*s.ones(4,1)==s.zeros(4,1)
assert G.eigenvals()=={0:1,s.Rational(4,3):3}
assert all(G.extract(Js,Js).det()==s.Rational(16,27) for Js in combinations(range(4),3))
assert all((A.H*(balanced*Y.T).reshape(48,1)).is_zero_matrix for Y in Z)
print('Sharp real minimizer: all six t_ij = 1/9, orbit rank 11, axis Gram spectrum 0,4/3,4/3,4/3')
# A singlet times three orthogonal quaternionically real Bell vectors.
# Full triplet marginal and three independent components do not suffice.
bells=s.Matrix([[1,0,I],[0,1,0],[0,-1,0],[1,0,-I]])
test=kp(singlet,bells)/s.sqrt(12)
t,d,mu8,A=measure(test)
assert t[0,1]==3 and d[0]==0 and mu8==3
assert all(A[:,j]+A[:,3+j]==s.zeros(48,1) for j in range(3))
assert A.rank()-A[:,3:].rank()==0
print('Countertest: triplet I/3, mu_D = 0 and full spin projection coexist at |mu|^2 = 3/8')
# Comparison on the immersed plane, with the real Euclidean Laplacian.
x,y,r=s.symbols('x y r',positive=True)
lam=8*r**2/(r*r-x*x-y*y)**2
assert s.simplify(sum(s.diff(s.log(lam),q,2) for q in (x,y))-lam)==0
a=s.symbols('a',real=True)
assert s.expand(a**2+(1-a)**2-s.Rational(1,2)-2*(a-s.Rational(1,2))**2)==0
z=s.symbols('z')
model=z*(z+1)/2
assert [model.subs(z,k) for k in (0,1,-1)]==[0,1,0]
print('Curvature comparison constant 8 verified. Opposite-ray polynomial countermodel verified.')
