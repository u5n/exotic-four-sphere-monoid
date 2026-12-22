# Proof transport ledger for the lifted problem

This is a dependency audit of the December 4 text. It gives the changes needed to use its **proofs**. D Theorem 4.1 [D-thm.tex:30-51] as printed would not justify a single even example. The arguments here take the underlying analytic results used in D in their stated local settings. They do not purport to reprove Uhlenbeck compactness, elliptic estimates or all of D independently.

## Source key

The version is [OpenAI math, 25d68c0, scope](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/381.md). D denotes [Polynomial monopole degrees](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build). Y denotes [The exact Yamabe invariant](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/build) and uses the file prefix E. M denotes [The connected-sum monoid](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/build). Ranges are inclusive in the prefixed TeX files of the local mirror. The [checker](scripts/check.py) compares the LF-normalized Git blob identifiers and line counts for all 48 files with the frozen receipt. The output [line index](logs/anchors.tsv) resolves the citations in these notes. Unnumbered proof steps below are identified by their section or surrounding numbered result.

## Where oddness actually enters

* D §2.1 [D-eq.tex:20-34] uses mod-two vanishing for the spin structure, bundle lifts and automorphism lifts. Replace the objects and morphisms at the start. A spin structure is given and all principal bundles and transformations are for $G=SU(2)^4$. Denote the ineffective center by $K_0$ to avoid confusion with the point-joining group in §5.4. Only the unframed effective quotient divides out $K_0$.
* D §2.3 [D-eq.tex:96-138], specifically lines 108–117, uses odd $H^3$ to localize a gauge transformation. Replace this proof by the even-index argument in [Track 2, E1](track2_unconditional_even_h1.md). Keep D §2.2 [D-eq.tex:60-94] literally with actual $G$-bundles.
* Within §§5–11 the order assumption is **inherited**. The potentially false inferences are automatic spin lifting of arbitrary oriented diffeomorphisms, replacing lifted transformations by effective ones, and determinant invariance from the original reduction. The word “odd” in [D-corr.tex:330-347], [D-corr.tex:383-402] and [D-cohom.tex:236-246] concerns degrees. Simple connectivity in [D-faces.tex:99-116] concerns a band. In [D-trees.tex:201-211] it concerns an annulus. Neither statement concerns the main manifold.
* D §12 also requires care. Lemma 12.1 [D-app.tex:39-135] assumes a homotopy sphere for the unit. Section 12.3 [D-app.tex:230-308] uses finite cyclicity and oddness in lines 267–308. E3–E5 supply the replacements. The first assertion of Lemma 12.1 needs neither hypothesis.

## I. Puncturing, paths and the comparison group

| D interval | Dependency and replacement |
|---|---|
| §5.1 [D-trees.tex:1-51] | Use $G$ gauges on the round end. A flat bundle on $S^3$ has global parallel frames. ASD removal and the Dirac weight $3/2$ are local. The changed spin structure is fixed on the completion. Its restriction to the end is the bounding one. |
| §5.1 [D-trees.tex:52-70] | Complete the bundle with its end frames. Evaluation at finitely many distinct points is onto by supported transformations using paths in $G$. A parallel section of the automorphism bundle is determined by one value. Thus framing kills every automorphism, although $K_0$ still fixes the one-frame solution class under frame change. The dimension added is 12. |
| §5.1 [D-trees.tex:71-95] | In lines 83–89 require a spin diffeomorphism. Moving ordered oriented balls by ambient isotopy preserves the spin class. A loop of rotations at one ball, extended by isotopy, changes the lift sign there. The time-one map can change on the annulus. No assertion that a lift of a fixed map can be signed independently at two points is needed. The spin structures on the two summands determine the sum by Mayer–Vietoris. |
| §5.2 [D-trees.tex:96-124] | The maximum estimate uses D Theorem 3.1 [D-purity.tex:51-60], compact lower-order support and the scalar condition. The cylinder contributes no support. Each Chern–Weil number is integral for the lifted bundle. |
| §5.3 Proposition 5.1 [D-trees.tex:125-181] | Use the lifted clean endpoint, on the quotient by actual transformations modulo $K_0$. The normal-ball cutoff, elliptic estimates, spinor bound and lower charge rectangle use no global lift. |
| Proposition 5.1 [D-trees.tex:182-236] | Perform Coulomb extraction in $G$, patch $G$ transitions and remove point singularities as detailed below. Lost ASD charge is integral and nonnegative in each factor. |
| Proposition 5.1 [D-trees.tex:237-253] | Cleanness rules out charge loss and supplies a compact free effective quotient at the surviving charge. The local group is free there after dividing the kernel. A sequence of extra stabilizers would converge to one in a free slice, which excludes the sequence. The small continuation identifies the oriented counts. |

**Patching check.** Take a good cover on a compact exhaustion off the finitely many concentration points. Trivialize the actual bundle and apply the local small-curvature gauges in the connected compact group $G$. On overlaps the gauge equation for transition functions is first order with bounded group values. The strong interior $W^{1,p}$ estimates for the forms, $2<p<4$, give convergence after extraction in $W^{2,p}$ on smaller overlaps, hence in $C^0$. One can first extract uniformly by the first-order equation and then differentiate it for strong convergence. Transition products are exactly the identity before passage to the limit, hence after it. Close cocycles can be identified on the smaller compact set by averaging local identifications with a partition and projecting in an equivariant tubular neighborhood of $G$ in matrices. This gives bundle maps in $G$. Diagonal extraction gives the usual compact-exhaustion convergence. There is no inference that a map on the whole thick piece into $G/K_0$ lifts.

Over a deleted ball a transition to a removable gauge is an actual map on a spherical annulus. Its degree in $\pi_3(G)=\mathbb Z^4$ records the clutching. A lift on that annulus, if starting from local effective notation, exists since $H^1(S^3;K_0)=0$. A change by a constant kernel element does not change degree. Closing gives a $G$-bundle classified by its charges since $BG$ is 3-connected with fourth homotopy group $\mathbb Z^4$. Specifying point frames does not change that classification. Distinct flat central holonomies may live on this same topological bundle.

## II. Compactification and Lemma 6.1

| D interval | Dependency and replacement |
|---|---|
| §5.4 [D-trees.tex:254-311] | The round compactifications of insertions and autonomous cylinders have their fixed spin structures. Charge and ghost stability use the same nonnegative lattice and final mark convention. |
| §5.4 [D-trees.tex:312-328] | At a through join use the full outgoing $G$ torsor of the parent and the framed child. At a point use $G\times\mathrm{Spin}(4)$, called $K$ in this paragraph of D. This is not $K_0$. |
| §5.4 [D-trees.tex:329-427] | The normalized faces, absence of ghost symmetries and finite partial order use only stability, addition of charge and one-frame rigidity. Retain the role labels even for diffeomorphic completions. |
| §5.5 [D-compact.tex:1-85] | Spin axes and local frames are part of the data. Compact convergence uses the preceding cocycle argument on the thick pieces. No global parallel frame is chosen on a main piece. |
| §5.5 [D-compact.tex:86-119] | Integer ambiguity of the lifted Chern–Simons function on each gap follows from $\pi_3 SU(2)$ and the normalization in D §2.2 [D-eq.tex:67-71]. Flat limiting values do not accumulate a fractional charge. |
| §5.5 [D-compact.tex:120-183] | Point extraction, annular energy and scale choices are made in spin and gauge boxes. The angular slice is $S^3$ in each box. |
| §5.5 [D-compact.tex:184-215] | Compare two actual convergences by the gauge equation in $G$. Limit changes on compact sets obey the actual transition laws and the matched frames. Pass to subsequences also for any discrete choices. |
| Lemma 6.1 [D-local.tex:1-158] | Mixed boundary problem on a fixed round slice. The Lie algebra, the real spinor representation and the autonomous operator are unchanged. The spectral splitting, norms and right inverses are literally those of D in an identified box. |
| Lemma 6.1 [D-local.tex:159-261] | Inverse-length estimates differentiate the same operator with the same small boundary data. The residual constant changes are in $G$. |
| Lemma 6.1 [D-local.tex:262-324] | Take full lifted slices and divide boundary frames by simultaneous constants. An automorphism fixing the incoming frame is trivial on the first vertex and then inductively on the entire tree. The gauge equation gives local properness by the same compact extraction. Collar extensions and recovery of smoothness are local. |
| Lemma 6.1 [D-local.tex:325-399] | Completion compares infinitesimal gauges in $\operatorname{ad}P$. The only asymptotic constants are the frame variables. The kernel, range and thick-column arguments use the same elliptic symbols on the completion. |
| Lemma 6.1 [D-local.tex:400-570] | The chart construction, changes of normalization and overlap uniqueness use the matched box convergence just proved. Constant spin signs are fixed in local axes. The single index is $I(q)$, with $4m$ for marks, one for a path and the original translation and dilation subtractions. |
| Lemma 6.1 [D-local.tex:571-685] | Local Neumann slices, observations, changes of coordinates and elimination of the free thick source use only bundle boxes, the one-frame slice and the Fredholm complement. The derivative loss is unchanged. |

**No covering multiplicity at a seam.** A pair of frames represents an actual identification modulo simultaneous $G$. The identification can vary through all of $G$. Kernel changes on one side either change that frame parameter or are already realized by a vertex automorphism. In a tree one can adjust constant central choices recursively from the root. In cohomological terms $H^1$ of the graph vanishes. The $H^1(X;K_0)$ on each main piece, in contrast, is retained. A neck may carry nontrivial clutching degree, already included in the completed charges. This argument does not identify two thick-piece lifts by an effective gauge transformation.

## III. Orientations and stabilization

| D interval | Dependency and replacement |
|---|---|
| Lemma 7.1 [D-orient.tex:1-64] | Use E1 for orientability of the determinant over the actual quotient. Add $\mathfrak g$ once for the incoming frame. At zero the normalization uses the acyclic framed trivial ASD operator and quaternionic spin Dirac orientations. Here $b_1=b^+=0$ is enough. |
| Lemma 7.1 [D-orient.tex:65-111] | Through product with columns uses the same stabilized kernel sequences in Lemma 6.1, with matching oriented copies of $\mathfrak g$. |
| Lemma 7.1 [D-orient.tex:112-167] | For test fields with flat tails, the auxiliary frames allow freezing sources. In lines 158–162 uniqueness is of the completed framed topological $G$-bundle at a fixed charge, not uniqueness of a lift of a prescribed effective connection. Tail trivializations extending to the added points can be matched by collar adjustment. |
| Lemma 7.1 [D-orient.tex:168-205] | Two-stage continuation uses the same open corner. Inversion has sign $(-1)^{12}=1$. Isotopies lift, and a spin sign is the action on fields of $-1$ in one of the first three factors. It has determinant sign $+1$ by E1. |
| Lemma 7.1 [D-orient.tex:206-252] | Make the four choices on the standard sphere once. Ball replacement transfers them to every spin type. Naturality is for spin diffeomorphisms. E2 checks the separate comparison under a change of spin structure. Point-face orientation signs will be immaterial. |
| Lemma 8.1 [D-faces.tex:1-65] | Stabilization uses even oriented auxiliary spaces, full compact frame groups and invariant principal connections. Inactive parameters integrate to one. |
| Lemma 8.1 [D-faces.tex:66-173] | The simply connected object in the propagation of near-constant transition functions is the fixed short band. The same estimates hold on its good cover in $G$. Do not propagate over an arbitrary main-piece loop. |
| Lemma 8.1 [D-faces.tex:174-297] | Breaking a neck, normalization of spin axes, extensions and averaging take place in the same boxes and compact groups as before. |
| Lemma 8.1 [D-faces.tex:298-438] | Lists and their margins travel with actual frames. Successive association is functorial. Finite representation approximation, projection and continuation of the orientation use the compact actions. A noneffective action is allowed. |
| Lemma 8.1 [D-faces.tex:439-504] | Surjectivity is open in each reduction. Thick columns and finite-dimensional compact averaging supply the interior additions. The shrinking and radii argument uses the compact spaces and finite order of II. |

## IV. Fixed loci

D Lemma 9.1 [D-remove.tex:1-69] uses parallel automorphisms of *actual* configurations. A noncentral projection in a doublet splits it as $L\oplus L^{-1}$. The integral class $c_1(L)$ is torsion and $H^4(X;\mathbb Z)$ is free, so $-c_1(L)^2=0$ integrally. The argument includes classes of order two. On the through chain, conjugation propagates stabilizers. Point insertions cost nonnegative weight. No extra symmetry can be obtained by translations of a nontrivial finite-energy cylinder or a stable ghost.

For [D-remove.tex:70-121], use the *full* stabilizer $H$, including its components. When $H$ contains a circle in factor $D$ and the augmented sum is negative, $q_D=0$ and $d=q_A+q_B+q_C\le-1-m$ for $m$ marks. A noncentral projection reduces the structure group to the centralizer of the holonomies of the symmetry, contained in a torus. All positive-degree rational classes from that torus vanish. Its fixed adjoint space has rank at most one. In each nonzero-charge factor $H$ projects centrally and the full adjoint contributes. The ASD index on invariants is $8d-\dim\mathfrak g^H$. The frame contributes $+\dim\mathfrak g^H$. The fixed coefficient rank $r$ is at most eight because of the single triplet axis. On each charged factor the invariant module consists of $r/2$ doublets. The real index equals the complex index of its complexification, giving $-rd/2$. The full bound with at most one parameter is
\[
                  (8-r/2)d+4m+1\le -3.
\]
This computation requires no assertion that the centralizer reduction is topologically trivial.

For [D-remove.tex:122-204], the holonomy matrices used to test symmetry are in $G$. Irrespective of the number of loops, their linear spans and those of transported spinors are finite dimensional with a fixed bound. Common stabilizers thus occur in one fixed finite representation. Averages over compact groups span the fixed cokernel, the index estimate removes the maximal forbidden type, and whole families extend before taking small parameter values. For [D-remove.tex:205-317] the frozen-source comparison, compact derivative at equation order, thick replacement, completed-field estimates, orientation comparison and finite regularity reserve use II and III. There is no need for an identification of chart lists across different central twists.

## V. From decorations to a finite diagram

| D interval | Dependency and replacement |
|---|---|
| §10.1, Lemma 10.1 [D-corr.tex:1-87] | The actual input and output frames still carry the same two $G$ actions. Products of quaternion polynomials preserve the rank conditions by conjugation at generic evaluation. |
| Lemma 10.1 [D-corr.tex:88-161] | Stabilizer realizations use polynomial coefficients for $G/H$, and an actual path gives compatible parallel transport. Lists extend over the same ordered faces with the same padding. |
| §10.2 [D-corr.tex:162-223] | Composition uses basic tests for the redundant full frame group. The two Weil algebras and the graded identities are unchanged. |
| §10.3 [D-corr.tex:224-307] | Associated connections, even Thom factors and common lists use III. Partition terms cancel on common lists. |
| §10.4 [D-corr.tex:308-351] | A through fiber uses the same associated bundle. A point fiber has odd dimension $I(v)-5+$ even auxiliary rank. No insertion Thom factor has odd vertical degree. |
| Proposition 10.2 [D-corr.tex:352-422] | All fixed-geometry indices are even. Thus the translation, path and orientation signs are unchanged, giving $dB=B^2$, $d\Phi=B\Phi-\Phi B$ and $dH=\Phi_{\rm end}-\Phi_{\rm start}+BH+HB$. |
| Lemma 11.1 [D-cohom.tex:1-96] | The output action on nonzero transports is free. The associated connection retraction and distributional duality concern the target alone. |
| Lemma 11.1 [D-cohom.tex:97-138] | The four quaternionic projective factors and radial coordinates give freeness. The rank-drop annihilator proof is unchanged, including disconnected stabilizers. |
| Lemma 11.1(3) [D-cohom.tex:139-186] and Remark 11.2 [D-cohom.tex:187-208] | On locally free targets the orbit integral uses the order of the full stabilizer. At a clean solution this is exactly eight. There is no quotient by the cardinality of $H^1(X;K_0)$. |
| Proposition 11.3 [D-cohom.tex:209-286] | Cylinder coefficients have nonnegative charge and the obstructing transport cohomology has odd degree. The common $U$ and its inverse therefore work with every main manifold in the diagram. |
| Proposition 11.3 [D-cohom.tex:287-321] | Finite rectangles use the lower charge bounds from I, including those of each separate test. Products of mixed spin types add the four ordinary integral charges. |

This exhausts the consecutive proof intervals of §§5–11. For a finite diagram of spin problems the output is thus the same cohomological law in the same ranges, with paths comparing spin types and with the clean evaluation of D §12 [D-app.tex:1-35]. This proof transport is separate from the new calculation at zero charge in Track 2. The latter is not a consequence of Proposition 11.3.
