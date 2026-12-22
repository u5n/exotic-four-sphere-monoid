# Chirality, Normalized Monopole Degrees, and Cancellation in Smooth Four-Manifolds

| Field | Entry |
|---|---|
| Resource | Preprint in English · Version 2.0.0 (Zenodo v2.0.0 `10.5281/zenodo.25509687`; major upgrade of v1.0 `10.5281/zenodo.25507540`) |
| Concept DOI | [10.5281/zenodo.25507539](https://doi.org/10.5281/zenodo.25507539) |
| Author | Haozun Huang |
| ORCID | [0009-0001-3656-0400](https://orcid.org/0009-0001-3656-0400) |
| Manuscript date | 22 December 2026 |
| arXiv subjects | math.GT (primary), math.DG (secondary) |
| MSC 2020 | 57R55 (primary), 53C21, 57R57, 20M14 |
| Keywords | homotopy four-spheres, exotic four-spheres, monopole degree, Yamabe invariant, connected-sum monoid, negative Kähler–Einstein metrics, even-order first homology, spun lens spaces, integral homology four-spheres, calibrated meridian replacement |
| License | [MIT](../LICENSE) |
| Manuscript | [PDF](../paper/main.pdf) · [TeX source bundle (v2.0.0)](paper-v2-source.zip) · [Archived v1.0 PDF](v1-archive/main-v1.pdf) |
| Repository | `https://github.com/u5n/exotic-four-sphere-monoid` |

## Abstract

Let $E$ be the oriented crossed filling in the December 2026 OpenAI construction of exotic homotopy four-spheres. We prove that every monopole degree vanishes on $-E$ while remaining nonzero on $E$, and construct a simultaneous low-energy additive degree under individual curvature threshold $R < 512\pi^2/3$; hence $E\sharp(-E)$ is exotic and $E,-E$ generate a stably embedded rank-two free submonoid of smooth homotopy four-spheres. Independently of gauge-group extensions, we prove by period stretching and a localized Seiberg–Witten curvature budget $R(N)\ge 32\pi^2 a^2$ that $(S^2\times S^2)\sharp\Sigma$ admits no negative Kähler–Einstein metric for any homotopy four-sphere $\Sigma$, obstructing negative Kähler–Einstein metrics on every finite cover of $M\sharp Z$ whenever $Y(M)>-8\sqrt{2}\pi$, and determine the exact long-neck conformal limit $-(\sum b_i^2)^{1/2}$. Lifting the gauge equations to actual $\mathrm{SU}(2)^4$-bundles removes the odd-order homology restriction: for every positive-scalar-curvature spin rational homology four-sphere $P$ with finite $\pi_1$, the clean product law scales by $|H_1(P;\mathbb{Z})|^4$, yielding two-parameter exotic smoothings on all spun lens manifolds $B_n$—including $B_2$—with exact unattained Yamabe invariant $-8\sqrt{2}\pi$. Normalizing by $|H_1|^4$ produces a global additive character $c\colon\mathcal{R}\to\mathbb{Q}^2$, strong cancellation modulo arbitrary spin rational homology stabilizers, and an explicit countable-rank free submonoid $\mathbb{N}^{\oplus\infty}$ of integral homology four-spheres sharing the unattained Yamabe invariant $-8\sqrt{2}\pi$. We also establish sharp collision arities, polarization barriers, and an eight-parameter family $E_{\mathbf v}$ of exotic chiral homotopy four-spheres via calibrated meridian replacements.

## Related work and verification

Inputs are the [December 2026 OpenAI preprints](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints) (D, Y, M, X) and LeBrun (1995). Version 2.0.0 integrates unconditional negative Kähler–Einstein obstructions and local curvature budgets (Theorem C), lifted spin degrees removing the odd-order homology restriction across all spun lens manifolds $B_n$ including $B_2$ (Theorem D), a global additive character with strong cancellation and an equal-Yamabe countable-rank free submonoid $\mathbb{N}^{\oplus\infty}\hookrightarrow\mathcal{I}$ (Theorem E), polarization and axiomatic rank barriers (Theorem F), and an eight-parameter calibrated meridian family $E_{\mathbf v}$ (Theorem G). The [Lean 4 supplement](../4-lean/README.md) (`Sweep381`, byte-unchanged from v1.0) checks fourteen algebraic statements across six kernels, and `check_release.py` replays all exact symbolic verification suites offline. See Section 9 of the paper for formal verification scope, reproducibility, and acknowledgments.
