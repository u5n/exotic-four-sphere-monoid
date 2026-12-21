# Sweep381 · trace moments, charge support and stable multiplicities

**Status.** Fourteen named theorems proved in Lean 4.36.0. The [challenge](Challenge.lean) and [solution](Solution.lean) each contain complete proofs. [Comparator](comparator.json) accepted the two exported modules with all six bundled checkers, including con-ron, in [this run](run.log). There is no placeholder, custom axiom or native decision procedure in the local Lean sources. [Audit](Audit.lean) prints each theorem's actual dependencies, contained in propext, Classical.choice and Quot.sound.

The files are closely related. The challenge derives the vanishing lemma via a grid argument and the solution uses direct elimination. Other proofs often coincide. The six checkers validate exported proof terms against a shared specification. The geometric hypotheses remain informal.

## 1. Statement map

All entries use namespace **Sweep381**. The [source index](../sources/Anchors.md) gives the original conventions.

| Declarations | Formal content | Interface and limits |
|---|---|---|
| polarized, determinant_trace, double_pass | Three identities for arbitrary two-by-two matrices over a commutative ring | The common-parameter trace identity in F 4.4 has this matrix model. No matrix realization is asserted for arbitrary sweeps. |
| pseudo_step | Derivation of the doubled recurrence for an abstract cyclic function on a monoid satisfying the polarized relation | Specialization to a genuine pseudocharacter does not require diagonalizability. Division by two stays outside this statement. |
| paired_step | Second-order recurrence for the square of the power trace minus twice the determinant power | Valid even for singular matrices. For a unit determinant in the sense of an invertible scalar, normalize by its powers to recover the paired relation. |
| moment_zero, paired_detect, paired_sharp | Elimination of weighted moments on nonzero field elements, detection in orders 1 through $rs$ in characteristic zero, sharpness given a root of exact order $rs$ | This proves the finite residue calculation in the separate trace note. The passage to valuations, existence of the roots in the example and geometric interpretations lie outside the formal statements. |
| grid_support | Matching moments through the cardinality of a finite node set forces the evaluation point to be a node, with nonzero total mass | The final finite-grid argument of M Lemma 5.1. No positivity assumption. The diagonal differentiation and Laurent counterexamples are separate mathematical proofs. |
| cancel_tail, invisible_stabilizer | A vanishing forward difference and a zero positive tail imply zero at the origin. A common stabilizer is invisible to every statistic satisfying the stated difference hypothesis. | Applies to D 4.1 polynomiality. It neither constructs the statistic nor proves cancellation in the sphere monoid. |
| forced_witness | For arbitrary positions, if retaining any two of the three designated witnesses must include every negative position, then the three witnesses coincide and that position is unique. | This is the combinatorial step of [Affine §4](../2-degrees/Affine.md). The hypothesis on omission comes from the product of currents. |
| charge_collapse | For a finite set of four-component integer charges of total sum $-3$, all positions other than the single possible negative one vanish if its sum is at least $-3$. | The energy bound implies this lower bound. The formal result works without a bound on the size of the finite set. |
| stable_rank_two | In an additive commutative monoid, two generators with an additive swap are stably distinguished by ordered multiplicities if a statistic is additive on their words, has one zero and one nonzero value, and has vanishing high differences along common tails. | The precise implication used in [Orientation §4](../3-monoid/Orientation.md) with a common summand. Geometric existence of the statistic, the two orientation values, and the extension to different mild additions are outside this Lean declaration. |

## 2. Palomar project and verification

[Formalization metadata](formalization.yaml) · [MIT license](LICENSE) · [Paper, §7](../paper/main.pdf#page=29) · [Checksums](MANIFEST.sha256)

Use the following repository-relative paths for the combined repository under [Sections 6.1–6.2 of the submission guide](https://github.com/PalomarRegistry/PalomarPolicy/blob/e82841006f41e7f9d7504869134b7989e3a73d07/CONTRIBUTING.md#61-a-lean-project-below-the-repository-root).

| Field | Value |
|---|---|
| Selected project | `4-lean` |
| Metadata | `4-lean/formalization.yaml` |
| Comparator configuration | `4-lean/comparator.json` |
| Repository license | [LICENSE](../LICENSE), identical to the project copy |
| Author and responsible maintainer | [Haozun Huang](https://orcid.org/0009-0001-3656-0400), GitHub `u5n` |

### Format audit, 22 December 2026

The [pinned guide, Sections 2 and 3](https://github.com/PalomarRegistry/PalomarPolicy/blob/e82841006f41e7f9d7504869134b7989e3a73d07/CONTRIBUTING.md) and [template](https://github.com/PalomarRegistry/PalomarTemplate/blob/40509cb5b9a2721d6b662ad4f44dcb59e1b7d3b6/formalization.yaml) are the references for this package. The guide accepts named mappings for human credits under its compatibility rule. These preserve the ORCID and maintainer handle. The metadata identifies the formalization as source-based and records the agent's contributions separately.

* The guide permits a proof-bearing Challenge. It does not require `sorry`. Both modules use the Lean module system, public declarations and only Mathlib imports. The Challenge is 13,225 bytes and 278 lines, below both warning thresholds of 32 KiB and 300 lines. The Solution is a separate 297-line module. The third module imports Solution to report axioms.
* The Comparator list selects fourteen public theorems, no definitions and the three permitted axioms. The [public log](run.log) replaces four local filesystem prefixes with a scratch-directory marker. The Lean files, source hashes, export hashes, kernel messages and upstream log are unchanged. The release checker compares the source digests against the recorded values.
* The recorded [Lean toolchain](lean-toolchain) is **4.36.0** with Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` and eight further dependencies in [the lockfile](lake-manifest.json). The [submission minimum](https://raw.githubusercontent.com/PalomarRegistry/PalomarSubmission/main/toolchains.json) was `v4.35.0-rc2`. The [Verso support window](https://raw.githubusercontent.com/PalomarRegistry/PalomarSubmission/main/verso-toolchains.json) listed `v4.37.0`, `v4.37.1` and `v4.38.0-rc2`. Rendering on 4.36.0 is best effort under this policy.

Before submission, recheck both version lists and verify the manuscript URL. A raised minimum or a `toolchain.render_unsupported` result may require a move to 4.37.x or another supported release. In that case align the Mathlib pin exactly, refresh the Lake manifest, rerun the build, axiom audit and Comparator, and record new hashes and logs before resealing. The registry's authenticated rebuild, Challenge rendering, size check on the rendered page and editorial review are pending.

### Reproduction

The offline [release checker](../check_release.py) verifies saved evidence without invoking Lean. To rebuild independently, use a fresh copy of this directory with the pinned toolchain, Git, and the dependencies listed above. A Linux system with Bubblewrap and suitable kernel support can use

~~~sh
lake exe cache get
lake build
lake env lean Audit.lean
lake comparator --paranoid
~~~

The [recorded Windows verification](run.log) used prebuilt dependencies and a matching `leanexport`. To use the same interface from the repository root with your own paths, run

~~~sh
python -B -X utf8 4-lean/verify.py --packages "$LAKE_PACKAGES" --bin "$LEAN_BIN" --output "$SCRATCH"
~~~

[verify.py](verify.py) checks package revisions, builds each module, exports the declarations, reports their axioms and runs Comparator. The recorded run used `--inadvisably-no-sandbox` on two locally generated exports. Use only trusted local inputs for this route. It provides no sandbox isolation or independent rebuild of Mathlib. The Linux recipe above is separate from the recorded run.

## 3. Upstream scope

The [scope note](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/381.md) links one comparator target, the negation of smooth four-dimensional Poincaré. The upstream checkout pins Lean 4.34.1 and Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612. The following locators are relative to [its Lean directory](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean).

* [Comparator challenge, lines 35–43](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/SmoothPoincare.lean#L35-L43) has a placeholder at line 43. [The solution, line 71](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Geometry/SmoothPoincare.lean#L71) proves smooth_dimension_four_false. These are separate roots.
* [ExoticSphere.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Yamabe/ExoticSphere.lean#L42-L62) uses a double filling, the general calibration and the index-zero specialization at lines 55 and 61. [Calibration.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Yamabe/CountTransfer/Calibration.lean#L23-L40) passes from a transfer hypothesis to a calibrated stage and then to the diffeomorphism obstruction. The stage is specified in [Calibrated.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Yamabe/CountTransfer/Calibrated.lean).
* [FillingDegree.lean, line 24](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Yamabe/TorusCap/FillingDegree.lean#L24) gives $2((2j+1)(4j+1))^2$. Here $j$ indexes a filling. Substitution of connected-sum multiplicity for $j$ would be unjustified. [SmoothSphere.lean, line 93](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/GeometricTopology/SphereRecognition/SmoothSphere.lean#L93) concerns topological recognition.

[upstream.py](upstream.py) examined Git blobs reachable through textual imports. [The recorded traversal](upstream.log) covers 2,616 OAI modules and 428,137 physical lines. It found no unresolved OAI imports or flagged implementation tokens. The search removes comments and ordinary strings and looks for the listed placeholder, axiom, native reduction and unsafe tokens. It also probes selected topic spellings. Macros, external libraries and actual kernel dependencies fall outside that test. No upstream kernel replay or proof of axiom-freedom follows. In particular the scope note supplies no certification of the six papers as a collection, the exact Yamabe value, skein gluing, collision lemma or general polynomial extension.

To repeat the source inventory from the repository root, point `SOURCE_TREE` at a local Git checkout of `openai/math` containing the pinned revision and its Lean source blobs.

~~~sh
python -B -X utf8 4-lean/upstream.py "$SOURCE_TREE"
~~~

## 4. Independent finite audit

Run **python -B -X utf8 4-lean/algebra.py** with SymPy. The [log](algebra.log) records the following tests. Each result checks a particular calculation, without proving the corresponding geometric theorem.

| Input | Check | Boundary |
|---|---|---|
| X 5.2 | Solve the doubled congruences modulo four including the determinant-two slot. Four possibilities and three independent page bits give 32. | Page incidence data taken from X. |
| F 4.3 | Coefficient pairing for powers of monic polynomials, with repeated centers | Tests the anti-triangular unit argument, including singular collisions. |
| K 6.3 | Enumerate noncrossing matchings fixed by rotation through $m$ of $dm$ vertices | Positive even $m$, $d\ge2$, $dm\le18$. The empty matching contributes one separately. |
| D (3.4) | Eliminate six pair-correlations from the split purities symbolically | Uses D's normalization. The sign and degree transfer remain outside Lean. |
| Y §10.4 | Check endpoint inequalities in fixed chambers and the arithmetic $3c\pm1$ | Equality of the three signs and analytic continuation are inputs. A separate check covers the distinct Lean filling formula at 10,001 indices. |
| M 7.1 | Chebyshev elimination, value at four and inactive idempotent over the rationals | Primes 5 through 61. The division by the prime is not valid in that same residue characteristic. |

No counterexample was found to these tests. The shorter falling-factorial proof is in [Collision](../3-monoid/Collision.md).

[Survey](../sources/Survey.md) · [Release index](../README.md)
