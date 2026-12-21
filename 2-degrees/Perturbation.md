# Fixed loci at nonpositive augmented sum

**Independent route, with an additional analytic dependency.** This is an extension of the proof of D Lemma 9.1. It uses D's fixed-locus reductions, equivariant thick sources, relative extension, compactness and recentering exactly as on pp.38–42. It is more demanding than the [energy proof](Affine.md) of the rank-two result, which does not use any part of this extension.

**Claim under those inputs.** On the original odd-order domain one can impose total degree at most $L-2$ for all tuples with maximum $L=\max L(P)\ge3$, and zero polynomial for $L<3$, with $L(P)$ as in [Energy](Energy.md). There is no upper bound on $L$ in this version. The borderline improvement over the earlier $L-1$ argument uses the incoming frame action at index zero.

## 1. Precisely which strata are removed

On designated **single** problems, including their marked factors, write $q$ for charge excluding final marks and $w$ for the sum of their weight vectors. Add the requirement
\[
 n(q)>0,\quad s(q)+s(w)\le0
 \quad\Longrightarrow\quad
 H\cap (G_i\times G_D)\text{ finite for all }i=A,B,C .
 \tag{P}
\]
In particular the trivial flat point at $q=0$ is outside this requirement. Use unmodified conditions for paths and stretches. Separate copies joined by paths prevent conflict with prescribed endpoints and the zero-charge calculation of D Lemma 12.1. If using the energy proof at the same time, each of its low-energy singles already satisfies (P).

At a point face the new parent charge decreases componentwise and the restored mark preserves the augmented sum. At a through break of a single problem there is only **one** main vertex. After collapsing point insertions, subtracting the cylinder charges and their mark weights cannot increase the augmented sum, and a negative coordinate persists on the main factor. Thus the same main factor meets both hypotheses. Its stabilizer bound passes to the total tree by transport and normality in $G$. This also applies to a ghost with marks. We do not infer that two separate witnesses land on the same factor of a stretch. The latter inference would be false in general.

## 2. Compute the index for the whole stabilizer

At an unbroken violation choose a circle in $H\cap (G_i\times G_D)$ with weights $a,d$. Use $m$ for the number of marks. Then $s(w)\ge m$ and $s(q)\le-m$. Centrality in each nonzero-charge factor follows by the parallel splitting argument in [D-remove L36–56](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-remove.tex#L36-L56), which holds for configurations fixed by frame changes even after new equivariant sources have been added.

Let $r$ be the complex rank of the **whole** $H$-fixed part of the coefficient representation $W$, excluding the spin bundle. The circle provides an upper bound, through the six labeled weights $\pm a+\{2d,0,-2d\}$ of multiplicity four.

* If $d\ne0$ then $q_D=0$. At most two labeled weights vanish, hence $r\le8$. In a nonzero-charge factor the fixed ASD symbol is unchanged. In a zero-charge factor the fixed adjoint bundle has zero Pontryagin number, since it is the whole adjoint bundle or has rank at most one. The fixed ASD index $8s(q)-\dim\mathfrak g^H$ thus becomes $8s(q)$ after adding the incoming frame. The fixed Dirac index is $-(r/2)s(q)$. Indeed each nonzero-charge factor acts through $r/2$ doublets on the fixed coefficient space, since it commutes with $H$ and the whole representation restricts to doublets. Zero-charge factors contribute zero by the reduction to centralizers and rational characteristic-class calculation of [D-remove L70–120](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-remove.tex#L70-L120). The fixed subbundle is quaternionic and the real Dirac index is the complex index of the complexification.
* If $d=0$, the nonzero $a$ leaves no fixed coefficient. Thus $r=0$ and the Dirac index is zero, even if $q_D\ne0$. A doublet formula for a nonzero-charge triplet would be invalid.

The marked fixed index for these **singles** in either case is
\[
              I_H=(8-r/2)s(q)+4m\le0 .
\]
It is at most $-4$ if the augmented sum is negative. There is no path parameter. The argument does not require a negative index for the ambient problem.

## 3. The borderline index and relative choices

The forbidden property is upward closed in stabilizers and invariant under conjugation. Only finitely many conjugacy classes occur by the holonomy and transported-spinor argument in [D-remove L122–156](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-remove.tex#L122-L156). For each forbidden type, containing a conjugate of its representative is closed by compactness of $G$ and continuity of the action. The finite union is closed, so after treating the proper faces its intersection with the compact zero set lies in the interior. This argument does not enumerate circle slopes.

Remove maximal remaining forbidden types first. For a representative $H$, every current $H$-fixed solution has stabilizer precisely $H$. Otherwise a strictly larger forbidden type would still occur. A compact Lie subgroup contained in its conjugate with the same dimension and number of components is equal to it. On an interior slice take the variations in [D-remove L157–187](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-remove.tex#L157-L187). Concretely, projection by averaging over $H$ takes spanning thick columns to a spanning set in the fixed cokernel. Extend fixed values by a localized cutoff and average over $G$ as in D, which gives arbitrarily close values at the orbit. Compactness then gives a finite parameter space $\mathbb R^b$ with **trivial** group action, with the universal fixed equation transverse near the current fixed zero set. Ordered marks introduce no stabilizer by permutation. In the stabilized chart this is transversality to setting the auxiliary parameters to zero. The universal fixed zero space has dimension $b+I_H$.

If $I_H<0$ the projection to the variations misses generic parameters. If $I_H=0$, choose a regular value of this projection. The fixed fibers near the compact set are then discrete by the regular value theorem. This use of Sard needs only $C^1$ since source and target have the same dimension. The choices may be made on finitely many local charts covering the compact set. Equivalently take the intersection of their full-measure sets of regular values.

**Why a discrete fiber is empty.** Pick $j$ with $q_j<0$. The entire incoming $G_j\simeq SU(2)$ commutes with $H$ because the projection of $H$ to that factor is central. It therefore acts on the $H$-fixed solutions at each fixed parameter. The variations are equivariant sections and the chosen parameters do not transform. At any such solution the projected stabilizer in factor $j$ is still central, so the connected orbit through it is nonconstant and contains other fixed solutions arbitrarily close to the point. This contradicts discreteness. Only the local orbit near the point is needed. In particular this argument is made **before** quotienting the incoming frame and after setting auxiliary parameters to zero. An index of zero by itself would not exclude any solutions.

For the relative step, extend the whole parameter family to the later problems before selection, using D Lemma 8.1. Support it away from the treated faces and protected components. Shrink parameters on the finite relatively compact neighborhoods of §8.1. Otherwise a sequence of escaping fixed solutions at parameters tending to zero would limit to a current fixed point outside the neighborhoods, contradicting the cover. The same compactness and closedness preserve the previously excluded types. The recentering argument of [D-remove L188–317](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-remove.tex#L188-L317) freezes the source, adjoins free thick sources and imposes the source formula by a compact derivative at equation order. On fixed spaces this derivative remains compact. Taking invariants for the compact group is exact by averaging and the symbol and frame index are unchanged. Extra differentiability can be reserved in advance because the number of types and faces is finite. Thus the same reductions can be used after each selection. This step uses D's analytical construction as an input. No new perturbation is performed on the comparison paths beyond D's original requirements.

## 4. Passage to the degree bound

Apply the decoration and projection proof of [Affine §3](Affine.md) only under (P). The six-column condition is the same, and the face test was proved in §1. In the conjugated coefficient an earlier charge $q'\le q$ still has a negative coordinate and nonpositive sum whenever $q$ does. Thus these particular current lifts have (A). In a product it now suffices to retain a position with (P) and witnesses for two different negative coordinates among $A,B,C$. The witness positions themselves need not have (P).

At total $q_*$ at least one position has negative sum. Call a position relevant if it has a negative coordinate and nonpositive sum. If two or more are relevant, delete any one. Another still has (P). If at least two letters among $A,B,C$ have negative witnesses left, project away the deleted position, killing the scalar by D 12.1. Hence each relevant position must uniquely witness at least two letters. Two such disjoint subsets cannot fit into three. Thus exactly one position is relevant and it has negative sum.

A zero-charge difference position can be omitted while retaining every witness. Its forgotten coefficient is zero. Consequently every position other than the sole relevant one has nonnegative sum, and every other **difference** position has strictly positive sum. The energy tests still have $s(q)\ge-L$ by [Energy §1](Energy.md), since all perturbations take place in germs and conjugation adds only nonnegative charges. At difference order $r$ one obtains
\[
                        -3\ge -L+\max(0,r-1).
\]
This excludes even order zero if $L<3$, and gives $r\le L-2$ otherwise. Impose these equations by D §12.4 as in [Affine §4](Affine.md). ∎

**Fallback and scope.** Using only strictly negative augmented sums removes the index-zero step. The same deletion shows only one position has negative sum. At most one further position of sum zero with a negative coordinate can survive, because deleting any such position still leaves the negative-sum witness and hence requires two unique letters. This gives $r\le L-1$ when $L\ge3$. Neither unrestricted-energy estimate is used to separate the two orientations.

[Exact index and witness checks](affine.py) · [Run](affine.log) · [Original construction](../sources/Anchors.md)
