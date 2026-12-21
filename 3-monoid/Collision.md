# Sharp arity in the collision lemma

**Result.** The $d+3$ in [M Lemma 5.1, pp.15–16](../sources/Anchors.md) is optimal as soon as the charge group has positive free rank. The exact answer for a finite charge group is $d+1$. Sharpness still holds with the simultaneous translation invariance coming from total charge zero. This is a statement about the listed collision identities. The counterexamples are regular functions, with no claim that a diffeomorphism realizes them.

## Hypotheses

Let $K$ be algebraically closed of characteristic zero, $U$ diagonalizable of finite type, $C=\pi_0(U)$ of order $d$, and $A=K^D$ for a finite nonempty set $D$. Require $F_n:A^{\otimes n}\to K[U^n]$ through arity $N$, $F_0=1$, symmetric in the simultaneous variables and inputs. A unit deletes its variable, setting two variables equal multiplies their inputs, and
\[
 \operatorname{CT} F_n(f_1,\ldots,f_n)=\prod_i\operatorname{CT} F_1(f_i).
\]
The constant term is for all characters of $U^n$, including the torsion. The threshold means the least $N$ forcing every idempotent $e$ to have $p=\operatorname{CT} F_1(e)\in\{0,1/d,\ldots,1\}$ for all finite $D$.

## Sufficiency

For $n\le N-2$ replace one indicator input by two and three copies, keeping other variables fixed. The resulting functions $H_j$ obey $H_3(s,s,t)=H_2(s,t)$ and $H_j(t,\ldots,t)=H_1(t)$. Differentiating in the last slot on the full diagonal identifies the two last differentials $\eta$. By symmetry $dH_1=2\eta=3\eta$. Thus the function is constant on each torus component in this variable. Indicators span, so $F_n$ factors through $C^n$. For finite $U$ this holds in every arity. In either proposed range this supplies component functions through $d+1$. Their constant terms are their averages by finite character orthogonality.

For a shorter last step let $b_j$ be the sum of $F_j(e,\ldots,e)$ over **ordered distinct** components, with $b_0=1$. Sorting all tuples by the partition of their positions into equal components gives
\[
 (dp)^n=\sum_{j=0}^n {n\brace j} b_j
\]
by collision and the constant-term rule. Comparing with the expansion of $x^n$ in falling factorials and using the unit diagonal yields $b_j=(dp)_{\underline j}$. There are no $d+1$ distinct components. Hence $(dp)_{\underline{d+1}}=0$. ∎

## Sharpness

Take $A=K^{\{0,1\}}$ with basis $1,e$ where $e$ is the indicator of $1$. Fix $p=1/(d+1)$, outside the grid. It suffices to define symmetric functions $H_n$ for all-$e$ inputs. Use deletion for each unit and extend multilinearly. This automatically gives every unit, mixed collision and mixed constant-term rule once the all-$e$ rules hold.

On any list of arguments occupying exactly $j$ different components, set the baseline value to
\[
 B_j=\frac{(dp)_{\underline j}}{(d)_{\underline j}},\qquad 0\le j\le d.
\]
It is unchanged when two identical arguments merge. The same partition count gives constant term $p^n$ for every $n\le d$. This proves necessity for finite $U$.

Now assume positive torus rank. Split $U$ as a torus times the finite component group and use one torus coordinate $z$. Define
\[
 q(x,y)=(1-x/y)(1-y/x).
\]
This symmetric Laurent polynomial vanishes at coincidence, has constant term two and is invariant under common scaling. The following additions to the baseline vanish outside the stated component patterns. Component patterns are clopen, so these prescriptions are regular.

* In arity $d+1$, when all $d$ components occur, exactly one is doubled. Add $a q(x,y)$ using its two coordinates. Averaging over components gives a nonzero coefficient of $a$, namely $2d(d+1)!/(2d^{d+1})$. Choose $a$ uniquely to give constant term $p^{d+1}$. Any coincidence forces the correction to vanish.
* In arity $d+2$ with all $d$ components present, there is either a triple or two doubles. For a triple add $a(q(x,y)+q(x,z)+q(y,z))/2$. For doubles add $a(q(x,y)+q(z,w))$. In either case any coincidence specializes this to the preceding correction. If some component is missing, merging equal arguments cannot restore it, so zero is compatible.
* Finally add in arity $d+2$, **only** on the all-components pattern with a triple, a scalar multiple of $q(x,y)q(x,z)q(y,z)$ on that triple. It vanishes on every diagonal there. Its Laurent constant term is six, since it is a Vandermonde determinant times the same determinant at the inverse variables and exactly six equal-permutation terms survive. The component pattern has positive rational frequency, including when $d=1$. Choose this last scalar to give constant term $p^{d+2}$.

All choices respect translation by $U$, since they use only the partition into components and coordinate ratios. This realizes $p$ outside the grid through $d+2$ and proves optimality. ∎

## All-arity scalar classification

If all arities exist, the functions factor through components. Let $\Omega=D^C$ be the assignments of a donor tuple to every component. They correspond exactly to normalized **signed** $K$-weights on $\Omega$ whose pushforward under the histogram map is a point mass. For translation invariant profiles also require invariance under translation of the component labels.

**Proof.** Evaluate $F_d$ on one copy of each component and use the basis of point indicators to define weights on assignments. Permutations remove ordering dependence. Merging repeats and inserting missing units now express every $F_n$ as the weighted sum of products $\prod_i f_i(\omega(c_i))$. Conversely this formula has all collision and unit properties. If $h_a$ counts occurrences of $a$, averaging over the independent components gives the moments of $h_a/d$. The product rule says each polynomial moment is evaluation at the first-moment vector. By sufficiency each coordinate lies on the grid and the sum is one. Lagrange interpolation on this finite grid forces histogram pushforward equal to that point mass. Conversely that pushforward gives the product rule. Translation invariance is equivalent to invariance of the weights by testing at the distinct components. ∎

Only the **sum** of weights over an unwanted histogram must vanish. Positivity of the underlying weights is not asserted. This distinction prevents an inference of permutation matching between donor and recipient summands.

[Overlap and translation tests](Separation.md) · [Exact calculations](check.py) · [Run](run.log)
