# What can distinguish overlapping sums?

**Status.** Exact boundary for the scalar tests in M §5 and polynomial translates in D 4.1(2). A separate theorem gives a dichotomy for the actual monoid under M 1.3. Which alternative holds remains open.

## 1. An exact obstruction for the specified data

Work with the oriented sequence $X_i$ of M 1.3, with distinct prime pairs, fixed odd $\ell$ and the good tail of M §5.1. For finite vectors $a,b\ge0$ write $X(a)=\sum a_iX_i$. Take the following data, in both directions and after arbitrary common additions from this family.

* For each nonempty recipient use the donor tuple set $D=\prod_p D_p$ with a factor per occurrence of a knot bar, $D_p=\{2+\zeta+\zeta^{-1}:\zeta^p=1\}$, and all-inactive tuple $a_0$. In each profile coordinate impose the scalar identities of M §5.2 including total charge zero and all arities, one-color Galois equivariance as in §5.3, and the following necessary residue test from M §5.1 III and (6.1). For the all-inactive indicator write $\lambda_\omega$ for the one-color scalar at sign $\omega$. The reduced linear combination $\sum_\omega\bar\lambda_\omega\bar e_\omega$ must vanish in the one-color recipient, where $e_\omega$ are M p.17's integral representatives of the profile indicators and $\sum_\omega\bar e_\omega$ is the nonzero vacuum. This follows by expanding the horizontal generic class in that basis and using localization injectivity and torsion-freeness before reduction, as in M p.17. No independence of the **reduced** representatives is assumed. Use $d=32^r$ for a recipient of length $r$, by X Prop 5.2. Profile denominators at $\ell$ must be units.
* Fix any collection of the actual polynomial statistics under consideration. For each finite index list containing both supports and each allowed additional fixed base $Z$, take the whole polynomial $P_Z(t)=\nu(Z\#X(t))$ from D 4.1(2). Include $Z=S^4$ and further sphere translates. For unoriented base statistics one may also use their orientation reversals, without assuming $\nu(-X)=\nu(X)$. The test here is for oriented equality.

**Theorem.** For a pair other than the two empty sums, these tests are compatible with equality exactly when
\[
 \operatorname{supp}a\cap\operatorname{supp}b\ne\varnothing,\qquad
 \sum_i(a_i-b_i)\partial_i P_Z=0
\]
for every included polynomial. Compatibility means existence of scalar data satisfying the displayed tests, including the required congruence. It does not mean existence of chain maps, or of a diffeomorphism.

**Proof.** The [collision lemma](Collision.md) gives nonnegative integer multiplicities summing to $d$ in each coordinate. If supports are disjoint, orient the test with nonempty recipient. For every noninactive tuple a donor prime $p$ occurs whose real cyclotomic degree $(p-1)/2$ is divisible by $\ell$. This divisibility persists over the recipient field by M §5.3 (pairwise prime conductors, ground normal closure of degree prime to $\ell$, purely transcendental extension and quadratic tower). Galois equivariance makes multiplicities constant on orbits. Therefore the inactive multiplicity is $d\bmod\ell$ at every sign. All the reduced coefficients are one, giving the nonzero vacuum in the required zero combination. An empty donor gives the same contradiction directly.

For overlapping supports choose a shared index $i$. Use a tuple $a_*$ active on a bar of that index and inactive elsewhere. The active coordinate belongs to the recipient field by M p.13 since that prime occurs there. In **every** profile coordinate take
\[
 F_n(f_1,\ldots,f_n)=\prod_{j=1}^n f_j(a_*).
\]
The functions are constant on $U^n$, supported at zero charge, symmetric, Galois compatible, and have the required unit, merging and constant-term identities. The histogram puts all $d$ occurrences at $a_*$. The one-color values on indicators are integral, and that of the inactive indicator is zero already in characteristic zero. The construction works in either direction and after every common addition. One may activate all copies of the selected prime the same way to preserve permutations of identical bars. It uses only the function algebra on the allowed set, precisely as in M p.13. No assertion that the tuple is geometrically realized is required for scalar compatibility.

Equality implies $P_Z(t+a)=P_Z(t+b)$ on every nonnegative lattice point. This set is Zariski dense by successive univariate root tests. Translation gives period $a-b$ on the whole affine space. Restricting to a line parallel to this vector gives a polynomial of period one, hence constant in characteristic zero. Conversely a zero directional derivative makes every such restriction constant. This proves both implications. ∎

**Consequences.** The polynomial part always cancels common summands from the variable list. In particular, if $z+A=z+B$ in the oriented sphere monoid, every allowed degree obeys $\nu(T+A)=\nu(T+B)$ for all permitted fixed bases $T$. Indeed translate by $mz$ and interpolate in $m$ from $m\ge1$ to zero. For the concrete test $2X_i$ versus $X_i+X_j$, the entire scalar collision calculation permits equality. The polynomial test rejects it precisely if some translate distinguishes $X_i$ from $X_j$. The input papers do not supply that calculation. For a fixed polynomial of degree $D$, the gradient criterion is just a rational matrix kernel on its coefficients, or can be tested on the simplex of integer points of total degree $\le D-1$ by binomial interpolation.

As a check on the logical scope, let the abstract monoid be $\mathbb N\times(\{\infty\}\cup\mathbb N_{>0},\min)$ with addition in the first coordinate, trivial orientation involution, $E=(1,\infty)$ and $X_i=(0,i)$. Use the first coordinate as degree. This satisfies the distinct-powers conclusion, disjoint separation, and the polynomial and scalar tests above. It equates $X_i$ and $mX_i$ for all $m>0$ and has no free rank-two submonoid (equal positive first coordinates of suitable powers need not have equal minima, but adding one copy of **both** generators equalizes the minima). If a generator has first coordinate zero its powers already coincide. This model demonstrates insufficiency of the abstract statements. It makes no prediction of actual degree values on the $X_i$.

## 2. A quantitative alternative inside the actual monoid

Let $S_X$ be the submonoid generated by the $X_i$, with relations given by oriented diffeomorphism, and let $h$ be the rational rank of its **own** Grothendieck group. The distinction from the group of the ambient monoid matters. Assuming M Theorem 1.3, one of the following holds.

* If $h$ is infinite, a subsequence of the $X_i$ generates a free commutative monoid of countably infinite rank.
* If $h<\infty$, for every $k\ge2$ there are $k$ pairwise disjoint nonempty multisets of the **same size** with sums $A_1,\ldots,A_k$, and a single $W\in S_X$, such that
\[
 W+\sum_j n_j A_j=W+\Big(\sum_j n_j\Big) A_1
 \qquad(n_j\in\mathbb N).
\]
The $A_j$ can be found inside any block of $(h+1)(k-1)+1$ indices. $W$ need not be in the block. Before adding $W$, all nonempty sums with disjoint $A$-supports are distinguished by M 1.3. In particular the alternative forces arbitrarily large finite failures of cancellation, with the same stabilizing summand working for all positive powers in each such example.

**Proof.** Map to $\mathbb Q\otimes\operatorname{Gr}(S_X)$. Infinite rank gives an independent subsequence by greedy selection. Its nonnegative integer combinations are already distinguished in the vector space. For finite rank use [Sarkaria's proof of Tverberg's theorem](https://real.mtak.hu/89736/1/1712.06119v2.pdf#page=4). Here is the rational argument to specify the block size and the denominators. Append a coordinate one to each image, obtaining $v_i\in\mathbb Q^{h+1}$. Put $D=(h+1)(k-1)$. For $D+1$ indices use the classes of vectors $v_i\otimes u_j$ in $\mathbb Q^D$, where $u_1,\ldots,u_{k-1}$ are the standard basis of $\mathbb Q^{k-1}$ and $u_k$ is minus their sum. Every class has zero in its convex hull.

One can select one vector from each class with zero in their convex hull. Minimize the distance from zero to the selected convex hull over the finitely many selections. If the closest point $z$ is nonzero, it is a convex combination of selected points lying in $z\cdot x=\|z\|^2$, by the nearest point inequality. At most $D$ suffice, since an affine dependence permits varying the coefficients until one vanishes. From an unused class select a point with $z\cdot x\le0$ and keep those $D$ or fewer choices. Moving slightly from $z$ towards that point decreases the norm, a contradiction.

Take an inclusion-minimal convex representation of zero for the successful selection. Its points are affinely independent by the same elimination, so the coefficients are rational by linear algebra. Write $\lambda_i$ for these coefficients, padded by zeros, and $j(i)$ for the selections. The tensor equation says that the $k$ sums $\sum_{j(i)=j}\lambda_i v_i$ coincide. Their last coordinates are $1/k$. Rescaling by $k$ gives the required disjoint rational convex combinations.

Clear all denominators with a common multiplier. Equality in the rational group means each difference is torsion in the integral group. Multiplying all sums again by the common multiple of these finitely many orders gives equal group images without altering disjointness or equality of sizes. The defining relation of group completion now gives $W_j+A_j=W_j+A_1$ in $S_X$. Set $W=\sum_{j>1}W_j$. Each equality retains $W$ after replacing one copy of $A_j$, so induction proves the formula with this single $W$. Disjoint separation proves the claimed distinctions before addition. ∎

**Uniform version.** For each fixed finite block $B$ there is a single $W_B\in S_X$ such that for **all** pairs of multisets $u,v$ on the block,
\[
 W_B+X(u)=W_B+X(v)
 \ \Longleftrightarrow\
 [X(u)]=[X(v)]\text{ in }\operatorname{Gr}(S_X).
\]
In particular $W_B$ can be fixed before choosing any Tverberg partitions or clearing their denominators.

To prove this, consider the nonzero pairs $(u,v)$ with the indicated integral equality. The coordinatewise minimal pairs are finite. Indeed every infinite sequence of nonnegative integer vectors has an infinite coordinatewise nondecreasing subsequence, by successively extracting a constant or increasing subsequence in each coordinate. Every pair is a sum of minimal ones since subtracting a dominated pair preserves the integral equality and decreases total size. Take $W_B$ to be the sum of group-completion witnesses for the minimal pairs. This one summand allows every replacement, one at a time. The converse follows by passing to the group. ∎

There is a corresponding exact boundary for the class of **all** functions $S_X\to\mathbb Q$ polynomial on each finitely generated list of translates. Two elements agree under every such function if and only if they have the same rationalized group image. Indeed after clearing torsion and cancelling the common witness by the tail argument in §1, every translated polynomial has a positive multiple of the proposed period. Restriction to a rational line divides out this multiple. Conversely a rational linear functional on the group tensored with $\mathbb Q$ separates unequal images, and is already additive on $S_X$. This assertion uses all such functions. There is no proof here that any prescribed collection of monopole degrees realizes these linear separators.

The alternative works also with the disjoint-block sequence of M 1.2, with unoriented separation **before** stabilization and oriented equality after. Passing to compact punctures preserves the entire statement. As in M Corollary 2.2, capping and puncturing invert one another because a boundary diffeomorphism of $S^3$ extends over the cap and coordinate balls are isotopic. The usual unmarked boundary monoid therefore does not provide an independent cancellation principle.

## 3. Orientation test

Let $E$ be the clean sphere of Y 10.3. Under D 4.1, the two rays of $E,-E$ in the rationalized ambient group are either independent, equal, or opposite. Indeed $E$ has nonzero group image by polynomial cancellation and $\nu(E)\ne\nu(0)$. The involution interchanges the two rays' generators. A proportionality factor must square to one. In the independent case the pair freely generates. In the equal case all translated degrees are unchanged by interchanging one copy of $E$ and $-E$. In the opposite case all translated degrees are unchanged by adding $E+(-E)$. To justify each last assertion, clear torsion, use group completion and polynomial cancellation, and divide the period by the nonzero integer multiplier using the line argument in §1. In particular one distinguishing translate in **each** test proves independence. A nonzero value at $E$ alone does not decide either comparison. [Orientation §§1–3](Orientation.md) supplies the first test via the reversed geometric limit. Section 4 there supplies the second test by the [low-energy word formula](../2-degrees/Affine.md), which uses D's finite diagrams without strengthening the fixed-locus perturbations.

[Independent checks](check.py) · [Run](run.log) · [Prior work](../sources/Survey.md)
