"""Exact algebra for Affine and Perturbation, including retired bottom-index checks."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from math import comb
import sympy as s
assert __debug__
weights=list(product((-1,1),(-1,1),(-1,1),(-2,0,2)))
def rank(t):
    return sum(sum(a*b for a,b in zip(t,v))==0 for v in weights)
rs=Counter()
for a,d in product(range(-10,11),repeat=2):
    if a==d==0:continue
    r=rank((a,0,0,d))
    assert r<=8 and (d!=0 or r==0)
    rs[r]+=1
# General fixed-space bound by deletion of one nonzero sign variable.
for j in range(3):
    groups=Counter(w[:j]+w[j+1:] for w in weights)
    assert len(groups)==12 and set(groups.values())=={2}
for t in product(range(-3,4),repeat=4):
    if any(t):assert rank(t)<=12
m,h=s.symbols('m h',nonnegative=True)
for r in range(9):
    val=s.expand((8-s.Rational(r,2))*(-1-m-h)+4*m+1)
    assert val.subs({m:0,h:0})<=-3 and val.coeff(m)<=0 and val.coeff(h)<0
assert s.expand(8*(-1-m-h)+4*m+1)==-7-4*m-8*h
assert max(-3*(8-F(r,2)) for r in range(13))==-6
print('Sampled pair-circle ranks',sorted(rs.items()),'general-circle bound 12, marked and bottom indices OK')
p,d0,d1,d2,d3=s.symbols('p d0 d1 d2 d3')
moment=(4*p-1+(3*d0+d1+d2+d3)/4)/8
rest=(p-s.Rational(1,3))/2+(d1+d2+d3)/32
assert s.expand(moment-s.Rational(1,24)-s.Rational(3,4)*(d0/8)-rest)==0
assert F(3,32)*160==15 and 4*3+F(3,4)*4==15
bottom=[]
for q in product(range(-4,5),repeat=4):
    n=sum(max(-i,0) for i in q)
    if 4*n+3*max(0,-q[-1])>=15:continue
    assert n<=3
    if sum(q)==-3:
        assert q[-1]==0 and max(q)==0
        bottom.append(q)
assert len(bottom)==10
print('Earlier 160*pi^2 check only: triplet defect and ten possible bottom charges OK')
# Test all sign patterns of relevant negative positions including duplicates.
# Bits 0..2 denote the A,B,C witnesses, 3 denotes negative sum. Any negative
# position with none of these bits can be omitted immediately.
def covers(xs):
    y=0
    for x in xs:y|=x
    return bool(y&8) and (y&7).bit_count()>=2
def keep(xs):
    return all(not covers(xs[:i]+xs[i+1:]) for i in range(len(xs)))
from itertools import combinations_with_replacement
left=Counter()
tried=0
for length in range(1,6):
    for xs in combinations_with_replacement(range(16),length):
        if not all(any(x&(1<<j) for x in xs) for j in range(4)):continue
        tried+=1
        if keep(xs):
            p=sum(bool(x&8) for x in xs)
            assert p==1 and length<=2
            left[length,p]+=1
            if length==2:
                assert not all(x&8 for x in xs)
assert left[1,1]==1 and left[2,1]>0
print('Essential tags with arbitrary pairs of coordinates:',tried,'patterns, survivors',sorted(left.items()))
# If only one marked factor has negative sum, count all remaining zero-sum
# possibilities with a difference at the origin or with a nonzero negative charge.
for L in range(17):
    feasible=[r for r in range(26) if -L+max(0,r-2)<=-3]
    assert feasible==(list(range(L)) if L>=3 else [])
for r in range(2,23):
    for j in range(r+1):
        assert any(i!=j for i in range(1,r+1))
for u,v in product(range(-3,4),repeat=2):
    for r in range(2,12):
        assert sum((-1)**(r-i)*comb(r,i)*(u+v*i) for i in range(r+1))==0
print('Strict negative-sum L-1 fallback and affine difference identities checked.')


# Independent resonant real example on (spin, A, B), C and the triplet.
# The C,D weights are (+1,-2) and (-1,+2). Direct Pauli tests use (3.2).
I=s.I
J=s.Matrix([[0,-1],[1,0]])
kp=s.kronecker_product
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
Z=[]
for a,b in combinations(range(3),2):
    T=s.zeros(3)
    T[a,b]=2*I
    T[b,a]=-2*I
    Z.append(T)
phi=(s.eye(8)[:,0]+s.eye(8)[:,7])/s.sqrt(2)
x=kp(phi,s.eye(2)[:,0])*s.Matrix([[1,I,0]])/s.sqrt(2)
J4=kp(J,J,J,J)
X=(x+J4*x.conjugate())/s.sqrt(2)
assert J4*X.conjugate()==X
assert X.H*X==s.diag(s.Rational(1,2),s.Rational(1,2),0)
paulis=[[kp(*(P if i==j else s.eye(2) for j in range(4))) for P in pauli] for i in range(4)]
assert 2*paulis[3][2]*X+X*Z[0].T==s.zeros(16,3)
d=[sum(s.trace(X.H*P*X*T.T)**2 for P in row for T in Z) for row in paulis]
t=[sum(s.trace((P*X).H*(Q*X))**2 for P in paulis[0] for Q in row) for row in paulis[1:]]
assert d==[0,0,0,4] and t==[1,1,0]
assert sum(t)+d[0]==4*s.trace((X.H*X)**2)-1+(3*d[0]+sum(d[1:]))/4==2
assert (sum(t)+d[0])/8==s.Rational(1,4)
print('Resonant real tensor: triplet spectrum 1/2,1/2,0; d =',d,'t =',t,'|mu|^2 = 1/4')
# All resonances, independently of the finite sampling above. When d != 0,
# the possible signed slopes a/d are -2,0,2. No others admit fixed vectors.
slopes={}
for i,j in product([-1,1],[-2,0,2]):
    slopes.setdefault(F(-j,i),[]).append((i,j))
assert set(slopes)=={-2,0,2}
for q,pairs in slopes.items():
    assert len(pairs)==2
    assert len(set(D for C,D in pairs))==(2 if q else 1)
    assert all(C*D==-q for C,D in pairs)
    purity=F(1,2) if q else F(1)
    assert 4*purity-1+q*q/4==(2 if q else 3)
a,v,b=s.symbols('a v b',positive=True)
assert s.factor(a*a/(256*b)-(a*v/8-b*v*v)-b*(v-a/(16*b))**2)==0
assert F(1,256)/F(1,24)==F(3,32) and F(1,256)/F(1,4)==F(1,64)
assert F(512,3)*F(3,32)==16 and F(512,3)/64==F(8,3)<4==F(256,64)
assert F(128)*F(3,32)==12 and F(128,64)==2
print('Circle slopes -2,0,2 exhausted. Energy ceilings at 128*pi^2: ordinary 12 and pair-fixed 2 versus cost 4 (pi^2 units).')
# Negative positions may include only D (mask zero). Try every multiset of
# negative witnesses up to 8 positions. Any survivor must have size <= 2,
# since any two distinct letter witnesses permit deleting all the others.
def pop_letters(xs):
    t=0
    for a in xs:t|=a
    return t.bit_count()
def only_negative(xs):
    return all(pop_letters(xs[:i]+xs[i+1:])<2 for i in range(len(xs)))
tried=0
survivors=[]
for size in range(1,9):
    for xs in combinations_with_replacement(range(8),size):
        if pop_letters(xs)!=3:continue
        tried+=1
        if only_negative(xs):survivors.append(xs)
assert survivors==[(7,)]
target=(-1,-1,-1,0)
for other in product(range(8),repeat=4):
    q=tuple(u-v for u,v in zip(target,other))
    assert sum(max(0,-x) for x in q)==3+sum(other)
    assert (sum(q)>=-3)==(q==target)==(not any(other))
assert (-1,-1,-1,-1)==tuple(u-v for u,v in zip(target,(0,0,0,1)))
print('Low-energy omission:',tried,'covering multisets tested, sole negative mask 7. Cap 3 forces q_*; cap 4 allows extra charges.')
# The separate fixed-index argument. No path parameter at index zero.
idx0=[]
for r in range(9):
    idx=s.expand((8-s.Rational(r,2))*(-m-h)+4*m)
    assert idx.coeff(m)<=0 and idx.coeff(h)<0 and idx.subs({m:0,h:0})==0
    if idx.coeff(m)==0:idx0.append(r)
assert idx0==[8] and 3>0
# Bits 0..2 are A,B,C, bit 3 is a negative coordinate with nonpositive
# sum. Every retained such position enforces (A). All placements are bad.
assert all((x[1]==1) for x in left)
for L in range(31):
    assert [r for r in range(36) if -L+max(0,r-1)<=-3]==(list(range(L-1)) if L>=3 else [])
print('Nonpositive index coefficients and L-2 bound checked. A zero index alone would not imply removal.')
print('No finite test proves the PDE estimates, the equivariant extension, or the functoriality of evaluation.')
