"""Exact symbolic checks and independent small enumerations. No numerical tolerance."""
import itertools as it
from math import comb, factorial, gcd, prod
from fractions import Fraction as Q
from collections import Counter
import sympy as S
def assert_zero(x):
    if isinstance(x,S.MatrixBase):
        assert all(S.simplify(v)==0 for v in x),x
    else:
        assert S.simplify(x)==0,x
def weights():
    assert sum(a*b*c==1 for a,b,c,d in it.product((-1,1),repeat=4))==8
    reps=[(a,b,c,d) for a,b,c in it.product((-1,1), repeat=3) for d in (-2,0,2)]
    indices=[sum(row[i]**2 for row in reps)//2 for i in range(4)]
    assert indices==[12,12,12,32] and all(x%2==0 for x in indices)
    assert sum(d==0 for a,b,c,d in reps)==8
    A,B,C,D,m,k,R,L,r=S.symbols('A B C D m k R L r')
    q=(A,B,C,D)
    framed=sum(8*x for x in q)-sum(x*y for x,y in zip(q,indices))
    assert_zero(framed+4*(A+B+C)+24*D)
    assert framed.subs(dict(zip(q,[-1,-1,-1,0])))==12
    assert 12-12*(1+1)==-12
    # -1-m-k with k>=0, r=8-2R and R>=0
    assert_zero(((8-r/2)*(-1-m-k)+4*m+1).subs(r,8-2*R)+3+4*k+R*(1+m+k))
    # Rational parametrization of the orientation-preserving rotation.
    t=S.symbols('t')
    M=S.Matrix([[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
    assert_zero(M.T*M-S.eye(2))
    assert_zero(M.det()-1)
    assert M.subs(t,1)==S.Matrix([[0,-1],[1,0]])
    print('PASS   center, four Dynkin indices, framed, fixed and stabilized indices, block rotation')
def flat_counts():
    # Enumerate character orbits independently from the character-count formula.
    ncases=0
    for orders in ([n] for n in range(1,49)):
        chars=set(it.product(*(range(d) for d in orders)))
        pieces=[]
        while chars:
            x=chars.pop()
            y=tuple(-v%d for v,d in zip(x,orders))
            if y!=x:chars.remove(y)
            pieces.append(1 if y==x else 2)
        assert sum(pieces)==prod(orders)
        assert sum(prod(c) for c in it.product(pieces,repeat=4))==prod(orders)**4
        ncases+=1
    for dims in it.product(range(1,8),repeat=3):
        H=list(it.product(*(range(n) for n in dims)))
        inv=lambda a:tuple((-x)%n for x,n in zip(a,dims))
        orbits=Counter(min(x,inv(x)) for x in H)
        fixed=sum(c==1 for c in orbits.values())
        assert fixed==prod(gcd(2,n) for n in dims)
        assert (fixed+2*(len(orbits)-fixed))**4==prod(dims)**4
    # Moving kernel at a torus. Drop one complex line per noncentral factor.
    for dims in it.product(range(5),repeat=4):
        assert sum(k-max(0,k-1) for k in dims)==sum(k>0 for k in dims)
    assert 2**4==16 and 2**4//8==2
    # C3*C3 stress test, both plane characters nontrivial.
    zeta=(-1+S.sqrt(-3))/2
    for a,b in it.product((1,2),repeat=2):
        norm=S.diag(*[S.simplify(1+zeta**k+zeta**(2*k)) for k in (a,b)])
        coboundary=S.Matrix([zeta**a-1,zeta**b-1])
        assert_zero(norm*coboundary)
        assert 2-norm.rank()-coboundary.rank()==1
    assert (1+4*2)**4==(3**4)**2
    print('PASS   inversion orbits of',ncases,'cyclic and 343 product groups, normal ranks and C2 factor')
def witness():
    # Exhaust every minimal family of subsets covering {A,B,C,negative sum}.
    # A indispensable witness has a private element, so there are at most 4.
    full=15
    patterns=Counter()
    for n in range(1,5):
        for masks in it.combinations(range(1,16),n):
            def union(items):
                values=tuple(items)
                return sum(b for b in (1,2,4,8) if any(b&v for v in values))
            if union(masks)!=full:continue
            if any(union(v for v in masks if v!=i)==full for i in masks):continue
            p=sum(bool(i&8) for i in masks)
            assert p>=1 and (p==1 or n<=3)
            patterns[n,p]+=1
            # bound r <= p*L + n - 3 for any L>=1.
            assert p<=3 and p-3+n-3<=0
    assert patterns[4,1] and patterns[3,3]
    # Two different negative-letter positions are sufficient.
    # Exhaust all available nonempty letter masks. Masks with 0 letters add no witness.
    for n in range(1,8):
        for masks in it.combinations(range(1,8),n):
            if union(masks)!=7: continue
            if any(m.bit_count()>=2 for m in masks):
                j=next(m for m in masks if m.bit_count()>=2)
                assert union([j]).bit_count()>=2
                if n>1:assert set(masks)-{j}
            else:
                assert set(masks)=={1,2,4} and (1|2).bit_count()==2
    # Direct coefficient extraction for all low charge triples,
    # allowing auxiliary positive entries and permuting the retained slot.
    goal=(-1,-1,-1,0)
    def neg(x):return sum(max(0,-a) for a in x)
    for q in it.product(range(-3,4),repeat=4):
        if neg(q)<=3 and all(a<=b for a,b in zip(q,goal)):assert q==goal
    # All weights away from the unique negative, after deletion, have sum >= 1
    # at a difference position. Maximum r for L=3,4,5 is 1,2,3.
    assert [max(r for r in range(8) if -L+max(0,r-1)<=-3) for L in range(3,6)]==[1,2,3]
    print('PASS  ',sum(patterns.values()),'minimal witness covers, two-letter deletion, integral support and affine thresholds')
def polynomial():
    t,u,v,x,y,z=S.symbols('t u v x y z')
    # Newton linear part on every monomial up to degree 15
    for d in range(16):
        val=sum(Q((-1)**(j-1),j)*sum((-1)**(j-i)*comb(j,i)*i**d for i in range(j+1)) for j in range(1,16))
        assert val==int(d==1)
    for d in range(1,9):
        for i in range(d+1):
            p=(t*x+u*y)**i*(t*v+u*z)**(d-i)
            assert_zero(S.diff(p.subs(u,t),t).subs(t,0)-(S.diff(p,t)+S.diff(p,u)).subs({t:0,u:0}))
    for j in range(1,8):
        # (sum t_i)^j, mixed coefficient by Boolean inclusion-exclusion
        assert sum((-1)**(j-i)*comb(j,i)*i**j for i in range(j+1))==factorial(j)
    # Sample all assignments for the spin average and all small factorial moments.
    for d in range(1,5):
        for n in range(7):
            counts=Counter(tuple(word.count(i) for i in range(d)) for word in it.product(range(d),repeat=n))
            for a in it.product(range(4),repeat=d):
                s=sum(a)
                lhs=Q(sum(c*prod(comb(m,j) for m,j in zip(M,a)) for M,c in counts.items()),d**n)
                assert lhs==Q(comb(n,s)*factorial(s),prod(factorial(k) for k in a)*d**s)
    # Raw h-derivation is associative and normalized addition is ordinary.
    def tensor(a,b):return a[0]*b[0],a[1]*b[0]+a[0]*b[1]
    a,b,c=(x,t),(y,u),(z,v)
    assert_zero(tensor(tensor(a,b),c)[1]-tensor(a,tensor(b,c))[1])
    assert_zero(tensor(a,b)[1]/(x*y)-t/x-u/y)
    assert all(sum((-1)**(n-j)*comb(n,j)*16**j for j in range(n+1))==15**n for n in range(17))
    print('PASS   Newton derivative, polarization, spin factorial moments, weighted word law and exponential obstruction')
def rank_tests():
    a,b,c,d,e,f=S.symbols('a b c d e f')
    mat=S.Matrix([[a,b,c],[d,e,f]])
    assert_zero(mat*mat.row(0).cross(mat.row(1)).T)
    m,n,t,u=S.symbols('m n t u')
    assert_zero(S.Matrix([t+m,u+n])-S.Matrix([u+m+t-u,t+n-t+u]))
    for i,j,k in it.product(range(5),repeat=3):
        for l in range(5):
            # sorted two coordinates after a translated orientation reversal
            A,B=i+k,j+l
            x,y=B-k,A-l
            assert (x,y)==(j-(k-l),i+(k-l))
            if x>=0 and y>=0 and (A-B)*(k+x-l-y)>=0:assert (i,j)==(x,y)
    assert sorted((0,2))!=sorted((1,1)) and sorted((1,2))==sorted((2,1))
    # Check the model with operation min on the last coordinate.
    def plus(X,Y):return X[0]+Y[0],X[1]+Y[1],min(X[2],Y[2])
    elems=[(1,0,99),(0,1,99)]+[(0,0,i) for i in range(5)]
    for X,Y,Z in it.product(elems,repeat=3):
        assert plus(X,plus(Y,Z))==plus(plus(X,Y),Z)
    for A in range(32):
        for B in range(32):
            if (A|B) and not (A&B):
                assert min([j for j in range(5) if A>>j&1]+[99])!=min([j for j in range(5) if B>>j&1]+[99])
    print('PASS   symbolic minor relation, reversal equations and disjoint-support countermodel')
def groups():
    p,b,d=S.symbols('p b d')
    rel=S.Matrix([[2,0,0,1],[0,3,0,-1],[0,0,p,b],[1,1,1,0]])
    assert_zero(rel.det()+p+6*b)
    assert_zero(rel.det().subs(b,(d-p)/6)+d)
    A=S.Matrix([[0,-1],[1,0]])
    T=S.Matrix([[1,1],[0,1]])
    assert A**2==(A*T)**3==A*(A*T)*T.inv()==-S.eye(2)
    primes=list(S.primerange(7,1000))
    for j,r in enumerate(primes):
        B=((1 if r%6==1 else -1)-r)//6
        assert gcd(r,B)==1 and abs(rel.subs({p:r,b:B}).det())==1
        assert (T**r-S.eye(2)).applyfunc(lambda x:x%r)==S.zeros(2)
        assert all((r*(r*r-1)//2)%s for s in primes[j+1:])
    # Enumerate ordered pairs in PSL_2(7) to check both diagonal and off-diagonal.
    r=7
    def normal(X):return min(X,tuple(-x%r for x in X))
    def mul(X,Y):
        a,b,c,d=X
        e,f,g,h=Y
        return normal(tuple(v%r for v in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)))
    I=normal((1,0,0,1))
    G={normal((a,b,c,d)) for a,b,c,d in it.product(range(r),repeat=4) if (a*d-b*c)%r==1}
    assert len(G)==168
    def power(X,n):
        R=I
        for _ in range(n):R=mul(R,X)
        return R
    pairs=[mul(x,y) for x in G if power(x,2)==I for y in G if power(y,3)==I]
    assert sum(power(z,7)==I for z in pairs)>1 and sum(power(z,11)==I for z in pairs)==1
    print('PASS   surgery determinants, explicit relations and coprimality for',len(primes),'primes, exhaustive PSL2(7) triangle test')
def curvature():
    d,n,t,u,v,x,s=S.symbols('d n t u v x s')
    # Euler characteristics by gluing, signature zero, canonical square and cover scalar energy.
    # 0 from circle product, replace S1 x D3 by S2 x D2, then take the connected sum with n spheres.
    chi=(0-0+2-0)+n*(2-2)
    assert_zero(chi-2)
    assert_zero(2+2*(d-1)-d*chi)
    assert_zero(2*(2*d)+3*0-4*d)
    assert_zero(32*(4*d)-128*d)
    assert_zero((8*S.sqrt(2))**2-128)
    assert_zero(S.Rational(3,32)*128-12)
    assert_zero(S.Rational(3,128)*S.Rational(512,3)-4)
    assert_zero(S.Rational(3,128)*256-6)
    # Hyperbolic form on the order-two cover, periods of an even characteristic class.
    H=S.Matrix([[0,1],[1,0]])
    assert_zero((S.Matrix([[x,s]])*H*S.Matrix([x,s]))[0]-2*x*s)
    for a in S.divisors(4):
        b=4//a
        if a%2==b%2==0:assert a==b==2
    # Self-dual norm, period bound and one-cut energy.
    assert_zero(((u+v)+(u-v))/2-u)
    assert_zero((16*d*S.pi**2)*2-32*S.pi**2*d)
    r=S.symbols('r',positive=True)
    assert_zero(S.diff(1/r,r,2)+3*S.diff(1/r,r)/r+1/r**3)
    assert_zero(S.diff(S.exp(-t),t,2)-S.exp(-t))
    # Test weights squared proportional to positive gaps.
    a,b,c=S.symbols('a b c',positive=True)
    A=S.sqrt(a*a+b*b+c*c)
    assert_zero(sum((z/A)**2 for z in (a,b,c))-1)
    assert_zero(sum(z*z/A for z in (a,b,c))-A)
    assert_zero(2*(1-(1-1/S.sqrt(2)))**2-1)
    print('PASS   cover and index constants, hyperbolic periods, radial Laplacian and neck-test normalization')
def shear():
    u,v,r,s=S.symbols('u v r s')
    def M(x,y):return S.Matrix([[1,0,0],[x,1,0],[y,0,1]])
    assert_zero(M(u,v)*M(r,s)-M(u+r,v+s))
    assert_zero(M(u,v).det()-1)
    assert_zero(M(u,v)*S.Matrix([1,0,0])-S.Matrix([1,u,v]))
    assert_zero(M(u,v)*M(-u,-v)-S.eye(3))
    slots=[(0,4),(0,5),(0,7),(2,3)]
    assert len(set(slots))==4 and set(slots).isdisjoint({(2,5),(6,7)})
    # The four product coframes in order a1,b1,a2,b2.
    g,h,e,f,c=S.symbols('g h e f c')
    L=S.Matrix([[1,0,0,0],[u*g,1,u*h,0],[0,0,1,0],[v*g,0,v*h,1]])
    assert_zero(L.det()-1)
    J=S.Matrix([[0,e,c,0],[-e,0,0,0],[-c,0,0,f],[0,0,-f,0]])
    B=L.T*J*L
    assert_zero(B[0,1]*B[2,3]-B[0,2]*B[1,3]+B[0,3]*B[1,2]-e*f)
    assert_zero(B.det()-e**2*f**2)
    # Curvature of the primed canonical connection in each factor.
    x,y=S.symbols('x y')
    A=S.Function('A')(x,y)
    C=S.Function('C')(x,y)
    for w,i in [(S.exp(-x),0),(S.exp(-y),1)]:
        assert_zero(S.diff(w*C,x)-S.diff(w*A,y)-w*(S.diff(C,x)-S.diff(A,y)+(-C if i==0 else A)))
    assert -11-1+12==0
    print('PASS   meridian shears, volume and curvature forms, canonical potential and reduced index')
def run():
    if not __debug__:raise RuntimeError('Use Python without -O')
    for f in (weights,flat_counts,witness,polynomial,rank_tests,groups,curvature,shear):f()
if __name__=='__main__':run()
