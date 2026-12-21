# The two orientations of the crossed filling

Let $E$ be the oriented sphere called $X$ in [Y §§4 and 10.5](../sources/Anchors.md) and $E$ in M Theorem 1.1. Put $q_*=(-1,-1,-1,0)$ in D's order $A,B,C,D$. The minus sign on a manifold means orientation reversal.

**Theorem.** Subject to D Theorem 4.1 and the cited results of Y, every monopole degree of D satisfies
\[
                         \nu(E)\ne 0,\qquad \nu(-E)=0 .
\]
In particular no orientation-preserving diffeomorphism $E\#T\cong(-E)\#T$ exists for a common smooth homotopy four-sphere $T$. The proof through §3 needs no change to the degree construction. Section 4 uses a particular simultaneous degree. See the [source and counterexample audit](OrientationAudit.md) for the precise division of inputs.

## 1. A sharp stabilizer bound at the moment minimum

A nonzero real spinor attaining $|\mu(\Psi)|^2=|\Psi|^4/24$ has infinitesimal stabilizer of dimension at most one in the **four doublets** $0,A,B,C$, with the triplet fixed. Its projection to each doublet is injective.

**Proof.** Normalize to length one. Use the expectations, Pauli matrices, purities and correlations of D pp.7–8. To record the constants, write $p=\operatorname{tr}\rho_D^2$ and $d_i$ for the sum of squared doublet–triplet correlations. Then
\[
 8|\mu|^2=4p-1+(3d_0+d_A+d_B+d_C)/4 .
\]
Thus $p=1/3$, every $d_i=0$, and $\mu_D=0$ by D (3.1)–(3.2). In particular the four complementary-purity identities between D (3.3) and (3.4) give
\[
 \sum_{j<k,\ j,k\ne i} t_{jk} =4p-1+d_i/2=1/3,
 \qquad \sum_{j<k}t_{jk}=2/3 .
\]
The second sum counts each pair once. Here $t_{jk}$ is the squared Frobenius norm of the $3\times3$ matrix of expectations of $\sigma_h^{(j)}\sigma_l^{(k)}$.

Choose unit axes $n_j\in\mathbb R^3$ in all four doublets. Take the real Gram matrix $G$ of the four vectors $i(n_j\cdot\sigma)^{(j)}\Psi$. Its diagonal is one and $G_{jk}^2\le t_{jk}$ off the diagonal. For **any three** of the axes the corresponding principal matrix differs from the identity by Frobenius norm at most $\sqrt{2/3}<1$. It is positive definite. Thus a nonzero infinitesimal relation must use all four doublets.

For such a relation choose axes along its components. Then $\operatorname{rank}G=3$ and
\[
 16=(\operatorname{tr}G)^2\le 3\operatorname{tr}(G^2)
 \le 3(4+2\cdot 2/3)=16 .
\]
Consequently $G=\frac43(I-uu^t)$ for a real unit kernel vector $u$, with $u_j^2=1/4$ by the diagonal. All six off-diagonal estimates are equalities, with $t_{jk}=G_{jk}^2=1/9$. Equality in the matrix Cauchy inequality forces the correlation matrix for each pair to be $G_{jk}n_j n_k^t$. Its nonzero left and right lines are intrinsic. Thus every possible relation uses the same four axis lines and, with axes fixed, lies in the same one-dimensional kernel. This proves the assertion. ∎

In particular a nontrivial relation also forces $|\mu_i|^2=|\Psi|^4/72$ for each $i=A,B,C$, by the component version of D (3.2). The upper bound one is attained. The [exact checks](orientation.py) construct a real minimizer with this isotropy and check the older diagonal subgroup argument independently.

## 2. Local curvature obstruction at near equality

Suppose closed oriented spin rational homology four-spheres with metrics $g_j$ admit ordinary solutions at $q_j\le q_*$ in componentwise order. Suppose
\[
             \int (R^-_{g_j})^2\longrightarrow128\pi^2 .
\]
On an oriented open Einstein four-manifold $(U,g)$ with $\operatorname{Ric}=-g$, suppose each relatively compact coordinate ball embeds isometrically and orientation-preservingly for all sufficiently large $j$. Then the self-dual spin curvature has rank one throughout $U$, and every point has a neighborhood with a parallel self-dual form of norm $\sqrt2$. Only local spin frames are needed. In particular the assertion makes sense when the cores are embedded with different spin identifications.

**Proof.** In D (4.1), p.10, the left side is $\delta_j=\frac3{32}\int(R^-_{g_j})^2-12\pi^2\to0$. The charge error $4\pi^2\sum_i(q_{*,i}-q_{j,i})$ is nonnegative and eventually zero. Put $v_j=|\psi_j|^2$. The same identity gives
\[
 \|\nabla_{A_j}\psi_j\|_2^2\le2\delta_j,\quad
 \|v_j-\tfrac32R^-_{g_j}\|_2^2\le24\delta_j,\quad
 \int \left(|\mu(\psi_j)|^2-v_j^2/24\right)\le\delta_j .
\]
These estimates are for the ordinary closed equation of D (2.1).

Work on a fixed ball in $U$. Suppress the index and let $\nabla$ be the spin and gauge tensor connection. Its exterior covariant derivative obeys
\[
 T=(d_\nabla\nabla\psi)^+
  =\left(F_{S^+}^+\otimes1+1\otimes\rho_*(\mu(\psi))\right)\psi,
 \qquad B=\frac{T}{(1+v)^2}.
\]
Here $\rho_*$ denotes the infinitesimal gauge representation. The first equality defining the curvature action uses $d_\nabla^2$ on a zero-form, the tensor curvature formula, and $F_A^+=\mu(\psi)$. The plus outside the parentheses projects the two-form index. In particular it discards the unknown anti-self-dual gauge curvature.

On any compact subball, $|B|\le C$ and $|\nabla B|\le C(1+|\nabla\psi|)$. Indeed $T$ is linear plus cubic in $\psi$. Its coefficients are parallel except for the spin curvature, which together with its derivative is bounded on this **fixed** compact set. Equivariance of the moment makes differentiation covariant in both the spin and gauge variables. With $t=|\psi|$ the numerator and its covariant derivative are bounded respectively by $C(t+t^3)$ and $C(t+(1+t^2)|\nabla\psi|)$. Differentiating the denominator uses $|dv|\le2t|\nabla\psi|$. All resulting scalar coefficients are bounded. This choice of test avoids any global pointwise bound.

Take a real smooth cutoff $\chi$ supported there and equal to one on a smaller ball. As $B$ is self-dual, integration by parts gives
\[
 \int\frac{\chi^2 |T|^2}{(1+v)^2}
 =\int\langle\nabla\psi,d_\nabla^*(\chi^2 B)\rangle_{\mathbb R}
 \le C_\chi\|\nabla\psi\|_2(1+\|\nabla\psi\|_2)\longrightarrow0 .
\]
All constants here are independent of the gauge and of $j$.

On the smaller ball $R=-4$. Extract a subsequence on which $|v_j-6|^2$, the nonnegative moment defect and $|T_j|^2/(1+v_j)^2$ go to zero almost everywhere. This follows, for instance, by making their integrals summable. At each such point $T_j\to0$ because $v_j\to6$. Fix a spin frame above a fixed oriented orthonormal frame there, lift it separately for each embedding, and choose arbitrary unitary gauge frames from the principal bundles. A further subsequence at that point gives a spinor limit of norm $\sqrt6$. It is a minimizer. The background spin curvature has the same entries in all these frames, since either lift of the base frame gives the same adjoint action. Passing to the limit in the polynomial formula for $T$ and using $\mu_D=0$ shows that, for every self-dual two-form $\xi$,
\[
      \big(F_{S^+}^+(\xi),\mu_A(\xi),\mu_B(\xi),\mu_C(\xi)\big)
\]
annihilates the limit spinor. Section 1 bounds the rank of $F_{S^+}^+$ by one. Continuity of all two-rowed minors gives the bound everywhere. No gauge convergence is used.

**A uniform local version.** There is also a proof without almost-everywhere frame choices. If the rank is at least two somewhere, take a closed subball $K$ of positive volume where a two-rowed minor stays nonzero, with $\chi=1$ on $K$. On the model fibers over $K$ minimize
\[
     (|z|^2-6)^2 + |\mu(z)|^2-|z|^4/24
       +\frac{|(F_{S^+}^++\rho_*(\mu(z)))z|^2}{(1+|z|^2)^2}.
\]
The two summand actions are on separate tensor factors. This continuous expression tends to infinity uniformly with $|z|$, and has no zero by §1. It therefore has a positive minimum $c_K$, independent of all gauge choices. For **any** ordinary solution with $q\le q_*$ on a closed extension of this oriented metric ball the preceding integral estimates give
\[
     c_K\operatorname{vol}(K)\le25\delta+
     C_\chi\sqrt{2\delta}(1+\sqrt{2\delta}),
     \qquad \delta=\tfrac3{32}\int(R^-)^2-12\pi^2 .
\]
This is a positive lower bound on the global energy excess depending only on the local patch. In particular such a ball cannot occur in the asserted sequence.

For clarity, the curvature operator on $\Lambda^+\oplus\Lambda^-$ has diagonal blocks $W^\pm+(R/12)I$ and off-diagonal blocks given by trace-free Ricci. The action on $S^+$ kills the negative Lie algebra ideal and identifies the positive one with $\mathfrak{su}(S^+)$, up to normalization. Thus the Einstein condition kills the anti-self-dual component of $F_{S^+}$, and the self-dual block has nonzero trace $R/4$ before identification. Its rank is exactly one. Locally factor the full curvature as $a\otimes\omega$ with $a$ a unit section of its adjoint image line and $\omega$ a nowhere-zero self-dual two-form. The component of Bianchi perpendicular to $a$ gives $(\nabla a)\wedge\omega=0$. Wedging by $\omega$ is an isomorphism from one-forms to three-forms, so $\nabla a=0$. Under the parallel adjoint identification this gives the claimed local form upon rescaling. ∎

## 3. The exceptional curve rules out the opposite orientation

Y §4.1, p.9, identifies $U=S\setminus D$ with the open moduli surface together with the open part of the exceptional curve over $ab\cap cd$. The two omitted points lie on the two contracted curves. The contraction is an isomorphism off those curves. In particular there is a holomorphic **immersion** $\mathbb C^\times\hookrightarrow U$. By Y Proposition 11.1, pp.58–59, $U$ carries a Kähler–Einstein metric with $\operatorname{Ric}=-g$ and complex structure $J$. The metrics on the crossed filling agree with this metric on exhausting truncations and have the energy limit in §2.

Suppose the conclusion of §2 held with orientation opposite to the complex orientation. A local parallel form of norm $\sqrt2$ in that orientation gives a parallel orthogonal complex structure $K$ opposite to $J$. They commute, since the two ideals of $\mathfrak{so}_4$ commute. The parallel symmetric involution $JK$ has two orthogonal $J$-invariant real plane bundles as eigenspaces. Neither is zero as $K\ne\pm J$.

The local product has curvature $-1$ on each plane and zero mixed curvature. Indeed curvature preserves the two parallel distributions. Pair symmetry of the curvature tensor then makes the curvature endomorphism of a mixed pair zero. The first Bianchi identity makes the curvature of a pair in one plane act trivially on the other. Ricci on each plane now equals its sectional curvature times its metric. Thus for a real unit vector split as $X=X_1+X_2$, the sectional curvature of the complex line is
\[
                   \sec(X,JX)=-|X_1|^4-|X_2|^4\le -1/2 .
\]
This estimate is independent of any signs or permutations of the local planes.

Compose the exceptional immersion with $\exp:\mathbb C\to\mathbb C^\times$. Its induced metric is $\lambda|dz|^2$ with smooth $\lambda>0$. The complex curve is minimal, since parallelism of $J$ gives $\mathrm{II}(JX,JX)=-\mathrm{II}(X,X)$ for its second fundamental form. The Gauss equation bounds its intrinsic curvature above by $-1/2$. Thus $\Delta\log\lambda\ge\lambda$ for the Euclidean Laplacian $\partial_x^2+\partial_y^2$. On $|z|<r$ set
\[
                  \lambda_r=\frac{8r^2}{(r^2-|z|^2)^2}.
\]
It diverges at the boundary and satisfies $\Delta\log\lambda_r=\lambda_r$. A positive interior maximum of $\log(\lambda/\lambda_r)$ is impossible by the Laplacian inequality. Hence $\lambda(0)\le 8/r^2$ for every $r$, a contradiction. This proof needs neither a global choice of the opposite form nor a global splitting.

By Y Theorems 4.1 and 10.3 the specified sphere has a clean endpoint with degree $\pm1\bmod 3$. D Theorem 4.1(1) therefore forces $\nu(E)\ne0$. By D Corollary 4.2 every term of the limiting sequence on $E$ has an ordinary solution at some $q\le q_*$. On any subsequence with fixed embedding orientation, §2 and the preceding contradiction force that orientation to be complex. Here one can use a connected exhaustion, since any finite set of compact balls and connecting paths is contained in a sufficiently large truncation. If infinitely many reversed metrics had such solutions, the same argument on those terms would give the prohibited opposite local forms. Thus every sufficiently late reversed metric has **no** solutions anywhere in the componentwise range $q\le q_*$. In particular the moduli space at $q_*$ is empty and compact, the stabilizer requirement is vacuous and all lower charges are empty. This is a clean zero endpoint in D §4.

Finally if $E+T=(-E)+T$, then the two polynomials in $k$ given by $\nu(E+kT)$ and $\nu((-E)+kT)$ agree at every positive integer. Evaluating their identity at zero contradicts the two clean degrees. ∎

## 4. A free oriented submonoid and its stable image

**Theorem relative to the cited preprints and their finite-diagram construction.** Let $\mathcal V$ be the submonoid generated by oriented homotopy spheres $P$ with $Y(P)>-8\sqrt2\pi$. Write $E'=-E$. For any $A,B\in\mathcal V$, any common oriented homotopy sphere $T$, and nonnegative multiplicities, an orientation-preserving identification
\[
        mE+nE'+A+T\ \cong\ m'E+n'E'+B+T
\]
implies $(m,n)=(m',n')$. In particular $(m,n)\mapsto mE+nE'$ embeds $\mathbb N^2$, with zero allowed, into the oriented connected-sum monoid. The two generators are linearly independent even in its rationalized group completion modulo the span of $\mathcal V$.

**Proof.** Use the simultaneous degree of [Affine §§1–4](../2-degrees/Affine.md). The inputs there include D's original finite-diagram machinery, without a strengthened fixed-locus perturbation. The two orientations of $E$ have $R=128\pi^2$ by Y Theorem 1.1. Each generator of $\mathcal V$ and its reverse have $R<128\pi^2$, hence degree zero by D 4.2. All these individual pieces satisfy the strict affine hypothesis $R<512\pi^2/3$. With $a=\nu(E)\ne0$, additivity on words and §3 give
\[
      (\nu(W),\nu(-W))=(ma,na),\qquad W=mE+nE'+A .
\]
This uses one and the same $\nu$ for both entries. It requires no covariance formula for $\nu$ under reversal. If a common $T$ occurs, apply polynomial cancellation as in §3 to both orientations, using $-T$ for the reversed equality. Division by $a$ gives the two multiplicities. For the rational assertion clear denominators in any relation, move negative coefficients to the other side, and clear torsion by one positive integer. Equality in the group completion is precisely equality in the monoid after a common addition. The just-proved statement forces both original rational coefficients of $E,E'$ to vanish. ∎

**Consequences and scope.**

* Among the words $mE+nE'$ alone, unoriented equality is equivalent to equality of the unordered multiplicity pairs. Reversal interchanges the two entries. In particular such a word is amphichiral exactly on the diagonal. For an arbitrary common $T$ the stable assertion above is oriented.
* **Two generators with distinct words even after forgetting orientation.** Choose $E$ and $H=E\#(-E)$ with the displayed orientations. The word $rE+sH$ has ordered multiplicities $(r+s,s)$. Their unordered pair determines $s$ as the minimum and $r$ as the difference. Hence distinct such words are never diffeomorphic even without specifying the orientation of the diffeomorphism. This also holds with different additions from $\mathcal V$ on the two sides, since $\mathcal V$ is closed under reversal. The sums are formed with the indicated orientations before forgetting them.
* Every word with $m+n>0$, even with an additional $A\in\mathcal V$, has $Y\le-8\sqrt2\pi$ by applying D 4.2 to an orientation with nonzero degree. Every metric has $\int(R^-)^2>128\pi^2$ by [Limits](../2-degrees/Limits.md), since the sphere admits no connected double cover. In particular $E\#(-E)$ is exotic. This does not compute its exact Yamabe invariant.
* For an oriented positive-scalar-curvature base $M$ of D 4.1(3), including its finite cyclic and odd-order restrictions, the same multiplicity test works on $M+mE+nE'+A+T$ with fixed $M$. Before adding $T$, the entries are $m\eta_M a$ and $n\eta_{-M}a$. Indeed the affine formula has zero constant and the two single-sphere increments follow from the clean endpoints by D 4.1(3). For each generator $P$ of $\mathcal V$, $M+P$ has $Y>-8\sqrt2\pi$ by the connected-sum inequality used in D p.11, so its increment is zero by D 4.2. Both odd multipliers are nonzero. The common-tail argument applies as before.
* For homotopy spheres, puncture the two generators. Capping recovers their sums and every boundary diffeomorphism of $S^3$ extends across the cap, as in M Corollary 2.2. This gives the same injection for unmarked compact smoothings of the four-ball with boundary connected sum. Neither general cancellation nor free rank infinity follows.

[Lean statement map](../4-lean/README.md) · [Counterexample and source audit](OrientationAudit.md) · [Exact algebra](orientation.py) · [Run](orientation.log) · [Sources](../sources/Anchors.md)
