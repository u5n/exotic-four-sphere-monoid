# Strong cancellation, equal Yamabe values and the rank obstruction

Use $\mathcal S$ in the sense of M §1.1 [M-intro.tex:13-29], the oriented monoid of smooth **homotopy** four-spheres. Write $\mathcal I$ for the oriented smooth integral homology four-spheres, and $\mathcal R$ for the oriented smooth spin rational homology four-spheres. The inclusions are on diffeomorphism types and need not be injective on group completions. We distinguish rational rank, equality after a common summand, and actual equality of smooth types. Minus on a manifold denotes reversal.

The [crossed-filling companion proof](crossed_fillings.md) varies all four unit-base meridians and checks the exact scalar bound. Its last section explains why this variation still leaves a rank question.

## G1. Two additive characters from degree values and strong cancellation

Let $\alpha=\nu(E)\ne0$ from frozen Theorem A and Y Theorem 10.3 [E-cone.tex:196-204]. Use the simultaneous normalized $F$ of [Theorem E](track2_unconditional_even_h1.md). Write $p_X(t)$ for the unique rational polynomial with $p_X(n)=F(nX)$ for $n\ge0$. Define
\[
         c(X)=\alpha^{-1}(p_X'(0),p_{-X}'(0)),\qquad
         D(X)=\max\{0,-Y(X)\}.
\]
All calculations of $c$ are relative to the chosen degree. For $d=3L(X)$ the first component is the explicit finite combination
\[
       \frac{1}{\alpha}\sum_{j=1}^{d}
          \frac{(-1)^{j-1}}j\,\Delta^j p_X(0).
\]
This follows by differentiating the binomial basis. For $X+Y$ restrict the polynomial $F(sX+tY)$ to the diagonal and take its linear term. This proves additivity on the **whole** monoid. Reversal swaps components. For $D^2<512\pi^2/3$ the character is $\alpha^{-1}(F(X),F(-X))$ by the word theorem. In particular $c(E)=(1,0)$ and $c(-E)=(0,1)$ by Y Theorem 1.1 [E-introduction.tex:13-28] and frozen Theorem A. Every generator with $Y>-\beta$, $\beta=8\sqrt2\pi$, has both coordinates zero by Theorem E. Thus $c$ splits the plane of $E,-E$ on rational completion, with no extra vector-space basis choice. The formula does not give an algorithm for computing clean counts on arbitrary manifolds.

**Strong cancellation.** Let $T$ be *any* element of $\mathcal R$, including even first homology and infinite fundamental group. Let $A,A'$ independently be sums of spin pieces with $Y>-\beta$. Then an oriented diffeomorphism
\[
  T+A+mE+n(-E)\ \simeq\ T+A'+m'E+n'(-E)                         \tag{5}
\]
implies $(m,n)=(m',n')$. The proof is to apply $c$. Thus translation by any $T$ is injective on the displayed rank-two submonoid even when tested modulo independent mild additions. No assertion about cancellation of $A$ and $A'$ is needed. The proof also gives independence modulo the rational span of mild pieces in the larger group. This strengthens frozen Theorem C at the stabilization step, which there allowed common homotopy spheres.

The same character controls unoriented comparisons. Put $\delta_T=c_1(T)-c_2(T)$ where the subscripts here denote the two coordinates. Reversal in (5) requires
\[
                m'=n-\delta_T,\qquad n'=m+\delta_T .
\]
Consequently translation is injective even on unoriented types on either of the two closed regions $m-n+\delta_T\ge0$ and $m-n+\delta_T\le0$ separately. At the boundary both descriptions give the identical pair. Some restriction is necessary. In $\mathcal S$ take $T=E$, $X=2(-E)$ and $Y=E+(-E)$. The pair $X,Y$ is distinguished even without orientation, whereas $T+X$ and $T+Y$ are reverses. This is an actual failure of the *unoriented comparison with specified orientations used in forming sums*. It is not an oriented noncancellation example, and there is no assumed binary operation on unmarked unoriented types.

**Independent branch.** On $\mathcal S$ alone the linear-term formula uses only frozen Theorem B. With arbitrary $T$ the full assertion uses the all-variable part of Theorem E. For $T$ built from finite positive pieces and homotopy spheres it needs only E3 and the finite branch of E6. None of these statements uses the v1 fixed-index appendix.

## G2. Infinite rank inside integral homology spheres at a single exact Yamabe value

**Theorem.** There exist explicit oriented integral homology four-spheres $W_p$, indexed by the primes $p\ge7$, such that
\[
 Y(W_p)=-8\sqrt2\pi,\qquad
   E,\ -E,\ W_7,\ W_{11},\ W_{13},\ldots
\]
freely generate a countable-rank submonoid of $\mathcal I$ that remains free after **any** common addition in $\mathcal R$. Every displayed generator has the same Yamabe invariant, unattained by any conformal class. Each $W_p$ is an exotic smoothing of an integral homology sphere $P_p$ with $Y(P_p)\ge0$. The additional coordinates are topological. In particular the $W_p$ have nontrivial perfect fundamental groups and give no new homotopy-sphere generator.

**Construction.** Set $\delta=1$ or $-1$ according as $p\equiv1$ or $-1\bmod 6$, and $b=(\delta-p)/6$. Start with a pair of pants times $S^1$. Write $x,y,z$ for the consistently based boundary loops with $xyz=1$ and $h$ for the fiber. Fill the three tori by solid tori along the primitive slopes $(2,1),(3,-1),(p,b)$ in these bases. Call the oriented closed three-manifold $Q_p$. Its fundamental group $\Gamma_p$ has $h$ central and
\[
              xyz=1,\quad x^2h=1,\quad y^3h^{-1}=1,\quad z^p h^b=1.
\]
These are exactly the relations from van Kampen. The abelian relation matrix with diagonal entries $2,3,p$ in the first three rows, last column $(1,-1,b,0)^t$ and last row $(1,1,1,0)$ has determinant $-(p+6b)=-\delta$. Hence $Q_p$ is an integral homology sphere. Set
\[
    P_p=\partial\big((Q_p\setminus\operatorname{int}B^3)\times D^2\big),
                \qquad W_p=P_p\# E .
\]
The punctured three-manifold is an integral homology ball. Poincaré–Lefschetz duality for its product with $D^2$ shows that $P_p$ is an integral homology four-sphere. It is spin by mod-two cohomology. The pieces of the boundary are the product with $S^1$ and $S^2\times D^2$. Van Kampen kills just the product circle, so $\pi_1P_p=\Gamma_p$. Disk reflection reverses the orientation of $P_p$.

**Collapse with bounded negative part.** Give the punctured three-manifold a fixed metric with a unit round product collar. Cross with a circle of radius $\epsilon$. The scalar curvature is the original scalar curvature and the integrated square of its negative part is $O(\epsilon)$. Cap by the product of the unit sphere with a disk of metric $dr^2+f_\epsilon(r)^2d\theta^2$. Take $f_\epsilon(r)=\epsilon f(r/\epsilon)$, with $f$ smooth concave, equal to $r$ near zero and constant one near its far end. Such a function is obtained by integrating a nonincreasing cutoff from one to zero, rescaling its argument so its integral is one. The disk has nonnegative Gauss curvature, and the product collars agree exactly. Hence $R(P_p)=0$. This is a direct metric argument for the standard spinning construction, compare [the topology of spun three-manifolds](https://msp.org/pjm/1988/131-2/pjm-v131-n2-p12-s.pdf). It requires no assumption of positive scalar curvature on $Q_p$.

By [Track 3, F3](track3_yamabe_double_cover.md), $Y(W_p)=-\beta$ with no attaining conformal class. In fact $P_p$ and $W_p$ are homeomorphic by replacing the homotopy-sphere summand topologically, as in D §4.1 [D-thm.tex:143-145], and their distinct Yamabe invariants distinguish their smoothings. The sign of $Y$ is unnecessary for the independence calculation that follows.

**Triangular detection by finite groups.** For each prime $r\ge7$ put $J_r=PSL_2(\mathbb F_r)$ and
\[
          N_r(X)=|\operatorname{Hom}(\pi_1X,J_r)|.
\]
This positive finite integer multiplies under connected sum, since maps out of a free product are independent. There is no division by conjugacy. We need two facts.

* $N_p(P_p)>1$. In $J_p$ take the images of
  \[
       S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
       T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
  \]
  Map $(x,y,z,h)$ to $(S,ST,T^{-1},1)$. The relations follow from $S^2=(ST)^3=-I$ before projectivization, $T^p=I$ and the product relation. The map is nontrivial.
* $N_r(P_p)=1$ if $p>r$. Indeed $|J_r|=r(r^2-1)/2$ by choosing the first column, a determinant-one second column, and quotienting by $\{\pm I\}$. No larger prime divides this order. In the image of any representation $z^p$ is central, so $z$ is central by coprimality. Then $xy=z^{-1}$ is central and $x,y$ commute. The image is abelian, hence trivial by the determinant calculation.

For a purported equality after a common $T_0$, cancel the positive integer $N_r(T_0)$ for each test. At the least prime with unequal multiplicities, earlier factors cancel, all later factors contribute one and the diagonal factor is greater than one. This contradicts equality. Thus every $W_p$ multiplicity agrees. Applying G1 gives both remaining coordinates. These two arguments work after clearing denominators and torsion as well. In fact freeness for $W_p$ alone after arbitrary common connected sum follows from the finite tests for *any* closed four-manifold as stabilizer. For the full list the $E$ coordinates require a spin rational homology stabilizer.

**Fixed first homology variant.** Add $B_2$ once to every $W_p$. All these manifolds have $H_1=C_2$, $Y=-\beta$, and all are homeomorphic, respectively, to $B_2\# P_p$. For a relation among their sums after adding any common stabilizer, mod-two first Betti number recovers the total multiplicity. Cancel the resulting common powers of $N_r(B_2)$ before triangular detection. This gives another stable free family with a common value and fixed abelianization on the generators. It does not fix the full group. Within *one* fixed homeomorphism type the two-dimensional family of E7 is the smooth result.

## G3. A precise rank-three test within homotopy spheres

Let $V=\mathbb Q\otimes\operatorname{Gr}(\mathcal S)$, and $U=\langle[E],[-E]\rangle$. All results in this section use only the homotopy-sphere inputs of v1. A polynomial statistic here means polynomiality jointly on all finite nonnegative lists with their translates. The cancellation lemma of `paper/applications.tex` lines 3–15 identifies its value on equal rational group images, also after arbitrary translations.

**Polarization lemma.** Such a statistic $f$ with $f(0)=0$ defines symmetric rational multilinear forms $B_j$ on $V$. On the span of any finite list they vanish for all $j$ above the degree of the origin polynomial on that list, and
\[
                 f(X)=\sum_{j\ge1}B_j([X],\ldots,[X]).
\]
For a tuple $X_1,\ldots,X_j$ use $1/j!$ times the coefficient of $t_1\cdots t_j$ in $f(\sum_i t_iX_i)$. Independent variables are used even for repeated entries. Replacing a slot by a sum identifies its coordinate with two equal coordinates. Only the terms linear in that common coordinate contribute, proving additivity in the slot. This passes through group completion and rationalization, including all relations. On a finite list evaluation on basis tuples recovers exactly the homogeneous parts by the multinomial formula. Polynomial identities on a nonnegative integer grid hold identically by iterated univariate interpolation.

Apply this to the frozen degree. Its restriction to $U$ is linear by Theorems A–C. Hence any nonzero mixed coefficient of order at least two on a list of homotopy spheres proves rank at least three, and some member $Z$ of that very list gives a stable free triple $E,-E,Z$. In particular a witness $F(P+Q)-F(P)-F(Q)\ne0$ with $P,Q\in\mathcal S$ suffices. Conversely, if $\dim V=2$, every degree satisfying the frozen word theorem is linear on $\mathcal S$ and determined solely by $\alpha$ and the two coordinates. Even the restrictions of different normalized choices with this value on $E$ must agree. A discrepancy between two such choices would itself prove rank three.

There is a quantitative constraint on this strategy. Let $V_{<a}$ be the rational span of classes with $R<a$. For $a=512\pi^2/3$, every $B_j$ with $j\ge2$ vanishes identically on $(V_{<a})^j$. More generally for integer $b\ge1$, let $a=128\pi^2 b/3$. All tuples in $V_{<a}$ use finite generating lists with $L\le b-1$, so $B_j$ vanishes there for $j>3(b-1)$, improved to $j>b-3$ for $3\le b\le6$ by frozen Theorem B. This is a restriction on **stable rational decompositions** into pieces of bounded energy. In particular nonlinearity on a proposed new class forces an obstruction to every such low-energy decomposition. It gives no lower bound on a stable rank from mere differences in energy.

**Sharp scalar obstruction.** On a family of pieces all below the affine threshold, the two oriented values of one degree and all of their low-piece translates can distinguish at most two rationally independent multiplicities. Indeed form the two-row rational matrix of their values and their reversed values. With three or more columns it has a nonzero integral kernel vector, obtained by clearing denominators. Positive and negative parts give two distinct nonnegative words, admitting the empty word, with identical data even after every such translation and powering. Any polynomial postprocessing of these same data also agrees. The bound is attained by $E,-E$. This says nothing about an additional independent invariant or translation by an arbitrary high-energy base. A different log surface with a different nonzero *scalar* would not by itself overcome this obstruction.

**A small alternative to asymptotic tests.** Take any three distinct members $Y_i$ of the unoriented disjoint-support family of M Theorem 1.2 [M-intro.tex:99-117]. Either one gives a stable free triple with $E,-E$, or a pair of disjoint words on just those three labels is genuinely distinct even unoriented and becomes equal as oriented manifolds after a common homotopy-sphere summand, possibly after a common positive power first. Indeed if all three classes lie in $U$, take their $c$ columns $v_1,v_2,v_3$. At matrix rank two a relation has coefficients
\[
        (\det(v_2,v_3),\det(v_3,v_1),\det(v_1,v_2)).
\]
At rank one use a two-column relation and at rank zero a singleton. Clear denominators and then kill the torsion order of the resulting integral group difference. Its positive and negative parts give disjoint words, still distinguished by M. The definition of the integral completion produces a common summand. If some class lies outside $U$, the three independent vectors already separate all words with these generators. For the special case of a single $Y_i$ with $Y(Y_i)>-\beta$, the alternative is a free triple or actual absorption $W+dY_i=W$ for some $d>0$, since both coordinates vanish. This refinement uses the fixed plane, whereas the frozen Tverberg alternative used the rank of an entire submonoid. It does not select a branch or compute a geometric $W$.

## G4. Boundaries of the inference

There is even a cancellative model with the same scalar collisions. Take the free commutative monoid on $e,\bar e,z_1,\dots$ with reversal swapping the first two and fixing all $z_i$. Compare it with $\mathbb N^2\times(\{\infty\}\cup\mathbb N_{>0},\min)$, with $e,\bar e$ the two coordinate vectors at $\infty$ and $z_i=(0,0,i)$. Use the first coordinate as the statistic and give $e,\bar e$ energy $\beta^2$ and $z_i$ energy zero in both models. Extend the energy to be $\beta^2$ precisely when a coordinate is nonzero. This respects the connected-sum upper bound on negative square, the vanishing implication and the word and degree bounds. The disjoint-support separation of the $z_i$ holds in both. Every translated scalar polynomial on named words agrees between the models. In the second model the $z_i$ are idempotent, the rational completion is exactly the plane and no free triple exists. Indeed on any three proposed generators take a coordinate relation and add one copy of each generator on both sides to equalize minima. The first model is cancellative of infinite rank. Thus those scalar and disjoint-support axioms alone cannot choose even between the two extreme behaviors.

Finally the unchanged gauge equations on $S^2\times S^2$ do not define a zero-dimensional count at $q_*$. Substituting the ASD index and the additional $24\widehat A=-3\sigma$ from the Dirac symbol of D §2.2 [D-eq.tex:81-94] gives
\[
 -4(q_A+q_B+q_C)-24q_D-12(1-b_1+b^+)-3\sigma .
\]
At $q_*$ this is $-12$ on that stabilization. The first obstruction to this particular count is its dimension. No wall-crossing formula or two-step stabilization lower bound follows. The abelian argument of Track 3 uses a different spin-c class of positive square and has no such wall. No new $\mathbb{CP}^2$ or $S^2\times S^2$ smoothing is claimed.
