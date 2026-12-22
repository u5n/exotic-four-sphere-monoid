# Varying all four meridians by calibrated torus replacements

This is the direct crossed-filling argument for Track 1. It uses the Dirichlet exchange assertion of Y. It is independent of the even-order extension and of the new source variation in Track 2.

## H1. Statement

Use the oriented marked exterior of Y Theorem 4.1 [E-topology.tex:3-37]. On each boundary choose the sign of a meridian of base degree $\pm1$ so it has degree $+1$. Write it as $\mu_j+v_j$ with $\mu_j$ the circle of origins and $v_j$ any vector of the integral fiber lattice. Put $\mathbf v=(v_0,v_1,v_2,v_3)\in(\mathbb Z^2)^4$ in fixed bases. Let $E_{\mathbf v}$ be the resulting oriented filling, so $E_{\mathbf0}=E$.

**Claim H.** Each of these homotopy spheres has a clean endpoint with degree congruent to $1$ or $-1$ modulo three. In the exterior orientation of $E$ one has
\[
 \nu(-E_{\mathbf v})=0,\qquad
 Y(E_{\mathbf v})=-8\sqrt2\pi,\qquad
 \int (s^-)^2>128\pi^2\quad\text{for every metric}.
\]
Consequently every parameter gives an exotic chiral sphere. This is a family **of marked constructions**. The argument supplies no lower bound greater than one on the number of unmarked smooth types among them.

## H2. Where to operate

Y fixes the basis and distinguishes the two index-two slots in §4.1 [E-topology.tex:92-112]. The four circuits and their trivialized affine monodromies are in §4.2 [E-topology.tex:173-217]. Use the four ordinary corners $04,05,07,23$, one per circuit. None is $25$ or $67$. The torus about each double point is the linking torus of the corresponding circuit. Its two angular circles give an integral basis. This can also be seen by taking both normal moduli constant in the tubular coordinates of the two seams. Increasing both depths follows the product over the corner rectangle to the torus in the boundary collar, with the change of basis in [E-topology.tex:192-213]. The four motions use distinct slots.

Here is the topological justification for moving the operation inside. Follow this product path of tori and then a radius of the attached disk. This gives an isotopy of the linking torus to the core of its cap, with the two transverse depth directions furnishing the normal frame up to constant changes. The angular bases are transported by constant integral basis changes. In a rectangle the transverse directions are independent of the torus point, so their comparison to the cap frame has no torus winding. The same holds across affine collars by their product construction. One can equivalently enlarge the base disk of the cap by a narrow finger along that path and move a smaller base disk along it. The region between the small and enlarged disks is an annulus, over which the torus product extends. Sliding a disk in the base transports the framed torus. The fingers can be disjoint. Thus cutting out a small concentric product disk at the selected corner and inserting another by the boundary map
\[
       (\theta,\phi)\longmapsto(\theta,\phi+v\theta),\qquad
       \theta\in\mathbb R/2\pi\mathbb Z,\quad
       \phi\in(\mathbb R/2\pi\mathbb Z)^2                         \tag{6}
\]
changes the desired meridian by $v$, in the transported basis with the direction of $\theta$ chosen accordingly. Its matrix in the order base, fiber is lower unitriangular. The relevant meridian is the boundary of the *new* disk, expressed on the old side. The extension convention of [E-topology.tex:11-19] identifies this with the specified affine filling. In particular the topological conclusion uses the actual marked collar, not just an equality in first homology.

## H3. A wholly calibrated replacement

Work first with Y's **degree** metrics, Y Proposition 8.1 [E-geometry.tex:16-43]. In a deep ordinary double corner the metric and Hermitian data are the exact product cusp models by [E-geometry.tex:83-107], [E-geometry.tex:111-150]. Choose the product part before any strip splice. In particular for any previously fixed, sufficiently large corner depth range it is available for all sufficiently large $W$. Equivalently use the initial exact-cusp parts of the strips in [E-geometry.tex:189-204]. Use coordinates
\[
       x_i=\log(t_i/T),\quad a_i=dx_i,\quad b_i=t_i^{-1}d\phi_i,\qquad
       g=\sum_i(a_i^2+b_i^2).
\]
Take a disk $|x|\le R$ and a buffer of width $D$ on either side of its circular boundary. Choose the required collar width and extra interior buffers first as in Y Theorem 7.1 [E-cutting.tex:27-74] and Lemma 7.2 [E-cutting.tex:173-186], then $R>3D+3$ (increasing $D$ to include the extra buffers). Next take $T$ large depending on the shear and these constants. All depths in the enlarged disk are at least $T e^{-R-D}$ and at most $T e^{R+D}$. Finally take $W$ sufficiently large. The truncated core identification in the proof of Y Proposition 11.1 [E-degeneration.tex:95-107] leaves both depths independently available. These choices do not require a cut next to the thin rim of a polygon.

On a new copy of the disk put $\lambda=\chi(|x|)\,d\theta$, where the cutoff is zero near the center and one for $|x|\ge R-D-1$, and $\theta$ is polar angle in the $x$-disk. This is a smooth one-form, with no integrality requirement on its interior curvature. Define
\[
           b_i'=t_i^{-1}(d\phi_i+v_i\lambda),\qquad
           g'_{\rm pre}=\sum_i(a_i^2+(b_i')^2).
\]
Throughout the collar these are exactly the data pulled back by (6). The interpolation uses a genuine one-form in the interior. A fractional multiple of a multivalued **map** of the boundary is never used. In unwrapped charts, for every prescribed finite $k$ the change of coframe has norm $O_{R,D,k}(|v|/T)$ in $C^k$. This includes the cutoff derivatives, since $\lambda$ vanishes on a neighborhood of the origin. The angular periods do not enter these derivative bounds. Translation in $\phi$ is an isometry.

For clarity we construct the canonical connection as well. Choose signs $\epsilon_i$ so the original fundamental form is $\rho=\sum\epsilon_i a_i\wedge b_i$. In the unitary frame dual to the real cusp coframes, the canonical connection has real potential $-\sum\epsilon_i b_i$ in the convention $\rho=iF_K$. This follows from $d b_i=-a_i\wedge b_i$ and the two-dimensional structure equations. Equivalently use the normalized wedge of $a_i+i\epsilon_i b_i$ on the two factors and the product Chern connection. Use the corresponding primed unitary frame and substitute $b_i'$ for $b_i$ in the potential. The new curvature is
\[
     \rho'=-\sum_i\epsilon_i d b_i'
           =\sum_i\epsilon_i a_i\wedge b_i'
                   -\sum_i\epsilon_i v_i t_i^{-1}d\lambda.
\]
The last term is horizontal on a two-dimensional base. Its wedge with the mixed part and its own square vanish, hence $(\rho')^2$ is the original volume form times two in complex orientation. In particular the new form is closed and nondegenerate. In flat logarithmic coordinates the product norm of the canonical logarithmic frame agrees with the prescribed Chern norm up to a positive constant. Carry that same normalization for the tautological identification on the primed frame. On the boundary this prescription is the exact pullback, including the connection, since all the original coframe expressions are angle independent.

Apply the polar correction of Y Proposition 8.1 [E-geometry.tex:152-171] to $g'_{\rm pre},\rho'$ and transport the connection and tautological identification to the corrected canonical line. The correction is the identity on the collar. On the rest all prescribed derivatives remain close to the original product by $O_{R,D,k}(|v|/T)$, allowing two additional derivatives initially. In particular the bounds on the tautological identification and the required smallness of its covariant exterior derivative in Y §6 [E-calibration.tex:27-42] follow by taking $T$ large. This produces a **wholly calibrated** piece with the boundary identification (6), including the exact spin-connection modification of [E-calibration.tex:44-80]. Reversing both local signs conjugates the construction. No spinor has been interpolated through a zero.

## H4. Checking the exchange hypotheses

1. The old disks are wholly calibrated as well. Use the old data on the remaining connected piece. Removing the interiors of these normal-disk neighborhoods leaves a connected exterior, since paths can be moved off the codimension-two cores. The new collars agree by exact pullback and are product cusps in the old charts. The circle in the flat $x$-plane has bounded second fundamental form and a fixed collar radius, and the angular logarithmic derivatives are bounded. In these charts chart multiplicity is at most $C_{R,D}T^2$ and comparable on enlargements, by counting translates in the two angular directions. Downstairs areas and volumes of these regions are $O_{R,D}(T^{-2})$.
2. The total exceptional cost is unchanged away from the calibrated replacements. The original cost including buffers is $o(W^{-1})$ by Y Proposition 8.1 [E-geometry.tex:279-296]. Thus its product with the multiplicity tends to zero for fixed $T$. Calibration and the pinning bounds in Y Proposition 6.1 [E-calibration.tex:111-127] and Corollary 6.2 [E-calibration.tex:287-307] apply to both closed problems and every cut. For bounded geometry we may select arbitrarily high but finite regularity at the start. Keep a fixed calibrated ball in the core away from the four corners.
3. The filling is a homotopy sphere by Y Theorem 4.1 [E-topology.tex:21-37]. It has its own unique spin structure. The three doublets are its positive spin bundle and the fourth is trivial, as in Y §2 [E-equations.tex:112-126]. We do **not** require an arbitrary gluing diffeomorphism to preserve two independently chosen ordinary spin lifts on a cut. In the reduced problem the combined structure and the reference line are the functorial ones in [E-calibration.tex:59-80]. The central spin sign cancels against the diagonal gauge sign. For a closed homotopy sphere an ordinary spin lift exists, and using it recovers the reduced doublet. Circle lines on that closed manifold have $c_1=0$. Relative sectors are retained exactly as in Y §7 [E-cutting.tex:9-25]. Canonical identifications on the collars match by (6), so the relative grades on the unchanged exterior still use identical boundary data.
4. In the full equations the perturbation is a connection modification of the Dirac operator, symmetric in the three factors. Corollary 6.2 gives compactness, emptiness at lower charges and pinning on the fixed ball. Y Proposition 5.2 [E-fixed.tex:72-81] therefore gives freeness and identifies the full degree with the reduced one modulo three, with the compatible sign convention. The closed reduced index is $-11-1+12=0$ [E-fixed.tex:115-123].
5. By Y Lemma 7.4 [E-cutting.tex:584-619], each old and new calibrated Dirichlet disk piece contributes one regular solution on the specified branch. The complement has index zero by the additivity argument in [E-cutting.tex:673-681]. All pieces meet a cut. Applying Theorem 7.1 [E-cutting.tex:59-74], [E-cutting.tex:683-699] before and after replacement therefore keeps the absolute reduced degree. In particular the comparison sign is common to the relative classes. There is no assumption of sign coherence between unrelated full degrees on different manifolds.

The original reduced degree is nonzero modulo three by Y Theorem 10.3 and its proof [E-cone.tex:196-222]. The new one is therefore also nonzero modulo three. This proves the clean-degree assertion. We have used the existing closed calculation only once and have avoided recomputing polygon indices on a different torus marking.

## H5. Recovery, the reverse orientation and the rank limit

The **recovery** metrics in Y Proposition 11.1 [E-degeneration.tex:13-29], [E-degeneration.tex:95-127] differ from the degree metrics on an expanding truncation. For a truncation parameter $S_j\to\infty$, choose $T_j$ so that $T_j e^{-R-D}>3S_j$ in the corner depths (enlarge it for bounded depth shifts). Then take $W_j$ sufficiently large for both the recovery construction and the entire shear box in the exact double cusp. The box is outside the interpolation, so the same smooth replacement applies there. Curvatures stay bounded and the changed volume is $O_{R,D}(T_j^{-2})$. The exhaustion by the very same complete Kähler–Einstein core and the limit $128\pi^2$ for negative scalar energy persist. This proves the Yamabe lower bound. The clean degree and D Corollary 4.2 [D-thm.tex:62-111] give the opposite inequality.

The oriented core is unchanged. Frozen `paper/curvature.tex` lines 91–135 apply verbatim to this exhaustion, using the same entire curve of Y §4.1 [E-topology.tex:54-60]. A sufficiently late reversed metric has no solutions in the required charge rectangle. This gives the clean zero for the reverse. The strict metric bound follows from the frozen double-cover criterion in `paper/applications.tex` lines 70–109 since a homotopy sphere has no connected double cover. This finishes the argument for Claim H.

For any finite list of these meridians the two degree values on unreversed words form a **one-row** statistic, up to a zero row. All individual energies are $\beta^2$, so frozen Theorem B applies no matter how long the word. Even this eight-integer variation cannot by itself yield a third independent coordinate from one scalar degree and its reverse. In particular one must not infer infinitely many unmarked types from the number of meridians. For any $\mathbf v$ put $a_{\mathbf v}=\nu(E_{\mathbf v})/\nu(E)$. If $[E_{\mathbf v}]$ belongs to the rational plane of $E,-E$, its only possible value there is $a_{\mathbf v}[E]$. Failure of that relation would yield a stable triple. The proof above controls neither the integral ratio beyond the stated nonvanishing congruences nor that group relation.
