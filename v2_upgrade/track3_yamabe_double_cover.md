# A period obstruction and a local curvature budget

Write $s^-=\max\{-s,0\}$ for negative scalar curvature magnitude, $R(X)=\inf_g\int_X(s_g^-)^2=\max\{0,-Y(X)\}^2$ and $\beta=8\sqrt2\pi$. The last identity follows from the four-dimensional conformal quotient and unit-volume Yamabe metrics (frozen `paper/additivity.tex`, lines 48–56). All manifolds are smooth, closed, connected and oriented unless a cut is specified. The complex orientation on a cover is the lifted one. We use the [pinned sources](source_audit.md).

## F1. The order-two case is excluded

**Theorem.** For any homotopy four-sphere $\Sigma$, the manifold
\[
             (S^2\times S^2)\#\Sigma
\]
admits no negative Kähler–Einstein metric. In particular no such metric, with any deck action, occurs on the double cover of $B_2\# Z$ for any homotopy four-sphere $Z$, including any word in $E,-E$.

**The wall check.** A compact negative Kähler–Einstein surface $W$ has $a=c_1(TW,J)$ with $a^2>0$ and $a\cdot[\omega]<0$. Its canonical spin-c structure has nonzero mod-two Seiberg–Witten count at the Kähler polarization by [LeBrun, Theorem 1, pp. 4–5](https://arxiv.org/pdf/dg-ga/9506002#page=5). Here we use the small-perturbation count at the metric. The positive projection of $a$ can never vanish, since $(a_g^+)^2\ge a^2$. A compact path of metrics therefore stays away from reducibles for all sufficiently small perturbations. The count is constant by the parameterized cobordism, even when $b^+=1$. Taking perturbations to zero gives ordinary abelian monopoles for every metric. This use of positive square is essential.

For the reader's convenience, the negative-part version of [LeBrun, Theorem 2 and its proof, pp. 5–6](https://arxiv.org/pdf/dg-ga/9506002#page=5) follows directly. For such a solution $(A,\Phi)$ put $f=iF_A$ and $u=|\Phi|^2$. In the conventions $[f/(2\pi)]=a$ up to sign and $|f^+|^2=u^2/8$,
\[
 4\|\nabla_A\Phi\|_2^2+\int u^2=-\int s u\le\|s^-\|_2\|u\|_2 .
\]
Projecting $f^+$ to harmonic self-dual forms gives
\[
 \int(s^-)^2\ \ge\ \int u^2\ \ge\ 32\pi^2(a_g^+)^2.                 \tag{1}
\]
Only the last paragraph of this derivation uses the negative part. The printed theorem uses the full scalar square.

**Proof of F1.** Here $\chi=4,\sigma=0$ and $a^2=2\chi+3\sigma=8$. Choose $S=S^2\times\{p\}$ away from the deleted ball. In the hyperbolic plane its nonzero class has square zero. Its perpendicular is the line it spans, so $k=\langle a,S\rangle\ne0$. In fact $a$ is even on the free lattice, so the two periods have product four and both have magnitude two. Cut along the boundary of a tubular neighborhood of $S$. Put a fixed round product metric of sphere area $A$ and circle length $\ell$ in collars on both sides. Insert a product cylinder of length $L$. The new cylinder has positive scalar curvature, so the left side of (1) is independent of $L$. The harmonic representative $\alpha_L$ of $a$ has period $k$ on every copy of the sphere. Slice Cauchy–Schwarz gives
\[
 \|\alpha_L\|_2^2\ge L\ell k^2/A,\qquad
 (a_L^+)^2=(8+\|\alpha_L\|_2^2)/2 .
\]
This contradicts (1). The sphere and the metrics used for the test need no compatibility with any complex structure.

In the notation of Track 2, the two-fold lift of the punctured lens space for $B_2$ is $S^3$ minus two open balls. Taking the product with $D^2$ and then the boundary gives $S^2\times S^2$. Each sum ball lifts twice, so the new cover has $\Sigma=Z\# Z$. This proves the assertion. It uses neither the lifted Airy construction nor a symplectic connected-sum vanishing theorem. ∎

## F2. A localized inequality with no fundamental group hypothesis

**Lemma.** Suppose $W=N\# Z$ has a class $a$ arising from a spin-c structure with unperturbed abelian monopoles for every metric, and $Z$ is a rational homology four-sphere. Then
\[
                       R(N)\ \ge\ 32\pi^2 a^2 .                     \tag{2}
\]
The estimate is useful when $a^2>0$. No bound on the geometry or Yamabe invariant of $Z$ is required.

**Proof.** Start with an arbitrary metric on $N$. It can be made exactly cylindrical at one puncture with an increase of its negative scalar energy of less than any prescribed $\epsilon>0$. Here are details because the cost must be independent of the metric subsequently put on $Z$.

* Flatten a small normal ball with a scaled cutoff. On its transition annulus the metric changes by $O(r^2)$ with first and second derivatives $O(r)$ and $O(1)$, and the volume is $O(r^4)$.
* Inside this fixed flat ball multiply the metric by $(1+\delta\theta(r)/r)^2$ where $\theta$ is one near zero and vanishes near the outer boundary. In the inner part $-\Delta(1+\delta/r)=\delta/r^3>0$, and on the fixed outer transition annulus the scalar curvature change is $O(\delta)$. In $t=-\log r$ the inner metric is $(e^{-t}+\delta)^2(dt^2+g_{S^3})$. With $\delta$ fixed replace $e^{-t}$ by a smooth cutoff to zero far out over a unit interval. The metric there, after rescaling, is arbitrarily close in $C^2$ to the round product, hence still positive. Constant scaling sets the cylinder radius to one without changing energy.

Choose any such end on $Z$ and insert a round unit-radius $S^3$ cylinder of length $L$ between the two fixed pieces. Use the same spin-c structure on this smooth sum throughout. The total negative energy is bounded independently of $L$. The integrated identity preceding (1) and $\int f\wedge f=4\pi^2a^2$ give a uniform bound on
\[
             \int_W \big(|f|^2+|\nabla_A\Phi|^2+|\Phi|^4\big).
\]
Choose a unit band in the middle half on which this integral is $O(L^{-1})$. Inside its middle third choose a slice with $\int_{S^3}|f|^2=O(L^{-1})$. Let $\xi$ be one on the $N$ side and zero on the $Z$ side, changing smoothly only on the band with $0\le\xi\le1$ and bounded derivative. Multiplying the spinor Weitzenböck identity by $\xi$ adds a term bounded by $4\|d\xi\|_\infty\|\nabla_A\Phi\|_{2,\mathrm{band}}\|\Phi\|_{2,\mathrm{band}}=o(1)$, using fixed band volume. Consequently
\[
 I=\int\xi u^2\ \le\ \left(\int_{N^\circ}(s^-)^2\right)^{1/2} I^{1/2}+o(1).
\]
Here $N^\circ$ denotes the prepared side including the cylinder, which costs zero.

On the far side of the slice, $f$ is exact as a real form by $H^2(Z;\mathbb R)=0$. Its integral square there is the boundary integral of a primitive times $f$. On the slice we may replace the primitive by the coexact primitive, since closed one-forms on $S^3$ are exact. Its $L^2$ norm is at most a fixed constant times $\|f|_{S^3}\|_2$, by the spectral gap on coexact one-forms. Thus the boundary integral is $O(L^{-1})$. Replacing the sharp cut by $\xi$ costs at most the curvature energy on the band. It follows that
\[
 I=8\int\xi |f^+|^2\ \ge\ 8\int\xi f\wedge f
       =32\pi^2 a^2+o(1).
\]
Let $L$ tend to infinity, then let the preparation cost tend to zero and take the infimum on $N$. This proves (2). In particular torsion of the determinant line on $Z$ does not require an integral trivialization. ∎

**Cover theorem.** If $M$ is any oriented rational homology four-sphere and $Y(M)>-\beta$, no connected finite cover of $M\# Z$ induced from a cover of $M$ carries a negative Kähler–Einstein metric, for any homotopy sphere $Z$. These are all the connected finite covers in this case.

Indeed, at degree $d$ the cover is $N\# d Z$ where $N$ covers $M$. Euler characteristic and signature give $\chi=2d,\sigma=0$ and hence $a^2=4d$ for the hypothesized complex surface. Lifting metrics gives $R(N)\le dR(M)<128\pi^2 d$. The wall check and (2) give the opposite weak inequality. The same proof applies when $Z$ is any rational homology sphere and the covering monodromy is trivial on that entire factor.

## F3. Exact values and strictness

Let $M$ now be **spin**, with $Y(M)\ge0$. Theorem E of [Track 2](track2_unconditional_even_h1.md) gives a nonzero degree on $M\# E$ and gives an all-metrics solution on $M\# mE\# n(-E)$ in at least one orientation whenever $m+n>0$. The inputs on $E$ are Y Theorem 10.3 [E-cone.tex:196-204], Y Theorem 1.1 [E-introduction.tex:13-28], Y Proposition 11.1 [E-degeneration.tex:13-29] and frozen Theorem A. The output uses D Corollary 4.2, in particular (4.1) [D-thm.tex:62-111], and D Theorem 3.1 [D-purity.tex:51-60], with the spin convention of Track 2. The frozen cover criterion (`paper/applications.tex`, §5, from line 70) applies to solutions, without an order condition.

Kobayashi's connected-sum estimate and nonvanishing now give
\[
      Y(M\# E)=Y(M\#(-E))=-\beta.
\]
For every smooth metric on either sum, $\int(s^-)^2>128\pi^2$, and every conformal class has Yamabe constant strictly below $-\beta$. Otherwise the cover criterion produces exactly the forbidden double cover in F2. The same strict metric and class inequalities hold for the whole positive-length family above, even for $-\beta<Y(M)<0$ by low-energy additivity. In that last range we make no claim of an exact supremum. In particular $M=B_2$ gives the previously missing exact, unattained value at one copy, and strictness at *every* positive length. F1 and F2 themselves are independent of Theorem E. For the original odd-order domain one can use the odd-order argument in Track 2 independently of any change of gauge group.

## F4. A sharp limit for sums separated by round necks

This quantitative statement concerns a specified set of conformal classes. Let $P_1,\ldots,P_k$ be fixed four-manifolds with $Y(P_i)=-b_i<0$. Form a tree of connected sums on coordinate balls with the standard attaching maps. Consider metrics containing disjoint separating round product cylinders $[-L,L]\times S^3$ for all the edges, and all metrics conformal to them. Cutting and capping recovers the indicated smooth $P_i$. Write $d_i$ for vertex valence, $V=2\pi^2$ and $C=12\sqrt V(e^6+e^4)$. For $L\ge4$ we have
\[
 Y([g])\le -\left(\sum_i (b_i-C d_i e^{-2L})_+^2\right)^{1/2}         \tag{3}
\]
when at least one positive part is nonzero. The supremum over this neck class tends to $-\sqrt{\sum_i b_i^2}$ as $L\to\infty$.

**Upper bound.** Use the cylindrical representative. Complete each cut piece by half-infinite round ends starting at the corresponding outer ends of the original cylinders, with coordinate $t\ge0$. Conformally cap them by smooth points. The normalized positive minimizing function $u$ transferred back to the cylindrical metric has $\int u^4=1$ and Yamabe constant $-b'\le -b_i$. On every end it decays with derivatives as $O(e^{-t})$ by smooth compactification and satisfies $-6\Delta u+6u=-b'u^3$. For $w(t)=\|u(t,\cdot)\|_{L^2(S^3)}$, differentiation and Cauchy–Schwarz give $w''\ge w$. There exists $t_0\in[0,1]$ with $w(t_0)^2\le\sqrt V$. The maximum principle on the ray gives $w(t)^2\le\sqrt V e^{-2(t-1)}$ for $t\ge1$.

Use Lipschitz cutoffs of slope one, justified by approximation. On one end increase $\zeta$ from zero to one on $[L-2,L-1]$. Testing by $\zeta^2u$ gives
\[
 b'\int \zeta^2 u^4+\int 6(|d(\zeta u)|^2+\zeta^2u^2)
      =6\int |d\zeta|^2u^2\le6\sqrt V e^{-2(L-3)} .
\]
Now cut $u$ to zero on $[L-1,L]$ on each end by $\chi$. Its conformal numerator on the sum is $-b'\int\chi^2u^4+6\int|d\chi|^2u^2$. The preceding tail bound and the bound on $w$ make this at most $-b_i+C d_i e^{-2L}$. The fourth-power integral is at most one. Normalize each useful test to fourth-power integral one. They have disjoint interiors of support. Taking their coefficients squared proportional to the positive parts in (3) proves the assertion. For $H=E\#(-E)$ this gives a strict gap below $-\beta$ whenever $Ce^{-2L}<\beta(1-1/\sqrt2)$.

**Sharpness of the limit.** Choose near-optimal metrics on the $P_i$ for the negative energy infimum. Prepare the finitely many disjoint ends as in F2 with arbitrarily small cost, arranging equal unit radii by using the same small $\delta$ in all flat balls before scaling. Glue via cylinders of length at least $2L$. Total negative energy is at most $\sum_i b_i^2+\epsilon$. Hölder in the conformal quotient gives the matching lower bound $-(\sum_i b_i^2+\epsilon)^{1/2}$ for this class. This also proves the negative-summand connected-sum lower bound used here. For $k$ copies of either orientation of $E$, the limiting supremum is $-\beta\sqrt k$. In particular, any classes tending above that value by a fixed positive amount must avoid sufficiently long simultaneous round necks.

The unrestricted conclusion for $H$ or $mE$ with $m\ge2$ remains $-\beta\sqrt m\le Y\le-\beta$ with $m=2$ for $H$. Neither the period argument nor (3) forces every maximizing sequence to have round necks. There is no inference of a uniform gap from nonattainment.
