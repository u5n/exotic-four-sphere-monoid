# Chirality, Low-Energy Additivity, and a Stable Rank-Two Free Submonoid of Smooth Homotopy Four-Spheres

**Haozun Huang** · [ORCID](https://orcid.org/0009-0001-3656-0400) · 22 December 2026 · Preprint

[Read the paper · 34 pages](paper/main.pdf) · [LaTeX](paper/main.tex) · [Paper-only source ZIP](release/paper1-source.zip) · [Lean statement map](4-lean/README.md) · [MIT license](LICENSE)

Let $E$ be the oriented crossed filling in the [OpenAI preprints](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints). The paper proves, using the cited results and construction, that for every smooth homotopy four-sphere $T$,

$$
mE+n(-E)+T \cong_{\mathrm{or}} pE+q(-E)+T
\quad\Longrightarrow\quad (m,n)=(p,q).
$$

Thus connected sum gives a stable copy of $\mathbb N^2$. In particular $H=E\#(-E)$ is exotic. The words $rE+sH$ remain distinct when orientation is forgotten after forming the sum.

**Verification scope.** The [local Lean 4.36.0 run](4-lean/run.log) records six kernel acceptances for the 14 algebraic targets of `Sweep381`. The analytic and geometric proofs are in the paper. Theorems A–D are independent of Appendix A, the even-order extension and the sweep project.

## Offline check

With Python 3.11 or later and [SymPy, PyYAML and PyMuPDF](requirements.txt) installed, run from this directory

~~~sh
python -B -X utf8 check_release.py
~~~

The [checker](check_release.py) replays six exact Python tests, checks the saved Lean evidence, reads the manuscript and metadata, compares the archived survey records, and verifies [SHA-256 checksums](MANIFEST.sha256). It invokes neither Lean nor a live search. The Windows Comparator run used trusted local exports without sandbox isolation. In the public log four absolute path prefixes are replaced with `<scratch>/`. Source and export hashes are unchanged. See [reproduction and limits](4-lean/README.md#2-palomar-project-and-verification).

The optional `--cache CACHE --tex-root TEX_ROOT` audit also requires the pinned source checkout, original files and normalized TeX inputs. The default command uses the saved records. For maintainers, `--seal` refreshes the TeX archive and manifests after the checks.

## Reading guide

| Result | Main argument | Supporting notes |
|---|---|---|
| [A · Chirality](paper/main.pdf#page=5) | A sharp stabilizer bound and a local curvature obstruction give $\nu(E)\ne0$ and $\nu(-E)=0$ for every degree of D. | [Orientation](3-monoid/Orientation.md) · [Audit and counterexamples](3-monoid/OrientationAudit.md) |
| [B · Low energy](paper/main.pdf#page=11) | The sharp circle estimate gives a simultaneous degree additive on words when **each piece** has $\max(0,-Y)^2<512\pi^2/3$. The cyclic-base conclusion has no exceptional positive multiplicity. | [Energy](2-degrees/Energy.md) · [Affine](2-degrees/Affine.md) |
| [C · Stable separation](paper/main.pdf#page=19) | Two orientation values recover multiplicities under common addition. Applications include punctures, at most one exceptional slope and a double-cover criterion for attainment. | [Rays](3-monoid/Rays.md) · [Limits, §1](2-degrees/Limits.md) |
| [D · Collision data](paper/main.pdf#page=23) | The optimal scalar arities are $d+3$ and $d+1$. An overlap criterion and a quantitative alternative for the knot-bar submonoid specify what these methods detect. | [Collision](3-monoid/Collision.md) · [Separation](3-monoid/Separation.md) |
| [Appendix A](paper/main.pdf#page=31) | The arbitrary-energy improvement uses an additional index-zero argument. | [Perturbation](2-degrees/Perturbation.md) |

The [source index](sources/Anchors.md) and [archived survey](sources/Survey.md) record the reference versions and the scope of the literature checks. The mathematical arguments are subject to independent review. The rank of the full knot-bar family and its cancellation problem remain open here.

## Release files

* Build the manuscript from `paper/` with `tectonic --untrusted --keep-logs main.tex` and an available TeX bundle. The [recorded build](paper/main.log) used Tectonic `0.17.0+20260731` with `SOURCE_DATE_EPOCH=1797897600`. A second build from the ten TeX files in the ZIP and the same cached bundle reproduced the PDF byte for byte. The only other archive entry is the license.
* The [Palomar v0.4 record](4-lean/formalization.yaml) identifies the project, people, sources and automation. See the [preprint metadata](release/HEXAGON_ZENODO_METADATA.md) for citation details.
* Two of the six regression scripts concern auxiliary algebra. The companion manuscripts on sweep operators and even-order homology are separate from this release.
