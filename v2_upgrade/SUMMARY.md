# v2 research handoff

**22 December 2026 UTC.** This folder contains proof notes and checks for one prospective revision. The frozen manuscript has not been edited. The strongest low-risk addition is the obstruction to a negative Kähler–Einstein metric on the order-two cover. The central gauge-theory proposal is a lifted spin degree with an exact character factor. The strongest new result on the actual crossed fillings is an extension across all unit-base meridians, subject to the geometric checks identified below.

## What can go into the revision

Here “direct” means a proof from the cited mathematical results with no extra transfer hypothesis. “Proof extension” means that the new argument reuses and modifies a cited proof outside its printed domain. Neither designation means independent refereeing of the December preprints. The Python checks do not certify analytic theorems.

| Result | Assessment and integration point |
|---|---|
| [F1–F2, period and localization arguments](track3_yamabe_double_cover.md) | **Direct.** Place after the double-cover criterion of frozen C. The order-two cover $(S^2\times S^2)\#2Z$ has no negative Kähler–Einstein metric for any homotopy sphere $Z$. More generally $Y(M)>-\beta$ obstructs such a metric on every connected finite cover of $M\#Z$. This part stands independently of the gauge extension. |
| [E1–E3, E5–E7, finite positive case](track2_unconditional_even_h1.md) and [proof ledger](source_audit.md) | **Proof extension proposed as Theorem E.** The old even-order proviso is replaced by a lifted category, a gauge sign argument, and a proof-interval audit. The finite positive product and the even cyclic examples require no new perturbation at zero. Review the lifted patching, determinant comparison and through-face conventions before incorporation. |
| [E4 and the full normalized law](track2_unconditional_even_h1.md) | **Separate proof extension.** At a toral flat with nonzero normal kernel an equivariant first derivative is prescribed. This is the extra step for arbitrary fundamental groups. Review this local construction, including its continuation to the remaining faces, separately. It does not enter the finite branch. |
| [G1 and G2](track1_infinite_rank.md) | The all-variable law gives strong cancellation of the $E,-E$ coordinates under any common spin rational homology addition. The finite-group tests give a countable free family in integral homology spheres. Its **additional generators have nontrivial fundamental groups**. The exact common value on the spun examples uses E4. |
| [H1–H5, crossed fillings](crossed_fillings.md) | **Separate proof extension of Y.** Varying the four unit-base meridians gives eight integer parameters. The proof uses calibrated replacement on four ordinary corner disks, cyclic reduction, and the frozen orientation obstruction A. Audit the framed transport from each corner to the corresponding cap and the matching of canonical fields under the shear. No claim of distinct unmarked types follows from the number of parameters. |
| [F3–F4, exact values and neck bounds](track3_yamabe_double_cover.md) | F3 gives $Y(E\#M)=-\beta$ with nonattainment for spin rational homology spheres with $Y(M)\ge0$. For $M=B_{2k}$ only the finite branch is needed. F4 is a direct conformal test estimate, sharp as the prescribed simultaneous round necks grow. |
| [G3–G4, rank test and limitation](track1_infinite_rank.md) | **Direct from frozen A–D.** Add a short polarization argument following the rank-two theorem. A nonzero higher coefficient would certify a stable triple in the homotopy monoid. A single pair of affine scalar values cannot do so. The two models show why the available separation data alone cannot choose a cancellation branch. |

## Recommended central statement

For an oriented spin rational homology four-sphere $P$ admitting positive scalar curvature and having finite fundamental group, and a lifted clean base $Z$, the proposed spin count satisfies
\[
        \nu_{s\#t}(Z\#P)=|H_1(P;\mathbb Z)|^4\nu_s(Z).
\]
For the spun lens manifold $B_n$, every $n$ including $2$, and $W=B_n\#mE\#l(-E)$, the two oriented averages are $n^4\nu(E)(m,l)$. This gives a two-parameter set of homeomorphic smoothings at fixed $n$, with unordered multiplicities classifying the displayed unoriented types. For every $m+l>0$ all metrics satisfy $\int(s^-)^2>128\pi^2$. At $m+l=1$ the common supremum is exactly $-\beta=-8\sqrt2\pi$. In particular $B_2$ contributes sixteen framed points and equality is impossible even without a condition on the deck action.

For the more general theorem normalize the degree by $|H_1|^4$ **before** taking differences in rational homology sphere variables. Otherwise even the sequence obtained by repeating $B_2$ after $E$ is exponential. Keep the proof of the stronger zero-coefficient identity separate from the finite branch. All new statements concern actual lifted gauges. The construction allows a spin-independent extension and does not distinguish two spin structures on the same smoothing.

## Scope and assessment

The project now has a possible unified theme of normalized degrees, cancellation and equality obstructions. The finite product and order-two result materially expand the original domain. The arbitrary-stabilizer and meridian results would carry more weight if their local comparisons survive a second mathematical reading. I would integrate the direct results first, then the finite branch, then consider the two separate extensions. A numerical journal score or prediction of acceptance cannot be justified from the available checks.

No stable $\mathbb N^3$ in **homotopy** spheres, explicit **oriented** noncancellation pair, or general two-step stabilization lower bound was obtained. Nor is the unrestricted value of $Y(E\#(-E))$ determined. The interval remains $[-16\pi,-8\sqrt2\pi]$. For the constrained long-neck supremum the lower endpoint is the limit. Nonattainment of the upper endpoint by a single class cannot narrow that interval.

## Evidence and reproduction

* [Source ledger](source_audit.md) and [line-level permalinks](logs/anchors.tsv) identify the D/Y/M inputs. The ranges index 3,143 lines in D §§5–11. Coverage is a provenance check, not a verification of each analytic inference.
* [Search report](novelty_check.md) lists three six-channel passes, the rate-limit recovery and supplemental reads. There was no direct competing result in the sampled material. There is no priority guarantee.
* [Exact checks](scripts/algebra.py) use symbolic identities and finite enumerations. [Offline checker](scripts/check.py) also checks the frozen root receipt, the 22 files in the two requested v1 manifests, the 48 local upstream TeX blobs, source ranges and survey consistency. A dated run is recorded in [verification.log](logs/verification.log). Python 3.13 and SymPy 1.14 were used. From the present folder, run

```powershell
python -B -X utf8 scripts/check.py
```

The check is read-only in its default mode. After editorial changes to the proof notes, the optional `--index` flag rebuilds only the v2 line index. The live scripts require Requests and record new public reads separately. No old release manifest has been resealed. No Lean compilation, sweep work, external posting or registry operation is part of this handoff.
