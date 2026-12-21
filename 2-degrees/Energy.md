# A Yamabe bound on the degree of the connected-sum polynomial

**Status.** A deduction from the finite-diagram construction in [D §§5, 9–12](../sources/Anchors.md) and the sharp example of Y. Sections 1–3 work in D's original odd-order domain, including all homotopy spheres. They do not depend on the proposed even-order extension. The choice of a simultaneous rational solution matters. An arbitrary function satisfying only D Theorem 4.1 need not have been constructed with these extra constraints.

For a closed oriented rational homology four-sphere $P$ in that domain write
\[
 c=8\pi\sqrt{2/3},\qquad
 L(P)=\left\lfloor \frac{3\max(0,-Y(P))^2}{128\pi^2}\right\rfloor.
\]
For a charge $q$ write $n(q)=\sum_i\max(0,-q_i)$ and $s(q)=\sum_i q_i$. The target has $n(q_*)=3$ and $s(q_*)=-3$.

## 1. A single problem with controlled charge

**Lemma.** The punctured test on $P$ for D Proposition 12.2 can be chosen with **every** coefficient of its series supported on $n(q)\le L(P)$, uniformly under enlargement of finite diagrams.

**Proof.** The infimum over all metrics of $\int(R^-)^2$ is $\max(0,-Y(P))^2$. Indeed the Yamabe functional is at least $-\|R^-\|_2$ by Hölder. Unit-volume Yamabe metrics in classes approaching the supremum prove the other direction. This argument also covers supremum zero without attainment. Choose a metric whose integral is strictly less than $(128\pi^2/3)(L(P)+1)$. Use the flattening in D Proposition 5.1, p.13, in two small coordinate balls. The curvature stays bounded on sets of vanishing volume, so the strict inequality persists. Choose $B=0$ and $0\le f\le1$ equal to one outside the flat balls and zero near their centers. The conformal change of D §5.1 gives a permitted cylindrical problem. Cleanness is unnecessary for this test. We estimate on the **completion** with its flattened metric, using D's conformal correspondence.

For a solution let $v=|\psi|^2$, $a=R^-$. The integrated identity on D p.13 divided by two and $F^+=f\mu$ give
\[
 \begin{aligned}
 \|F^+\|_2^2
 &=\int f^2|\mu|^2\\
 &\le\int f|\mu|^2\\
 &=-\tfrac18\int Rv-\tfrac12\|\nabla_A\psi\|_2^2-\int f|\mu|^2\\
 &\le\int_{\{f=1\}}\left(\tfrac18av-\tfrac1{24}v^2\right)
 \le\tfrac3{32}\int a^2 .
 \end{aligned}
\]
The scalar curvature vanishes wherever $f\ne1$. The penultimate step uses D Theorem 3.1. The last difference is the square $(v-3a/2)^2/24$. By (2.3) each negative component costs at least $4\pi^2(-q_i)$ of self-dual energy in that component, even with arbitrary positive charges elsewhere. Hence $n(q)<L(P)+1$.

Each tree for the fixed problem has one main vertex. All its cylinders and insertions add nonnegative charges. The stabilizations perturb germs of the original solution sets. Finally D Proposition 11.3, pp.50–51, conjugates only by series supported at nonnegative charges. Each of these operations preserves the upper bound on $n(q)$. This proves the claim, without an assertion that an arbitrary path obeys that bound. ∎

## 2. Two degree bounds

**Theorem.** One can choose a monopole degree simultaneously for all tuples as in D Theorem 4.1 so that the following hold.

1. For a base $M$ and homotopy spheres $Z_i$ with $L(M),L(Z_i)\le L$, $L\ge1$, the total degree is at most $3L$. If all those integers vanish, the polynomial is identically zero.
2. If every variable satisfies $Y(Z_i)>-c$, the polynomial is identically zero for $L(M)<3$ and otherwise has total degree at most $L(M)-3$.
3. In particular $E$ of Y Theorem 10.3 has $L(E)=3$. On any base with $L(M)\le3$ the polynomial in the multiplicity of $E$ has degree at most **nine**. For $S^4$ and the eligible positive-scalar-curvature cyclic bases in D Theorem 4.1(3), at most **eight positive integers** $m$ can have $Y(M\#mE)>-8\sqrt2\pi$.

**Proof.** For each single problem choose the test of §1, with the round sphere allowed at $S^4$. Keep separate tests for clean counts and cyclic factors and compare by paths. For the first assertion use $s(q)\ge-n(q)$ and the minimal selection of necessary tags in [Section 4 of the paper](../paper/main.pdf#page=18). The argument there uses only D 11.1, 11.3, 12.1 and 12.2 on the original domain. In brief, if only one selected charge has negative sum, at most four positions are required and $-3\ge-L+r-4$ for difference order $r$. Otherwise at most three positions are required and $-3\ge-3L+r-3$. If $L=0$, no product reaches the target charge.

For the second assertion the variable factors have nonnegative coordinates, even before forgetting any tags. Thus at the target the initial base alone has all three negative first coordinates and negative sum. Its tags alone enforce local freeness. Project away **all** variable tags by D 11.1(3) as in D p.54. At each variable difference position D 12.1 gives zero after forgetting at charge zero and all remaining terms have sum at least one. The base contributes at least $-L(M)$. Hence $-3\ge-L(M)+r$. This also excludes order zero when $L(M)<3$.

Only finitely many words, ranges, equations and comparison paths are needed at a time. Put every required vanishing into the rational linear system of D §12.4, using the fixed single tests. There is a real solution on every finite subsystem by the preceding evaluations. Therefore every rational linear dependence of left sides also holds on right sides. Extend by a basis of the free rational vector space on diffeomorphism types to get one rational solution. The Newton expansion on D p.56 gives the two degree bounds simultaneously.

For part 3, Y Theorem 1.1 gives $L(E)=3$. The polynomial vanishes at zero for the indicated positive bases, and is nonzero at one by Y 10.3 and D 4.1(3). It has at most nine distinct roots including zero. Apply D Corollary 4.2 at every nonroot. ∎

Degree at most nine permits interpolation from ten values, or nine additional ones if the value at zero is known. The [stronger affine theorem](Affine.md) instead uses a sharper inequality on the fixed weight spaces, with D's original perturbation requirements. A separate [fixed-index argument](Perturbation.md) addresses higher energy.

## 3. A class of summands invisible at the sharp energy

Let $\mathcal U$ be the submonoid generated by oriented homotopy spheres $Z$ with $Y(Z)>-c$. The generator inequality is strict. A word in these generators is allowed even when its own Yamabe invariant is unknown.

**Corollary.** For all $A\in\mathcal U$,
\[
 \nu(A)=0,\qquad \nu(E\#A)=\nu(E)\ne0,\qquad
 Y(E\#A)\le-8\sqrt2\pi .
\]
If $A$ is a sum of spheres each having nonnegative Yamabe invariant, equality holds in the last formula. It is unattained.

**Proof.** Use §2(2) with bases $S^4$ and $E$. The latter polynomial is constant. D 4.2 supplies the upper bound. For the final case, the connected-sum inequality used on D p.11 gives the reverse inequality for each successive nonnegative summand. The zero case also follows by taking conformal classes with constants approaching zero in the nonpositive branch of the inequality. Strictness on each metric follows from [the double-cover obstruction](Limits.md), since every such sum is simply connected. ∎

This gives [stable separation even after different additions from this submonoid](../3-monoid/Rays.md). The upper bound concerns one copy of $E$ with the stated additions. It supplies no second numerical value in the negative spectrum.
