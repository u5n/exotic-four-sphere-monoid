# Chirality, Normalized Monopole Degrees, and Cancellation in Smooth Four-Manifolds

**Haozun Huang** · [ORCID](https://orcid.org/0009-0001-3656-0400) · Version 2.0.0 · 22 December 2026 · Zenodo v2.0.0 DOI [10.5281/zenodo.25509687](https://doi.org/10.5281/zenodo.25509687) · Concept DOI [10.5281/zenodo.25507539](https://doi.org/10.5281/zenodo.25507539)

[Read the paper (45-page PDF)](paper/main.pdf) · [LaTeX master](paper/main.tex) · [Paper-only source ZIP (v2.0.0)](release/paper-v2-source.zip) · [Archived v1.0 release](release/v1-archive/main-v1.pdf) · [Lean statement map](4-lean/README.md) · [MIT license](LICENSE)

Building on the [December 2026 OpenAI preprints](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints) (D, Y, M, X), this monograph develops chirality, scalar-curvature obstructions, lifted even-order monopole degrees, strong connected-sum cancellation, and calibrated meridian variations across the nested monoids $\mathcal{S}\subset\mathcal{I}\subset\mathcal{R}$ of oriented smooth homotopy, integral homology, and spin rational homology four-spheres. Version 2.0.0 is a major expansion of Zenodo v1.0 (`10.5281/zenodo.25507540`, *Chirality, Low-Energy Additivity, and a Stable Rank-Two Free Submonoid of Smooth Homotopy Four-Spheres*, archived in [release/v1-archive/](release/v1-archive/main-v1.pdf)).

## Principal results (Theorems A–G)

| Theorem | Main statement | Paper section |
|---|---|---|
| **A · Chirality** | Every monopole degree satisfies $\nu(E)\ne 0$ and $\nu(-E)=0$; $E\sharp T\not\cong_{\mathrm{or}}(-E)\sharp T$ for every $T\in\mathcal{S}$. | [§2](paper/chirality.tex) |
| **B · Low-energy additivity** | Sharp $G_{iD}$-circle bound $\lvert\mu\rvert^2\ge\lvert\psi\rvert^4/4$ yields a simultaneous degree additive on words with $R<512\pi^2/3$, proving $E\sharp(-E)$ is exotic and $\mathbb{N}^2\hookrightarrow\mathcal{S}$ embeds stably. | [§3](paper/additivity.tex) |
| **C · Unconditional Kähler–Einstein & neck obstructions** | $(S^2\times S^2)\sharp\Sigma$ admits no negative Kähler–Einstein metric for any $\Sigma\in\mathcal{S}$; localized Seiberg–Witten budget $R(N)\ge 32\pi^2 a^2$ rules out negative KE metrics on every finite cover of $M\sharp Z$ ($Y(M)>-\beta$); exact long-neck conformal limit $-(\sum b_i^2)^{1/2}$. | [§4](paper/covers.tex) |
| **D · Lifted spin degrees & even-order $H_1$** | Actual $\mathrm{SU}(2)^4$-bundles modulo $K_0$ remove the odd-order restriction: $\nu_{s\sharp t}(Z\sharp P)=\lvert H_1(P;\mathbb{Z})\rvert^4\nu_s(Z)$, giving two-parameter exotic smoothings on all spun lens manifolds $B_n$—including $B_2$—with exact unattained $Y(B_n\sharp E)=-8\sqrt{2}\pi$; separate arbitrary-$\pi_1$ zero-charge source yields normalized polynomiality of $F=\bar\nu/h$. | [§5](paper/lifted.tex) · [App. A](paper/appendix_transport.tex) |
| **E · Global additive character & equal-Yamabe $\mathbb{N}^{\oplus\infty}$** | Newton-derivative homomorphism $c\colon\mathcal{R}\to\mathbb{Q}^2$ gives strong cancellation modulo arbitrary $T\in\mathcal{R}$ and independent mild summands; spun Seifert spheres $W_p=P_p\sharp E$ ($p\ge 7$) freely generate a stably embedded $\mathbb{N}^{\oplus\infty}\hookrightarrow\mathcal{I}$ all with exact unattained $Y=-8\sqrt{2}\pi$. | [§6](paper/cancellation.tex) |
| **F · Sharp algebraic boundaries** | Optimal collision arities $d+3$ / $d+1$, overlapping-support characterization, Tverberg dichotomy and Dickson uniform stabilizer, polarization into symmetric forms $B_j$, low-energy rank-two barrier, and dual cancellative/idempotent models. | [§7](paper/boundaries.tex) |
| **G · Eight-parameter meridian family** | Calibrated horizontal cusp shears on corners $04,05,07,23$ preserve $(\rho')^2$ identically, yielding $E_{\mathbf v}$ ($\mathbf v\in(\mathbb{Z}^2)^4$) with $\nu(E_{\mathbf v})\equiv\pm 1\pmod 3$, $\nu(-E_{\mathbf v})=0$, and exact unattained $Y(E_{\mathbf v})=-8\sqrt{2}\pi$. | [§8](paper/meridians.tex) |

## Verification and offline check

With Python 3.11+ and [SymPy, PyYAML, and PyMuPDF](requirements.txt) installed, run from the repository root:

```sh
python -B -X utf8 check_release.py
```

The checker replays all exact symbolic and combinatorial verification suites (including [v2\_upgrade/scripts/algebra.py](v2_upgrade/scripts/algebra.py)), validates byte-level SHA-256 locks on all 17 files in [4-lean/](4-lean/README.md) (14 Lean 4.36.0 theorems in `Sweep381` accepted by six kernels, checked strictly offline without invoking Lean), audits the compiled PDF and release metadata, and verifies every [SHA-256 manifest](MANIFEST.sha256).

## Release layout

* **Manuscript:** [paper/main.pdf](paper/main.pdf) built from the thirteen TeX sources in [paper/](paper/main.tex), bundled with `LICENSE` in [release/paper-v2-source.zip](release/paper-v2-source.zip).
* **Archived first edition:** [release/v1-archive/](release/v1-archive/main-v1.pdf) preserves byte-identical v1.0 PDF, build log, `paper1-source.zip`, and manifests.
* **Lean 4 & Palomar v0.4 package:** [4-lean/](4-lean/README.md) (`formalization.yaml`, `comparator.json`, `Challenge.lean`, `Solution.lean`, `Audit.lean`, and six-kernel verification logs, byte-unchanged from v1.0).
* **Proof notes & upstream audit:** [v2\_upgrade/](v2_upgrade/SUMMARY.md) (including the 3,143-line [source ledger](v2_upgrade/source_audit.md) and exact algebra suite), [2-degrees/](2-degrees/Energy.md), [3-monoid/](3-monoid/Orientation.md), and [sources/Survey.md](sources/Survey.md).
