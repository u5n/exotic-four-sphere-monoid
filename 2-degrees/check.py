"""Algebraic checks for the spin transfer. Does not verify Fredholm theory."""
from itertools import product,combinations
from math import comb,prod
from collections import Counter
import sympy as s
assert __debug__
central=list(product([-1,1], repeat=4))
assert sum(a*b*c==1 for a,b,c,d in central)==8
weights=list(product([-1,1],[-1,1],[-1,1],[-2,0,2]))
ind=[sum(w[j]**2 for w in weights)//2 for j in range(4)]
assert ind==[12,12,12,32] and all(d%2==0 for d in ind)
assert all(sum(w[i]*w[j] for w in weights)==0 for i,j in combinations(range(4),2))
q=s.symbols('a b c d')
b1,bp,sig=s.symbols('b1 bp sig')
index=sum(8*x-3*(1-b1+bp) for x in q)-sum(a*b for a,b in zip(q,ind))-24*sig/8
at=index.subs(dict(zip(q,[-1,-1,-1,0])))
assert [at.subs({b1:0,bp:p,sig:t}) for p,t in [(0,0),(1,0),(3,-16)]]==[0,-12,12]
m,h=s.symbols('m h')
for r in range(9):
    expr=s.expand((8-s.Rational(r,2))*(-1-m-h)+4*m+1)
    assert expr.subs({m:0,h:0})<=-3 and expr.coeff(m)<=0 and expr.coeff(h)<0
u,t,plus,mu,ne,grad,loss=s.symbols('u t plus mu ne grad loss')
# Eliminate the integrated positive curvature energy and use the Dirac identity.
excess=s.Rational(3,32)*t**2-12*s.pi**2
rhs=4*s.pi**2*loss+ne+grad/2+mu-u**2/24+plus*u/8+(u-3*t/2)**2/24
assert s.expand((excess-rhs).subs(grad,(t-plus)*u/4-4*mu).subs(mu,ne+4*s.pi**2*(3+loss)))==0
assert (12+4)*s.Rational(32,3)==s.Rational(512,3)
z=s.Symbol('z')
# SU(2) Weyl integration, normalized constant term.
assert s.expand((1-z**2)*(z+1/z)**4).coeff(z,0)==2
assert max(sum(i*a+j*b==0 for i,j in product((-1,1),repeat=2)) for a in range(1,13) for b in range(13))==2
# Anti-self-dual block on a diagonal trace-free Ricci tensor.
R=s.Matrix([[1,1,1,1],[1,1,0,0],[1,0,1,0],[1,0,0,1]])
assert abs(R.det())==2
lam,vol=s.symbols('lam vol')
square=2*4+3*0
up=(4*lam)**2*vol
assert s.cancel(up.subs(vol,4*s.pi**2*square/(2*lam**2))/2)==128*s.pi**2
print('Kernel, Dynkin indices, fixed-index bound, ASD/Dirac index, energy square and weight tests OK')
print('Trace-free Ricci block injective, Kähler double-cover energy = 128*pi^2 downstairs')
# Exhaust all irredundant set covers of the four sign tests, including
# patterns that cannot occur for integral charges. This overestimates the support.
covers=Counter()
for size in range(1,5):
    for masks in combinations(range(1,16),size):
        if any(not any(x&(1<<i) for x in masks) for i in range(4)): continue
        if any(all(any(y&(1<<i) for y in masks if x!=y) for i in range(4)) for x in masks):continue
        p=sum(bool(x&8) for x in masks)
        assert p==1 or size<=3
        assert p<=3 and p+size-3<=3  # linear bound at L=1 and slope
        covers[size,p]+=1
print('Minimal sign covers (size, negative sums):',sorted(covers.items()))
# Test the Newton cutoff by direct product expansion on a synthetic degree-3L sequence.
for L in range(1,7):
    f=lambda a,b:(3*a-5*b+2)**(3*L)
    for r in range(3*L,3*L+3):
        for j in range(r+1):
            d=sum((-1)**(r-x-y)*comb(j,x)*comb(r-j,y)*f(x,y) for x in range(j+1) for y in range(r-j+1))
            assert (d!=0)==(r==3*L)
print('Forward-difference boundary samples OK')
def orbits(moduli):
    points=set(product(*(range(n) for n in moduli)))
    weights=[]
    while points:
        a=points.pop()
        b=tuple(-j%n for j,n in zip(a,moduli))
        if a!=b:points.remove(b)
        weights.append(1 if a==b else 2)
    return weights
tests=[(n,) for n in range(1,129)]+[(a,b) for a,b in product(range(1,19),repeat=2)]
for ns in tests:
    w=orbits(ns)
    assert sum(w)==prod(ns)
    assert w.count(1)==prod(2 if n%2==0 else 1 for n in ns)
    if prod(ns)<=16:
        assert sum(prod(t) for t in product(w,repeat=4))==prod(ns)**4
assert orbits((2,))==[1,1]
print('Inversion orbits with proposed oriented weights +1,+2:',len(tests),'groups. C2 framed central count = 16')
# D 5.1 completed identity and the normalization of the charge floor.
a,v,psi_grad,cut,bulk,positive,defect=s.symbols('a v psi_grad cut bulk positive defect')
assert s.expand(s.Rational(3,32)*a*a-(a*v/8-v**2/24)-(v-3*a/2)**2/24)==0
# Bulk f=1, flat cutoff region 0<=f<=1. Here cut denotes integral of f|mu|^2
# in the flat region, and defect the difference between integral f|mu|^2 and ||F+||^2.
# Substitute the integrated Dirac identity to compare both energy copies.
total=(a*v-positive)/16-psi_grad/4
assert s.expand((total-defect) - ((a*v-positive)/8-psi_grad/2-bulk-cut-defect)).subs(bulk,total-cut).expand()==0
assert s.cancel(3*(8*s.sqrt(2)*s.pi)**2/(128*s.pi**2))==3
assert s.cancel(3*(8*s.sqrt(s.Rational(2,3))*s.pi)**2/(128*s.pi**2))==1
# Subadditivity under additions of nonnegative charge and extraction of negative parts.
def negative(q):return sum(max(0,-v) for v in q)
ct=0
for q0 in product(range(-3,4),repeat=4):
    if negative(q0)>3:continue
    assert sum(q0)>=-3
    for j in range(4):
        qt=tuple(x+int(i==j) for i,x in enumerate(q0))
        assert negative(qt)<=negative(q0)
    ct+=1
assert max(3*3,3+1)==9
# At L(M)=3 every variable of energy budget zero must enter at charge zero.
for M in range(13):
    possible=[r for r in range(17) if -M+r<=-3]
    assert possible==list(range(max(M-2,0)))
print('Energy floor, cutoff square, homotopy-sphere bounds and',ct,'small-charge vectors OK')
# Nine point Newton data together with the zero value reconstruct a sample degree-nine polynomial.
t=s.symbols('t')
P=s.prod(t-j for j in [0,2,3,4,5,6,7,8,9])
values=[P.subs(t,i) for i in range(11)]
coeff=[]
while values:
    coeff.append(values[0])
    values=[y-x for x,y in zip(values,values[1:])]
assert coeff[10]==0 and coeff[9]!=0 and P.subs(t,1)!=0
assert all(sum(c*comb(n,j) for j,c in enumerate(coeff))==P.subs(t,n) for n in range(40))
print('Degree-nine Newton interpolation and eight positive roots in the scalar model OK')
print('No analytic existence, sign transport or compactification follows from these finite tests.')
