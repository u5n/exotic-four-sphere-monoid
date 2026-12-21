# An affine range without additional equivariant perturbations

**Theorem relative to D's finite-diagram construction.** Work on the original domain of [D Theorem 4.1](../sources/Anchors.md). Write
\[
 R(P)=\max(0,-Y(P))^2,\quad L(P)=\left\lfloor\frac{3R(P)}{128\pi^2}\right\rfloor,\quad
 s(q)=\sum_i q_i,\quad n(q)=\sum_i\max(0,-q_i).
\]
There is a simultaneous monopole degree $\nu$ as in D with the following property. Let $M$ be a base in this domain and $Z_1,\ldots,Z_k$ oriented homotopy spheres. If **every individual piece**, including $M$, satisfies
\[
                         R(P)<512\pi^2/3 ,
\]
then the polynomial on $M+\sum n_i Z_i$ is affine. In particular, for any word of homotopy spheres obeying this bound,
\[
                   \nu(P_1+\cdots+P_h)=\sum_{j=1}^h\nu(P_j).
\]
There is no restriction on the energy of the resulting sum. The inequality on each generator is strict. The degree need not be unique outside the clean locus.

The proof uses the construction in D §§5–12, including its existing perturbations on comparison problems. It changes the allowed **decorations** on chosen single problems. An energy estimate on their original solutions supplies the required stabilizer condition before any perturbation. This avoids removing any new orbit type. The [separate perturbation argument](Perturbation.md) concerns larger energies and is unnecessary for the theorem or the [rank-two embedding](../3-monoid/Orientation.md).

## 1. The cost of a circle in two gauge factors

Use D (3.1)–(3.4), pp.7–8, and distinguish the spin doublet $0$ from the three **gauge** doublets $A,B,C$. For any $i=A,B,C$, let $K_i=G_i\times G_D$ inside $G$, with identity in the other factors. The following is an intersection condition on a stabilizer $H$,
\[
                H\cap K_i\text{ is finite for every }i.
                \tag{A}
\]
No finiteness of the projection of $H$ to a pair is intended.

**Pointwise lemma.** If a nonzero real spinor is fixed by a circle in some $K_i$, then
\[
                           |\mu(\psi)|^2\ge |\psi|^4/4 .
\]

**Proof.** Normalize to a unit tensor $\Psi$. Conjugate the circle into a maximal torus and express its weights on $U_i$ as $\pm a$, and on the complexified real triplet as $2d,0,-2d$. The other doublets have zero weight. The numbers $a,d$ are not both zero.

* If $d=0$, no nonzero fixed tensor exists.
* If $a=0$, the triplet is confined to the zero-weight axis. Thus $p=\operatorname{tr}\rho_D^2=1$ and D (3.4) gives $8|\mu|^2\ge3$.
* Otherwise the only possible resonance is $|a|=2|d|$. The joint support on $U_i\otimes D$ lies in the span of two product weight vectors. The eigenvalues of a unit Hermitian doublet generator and the corresponding Hermitian triplet generator on these vectors can be chosen as $(1,-2)$ and $(-1,2)$. Hence $\rho_D$ has rank at most two and $p\ge1/2$. The product of the two generators acts by $-2$ on the whole support, so $d_i\ge4$. Indeed these generators are unit combinations in the respective $\sigma_h$ and $Z_{ab}$ bases of D, and $d_i$ sums the squares of all corresponding expectations. By [D-purity L77–130](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-purity.tex#L77-L130),
\[
             8|\mu|^2=4p-1+(3d_0+d_A+d_B+d_C)/4\ge2 .
\]

Homogeneity gives the claim, also at zero. ∎

The estimate uses the mixed correlation, even though $d_i$ with $i\ne0$ does not enter D (3.2) directly. A rank-two triplet estimate alone gives only $1/8$, which is insufficient. The constant $1/4$ is attained in the resonant weight space, as checked by an explicit real tensor in [affine.py](affine.py).

## 2. Apply the bound before stabilizing

Use the test of [Energy §1](Energy.md). Given $R(P)<256\pi^2$, choose a completion with two flat balls and
\[
 \int (R^-)^2 < \min\{256\pi^2,(L(P)+1)128\pi^2/3\}.
\]
Here $R^-$ denotes negative scalar curvature, whereas $R(P)$ is the invariant above. Take $B=0$ and cut $f$ from one to zero within the flat balls. The conditions on a cylindrical problem are imposed **after** the conformal change in D §5.1. The solution and charge correspondence with the completion is given there. See [D-trees L12–65](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-trees.tex#L12-L65) and [D-trees L127–161](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-trees.tex#L127-L161). In particular gauge symmetries on the framed problem are parallel automorphisms on the completion.

On any solution satisfying $|\mu(\psi)|^2\ge b|\psi|^4$ everywhere for a constant $b>0$, put $v=|\psi|^2$ and $a=R^-$. The unmodified completed Dirac identity and $F^+=f\mu$ imply
\[
\begin{aligned}
 4\pi^2 n(q)&\le\|F^+\|_2^2\le\int f|\mu|^2\\
 &=-\tfrac18\int R_g v-\tfrac12\|\nabla_A\psi\|_2^2-\int f|\mu|^2\\
 &\le\int_{\{f=1\}}(av/8-bv^2)\le\frac{1}{256b}\int a^2 .
\end{aligned}
\]
The first step adds D (2.3) only over negative coordinates. The middle inequality uses flatness wherever $f\ne1$ and $0\le f\le1$. The last maximum is attained at $v=a/(16b)$.

For $b=1/24$ this gives $n(q)\le L(P)$. Now suppose $n(q)>0$ and (A) fails on an unbroken single problem, possibly marked. The compact Lie group $H\cap K_i$ then contains a circle. Its action transports to every point by factorwise conjugation, since a stabilizer acts by a parallel automorphism. This remains a nontrivial circle in $K_i$ and fixes the spinor there. The pointwise lemma permits $b=1/4$, which gives
\[
                        4\pi^2\le\|F^+\|_2^2
                        \le\frac1{64}\int a^2<4\pi^2 .
\]
Thus (A) holds whenever **any coordinate is negative**, independently of the sum and all final mark weights. Zero spinor cannot give a negative charge either.

Each tree for a fixed single problem has one main vertex. Other vertices have componentwise nonnegative charges. Passing to that vertex decreases the charge componentwise, so a negative coordinate persists. Restoring an insertion as a weighted mark also preserves this implication, because the charge excludes final mark weights. This covers even nonsmoothable trees included in D §5.4. Stabilizers propagate through the distinguished chain by conjugation, as in [D-remove L36–62](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-remove.tex#L36-L62). Since each $K_i$ is normal, (A) passes from the main vertex to the tree. A violation of D Lemma 9.1(2) would have negative augmented sum, hence a negative coordinate, and an infinite intersection with $G_D\subset K_i$. It is therefore already excluded.

In the construction of D Lemma 9.1, order the selected single problems and their marked factors before paths and stretches. They require **no** fixed-locus correction. Cylinders and insertions add no negative charges and need none. Use separate copies for D Lemma 12.1, clean prescriptions and cyclic computations, joined by paths as in D p.55. Subsequent relative corrections on later problems leave the earlier problems fixed. Auxiliary parameters for integration in D §8 are still needed. We impose open conditions near the original compact solution sets and shrink the germs as in D §8.1. The energy bound was used only at original solutions.

## 3. From geometric isotropy to the product target

The following details matter because D Theorem 4.1 alone asserts polynomiality without a usable degree bound.

**Why the original two tests alone are insufficient.** At $q=(-1,-1,0,0)$ consider the subgroup with trivial $A,B$ projections and a circle of weights $(2,1)$ in $C,D$. Its intersection with $G_D$ is finite, so it satisfies the two conditions of D Lemma 9.1 at this charge. It is still infinite. This is a subgroup example, without a claim that the subgroup occurs on a solution. The strengthened open condition excludes it.

**Decoration extension.** On a chosen single problem require (A) of the stabilizer of the tag $\tau(t)$ at generic real $t$ for every coefficient with $n(q)>0$, in addition to D's conditions. For each $i$ this says that the linear map $\mathfrak k_i\to V$, $X\mapsto X\tau(t)$, is injective. The map has six columns. Nonvanishing of a maximal minor at one value of $t$ implies generic nonvanishing since entries are polynomial. This is open in the coefficients. A finite intersection of these conditions remains open. By D Lemma 10.1, [D-corr L56–161](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-corr.tex#L56-L161), at an interior solution one can take a constant tag with exactly the geometric stabilizer. Its orbit extension and averaging approximate the chosen value, so the extra strict minor conditions persist. Local contributions in separate summands intersect stabilizers. At through faces, away from finitely many values of $t$, each nonzero quaternion transport is a positive scalar times a unit. In the separate tensor summands this only rescales vectors and conjugates their stabilizers. At point faces the marked parent alone suffices by the charge argument of §2. Thus all prescribed faces satisfy the extra conditions. Use D's same extension from the faces and finitely many interior summands. On paths and stretches only the original conditions apply, with these endpoint tags included by padding.

**Lift of the individual cycles.** In D Proposition 11.3, [D-cohom L209–307](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-cohom.tex#L209-L307), the representative of $C_{P,q}$ is $(U^{-1}\Phi_P U)_q$. Every contributing $\Phi$ term has $q'\le q$ and the other factors are transports alone. Therefore $n(q)\le L(P)$ on the support, and when $n(q)>0$ the representative takes values in the smaller open defined above. Each composition is defined there on its entire product of input opens. These are closed currents even in the smaller open. Indeed their differentials vanish after inclusion by D Proposition 11.3. Pushforward by open inclusion is injective **on currents**, since in each test degree the support is compact and one may cut off an output-invariant test near it and extend by zero. This is the argument in [D-app L123–135](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-app.tex#L123-L135). No injectivity on cohomology or invariance of the lifts along paths is needed. Send the lifts to the original spaces when comparing endpoints. Enlargements, disjoint tag copies and zero padding preserve the conditions.

**Forgetting positions.** Fix a charge decomposition of $q_*$ in a word of these singles. Retain positions witnessing a negative coordinate in **two distinct** factors among $A,B,C$. One position may witness both. At generic $t$ their common transported stabilizer has finite projection to those two factors by D Lemma 9.1(1) encoded in the tags. Its identity component is therefore contained in the remaining $K_i$. Condition (A) on even one retained negative witness makes that component trivial. A closed subgroup of a compact Lie group of dimension zero is finite. An input stabilizer after quotienting by the output group fixes the polynomial tag and hence its generic evaluation, so this proves local freeness.

More precisely first multiply on the lifted input opens into the original $q_*$ target restricted by finiteness of the generic stabilizer of the retained direct summands. That target maps by inclusion to the original one and by projection to the space of all transports and retained tags with finite generic stabilizer. The latter space needs no charge condition. All three quotients have locally free input action. D Lemma 11.1(3), [D-cohom L11–39](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-cohom.tex#L11-L39), makes both maps preserve evaluation in degree $-12$. The product has this degree since $I(q_*)=12$.

After projection the map on the entire product depends on position $j$ through $p_j$ alone if its tag was omitted. Indeed the output transport is $\prod p_j$ in order, and a retained tag at $k$ contributes $(\prod_{j<k} p_j)\tau_k$. It is a map on the full product of retained opens and omitted transport spaces, by the preceding stabilizer argument. Pulling back tests and applying the currents from last to first therefore factors the scalar through forgetting at each omitted position, exactly as in [D-app L181–222](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-app.tex#L181-L222). Basicness and the graded Leibniz rule in D §10.2 give a multilinear operation on cohomology. No intervening partial product needs a free action. In particular, **omitting any negative-coordinate position makes the scalar zero**, by D Lemma 12.1 applied after inclusion of that factor into its original space.

## 4. The only surviving terms

For each position $j$ put $B_j=\{i\in\{A,B,C\}:q_{j,i}<0\}$. Their union is all three letters. If some $B_j$ has size at least two, retain just $j$. Every other position must be componentwise nonnegative for a nonzero contribution. Otherwise each $B_j$ has at most one letter. Retaining a witness of $A$ and one of $B$ omits a negative $C$ position and gives zero. This also handles extra positions negative only in $D$.

Consequently a nonzero decomposition has a single position $j$ with a negative coordinate, and $q_j\le q_*$. For the range of the theorem, $n(q_j)\le3$. Since $n(q_*)=3$ and $q_*$ has no positive coordinate, $q_j=q_*$ and **all other charges are zero**. This avoids both a separate bottom-charge perturbation and a special argument about $q_D$.

For a word of spheres, retain this one tag and use D Lemma 12.1 to replace each other factor by the transport unit at zero charge. This use of the lemma takes place in the ordinary transport spaces, where it was proved on a separate copy. The unit law is D pp.44–45. Each of the $h$ placements therefore contributes $\mathrm{ev}(C_{P_j,q_*})$ and multiplication by eight gives the stated word formula. The empty word has value zero on the round sphere.

For a general base and $r\ge2$ difference positions use
\[
        8\,\mathrm{ev}\left[
                C_M\prod_{i=1}^r(C_{Z_{j_i}}-C_{S^4})
                    \right]_{q_*}
\]
as in D Proposition 12.2. At least one difference position is omitted at charge zero. It gives $1-1=0$. This argument uses no assertion about the zero coefficient of the general base. It also proves the following useful bound when all pieces have $R(P)<256\pi^2$. Put $L=\max_P L(P)$. If $L<3$ no term survives. Otherwise a nonzero mixed difference has $r\le L-2$, since all but at most one of the difference positions have nonnegative coordinates of sum at least one, giving $-3\ge-L+r-1$.

**Simultaneity.** Impose these word equations and mixed-difference vanishings together with D's original linear requirements, as in [D-app L310–351](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-app.tex#L310-L351). Each finite subsystem is realized on one finite diagram using the chosen singles, common cylinder series and separate comparison copies. D p.51 bounds all required charge rectangles. Values for repeated oriented diffeomorphism types agree by the original path comparisons. A rational relation between left sides uses only a finite subsystem, hence forces the same relation on the rational right sides. Extend the resulting functional on their span in the free rational vector space. Newton expansion gives the asserted affine polynomials. These choices can also impose the bounds of [Energy](Energy.md). ∎

For an eligible positive-scalar-curvature cyclic base $M$ and Y's sphere $E$, D 4.1(3) gives the value at one and D 4.2 the vanishing constant. Thus for $m\ge1$,
\[
 \nu(M\#mE)=m\,\eta_M\,\nu(E)\ne0,\qquad Y(M\#mE)\le-8\sqrt2\pi.
\]
The factor $\eta_M$ is odd, and $\eta_{S^4}=1$. No equality of Yamabe invariants at higher multiplicity is claimed.

[Lean statement map](../4-lean/README.md) · [Exact checks](affine.py) · [Run](affine.log) · [Independent route using the fixed index](Perturbation.md) · [Source survey](../sources/Survey.md)
