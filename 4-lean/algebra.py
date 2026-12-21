"""Small independent checks on specific numbered formulas. No proof of geometric input."""
from itertools import product,combinations
from math import comb
from functools import lru_cache
from fractions import Fraction as F
import sympy as s
assert __debug__
# F 4.3. Pairing at coincident centres, determinant of the moment matrix.
x,t=s.symbols('x t')
for roots in [(1,),(1,1),(1,1,-3),(0,-2,0,1)]:
    for a in range(1,5):
        Q=prodQ=s.prod((x-v)**a for v in roots)
        n=len(roots)*a
        co=[s.Poly(s.rem(x**i,Q,x),x).nth(n-1) for i in range(2*n-1)]
        B=s.Matrix(n,n,lambda i,j:co[i+j])
        assert B.det()==(-1)**(n*(n-1)//2)
print('F Lemma 4.3: 16 residue pairings, including coincident centers, unimodular')
# X 5.2. Offsets determine u,w in half-integers at worst by the displayed minors.
slots=[[(1,0),(2,1),(1,1),(0,1)],[(1,0),(1,2)],[(1,0),(1,1),(0,1)],[(1,0),(0,1)]]
labels=['adca','ab','bdc','bc']
lengths=[]
for rows in slots:
    dets=[abs(u*v1-v*u1) for (u,v),(u1,v1) in combinations(rows,2)]
    lengths.append(min(z for z in dets if z))
assert lengths==[1,2,1,1]
answers=[]
for bits in product(range(2),repeat=4):
    parity=dict(zip('abcd',bits))
    options=[]
    for rows,bar in zip(slots,labels):
        options.append([(i,j) for i,j in product(range(4),repeat=2)
            if all((u*i+v*j-2*parity[k])%4==0 for (u,v),k in zip(rows,bar))])
    answers.extend(product(*options))
assert len(answers)==4 and all(i%2==0 for r in answers for pair in r for i in pair)
assert len(answers)*2**3==32
print('X Proposition 5.2: twice the four match solutions modulo 4',answers,'; with three page parities, 32')
# K Theorem 6.3. Generate every crossingless matching independently by Catalan recursion.
@lru_cache(None)
def nc(n):
    if n==0:return ((),)
    return tuple(((0,j),)+tuple((p+1,q+1) for p,q in left)+tuple((p+j+1,q+j+1) for p,q in right)
          for j in range(1,n,2) for left in nc(j-1) for right in nc(n-j-1))
for d in range(2,10):
    for m in range(2,19//d+1,2):
        n=d*m
        fixed=sum(all(tuple(sorted(((a+m)%n,(b+m)%n))) in matching for a,b in matching)
                  for matching in nc(n))
        assert fixed==comb(m,m//2)
print('K Theorem 6.3: all d >= 2, m positive even, d*m <= 18 pass the invariant matching count')
# D 3.4 from the four split purities. Terms are formal commuting variables.
p=s.Symbol('p')
T={ij:s.Symbol('t%d%d'%ij) for ij in combinations(range(4),2)}
di=[2*(1+sum(v for ij,v in T.items() if i not in ij))-8*p for i in range(4)]
assert s.expand(sum(T[0,j] for j in (1,2,3))+di[0]-(4*p-1+(3*di[0]+sum(di[1:]))/4))==0
assert F(1,8)*(F(4,3)-1)==F(1,24)
print('D (3.4): purity elimination and rank-three coefficient OK')
# Y 10.4. Minima of distances to integers along the affine paths are
# at endpoints in these fixed nearest-integer chambers.
for x0 in (F(1,6),F(1,4)):
    assert 0<x0<=F(1,2)<=3*x0<=1 and 1-3*x0>=x0 and 2*x0<=F(1,2)
for y0 in (F(-1,3),F(1,3)):
    assert F(1,6)<=F(1,2)+y0<=F(5,6)
for central,unit in product(range(3),(-1,1)):
    assert (3*central+unit)%3!=0
for j in range(10001):
    assert ((8*j+3)**2-1)**2==32*2*((2*j+1)*(4*j+1))**2
print('Y section 10.4: sector gaps and mod-3 sum conditional on equal central signs. Separate Lean filling formula 0..10000 OK')
# M 7.1. Construct F_p by reciprocal elimination, check its squarefree
# polynomial and the idempotent identity mod (X-4)*F_p over Q.
for p0 in list(s.primerange(5,64)):
    r=(p0-1)//2
    prev,cur=s.Integer(2),x-2
    f=s.Integer(1)
    for _ in range(r):
        f+=cur
        prev,cur=cur,s.expand((x-2)*cur-prev)
    assert s.expand(t**r*f.subs(x,2+t+1/t)-s.cyclotomic_poly(p0,t))==0
    assert f.subs(x,4)==p0 and s.gcd(f,s.diff(f,x))==1
    e=f/p0
    assert s.rem(e**2-e,(x-4)*f,x)==0
print('M Lemma 7.1: all primes 5..61, reciprocal elimination and inactive idempotent OK')
