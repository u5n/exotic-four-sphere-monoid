# Prior-work search and collision risks

**Scope.** The time-stamped requests and reduced responses are part of the release. Times are UTC on 21 December 2026, which is 22 December on the workstation. These are searchable samples, with overlapping records, concept/version duplicates and noise. They establish neither priority nor independent verification of the claims found.

## Search record

The [opening search](before.jsonl) ran at 19:54:40–19:54:56. The [repeat](after.jsonl) at 20:53:54–20:54:07 used the same 31 URLs. The [focused pass](targeted.jsonl) at 21:10:57–21:11:27 added orientation, Airy, knot-bar and related queries in all six channels after the orientation argument was developed. The full [closing pass](closing.jsonl) at 21:16:02–21:16:17 recovered all GitHub REST requests. A single Hexagon 429 was [retried](retry.jsonl) at 21:16:45. All 31 original URLs therefore have successful closing responses. Returned identifiers and titles agreed with the opening samples. The only changed repository head was the Palomar policy. [survey.py](survey.py) and [targeted.py](targeted.py) retain the query grammar. The JSON lines include the complete URL, response status, time, body hash, and selected fields. Body hashes may change with response metadata.

**Follow-up audit of the orientation and degree arguments.** The [first pass](audit-start.jsonl) at 21:25:41–21:25:54 returned 30 of 31 requests. The [closing pass](audit-end.jsonl) at 21:45:56–21:46:09 returned 23, covering all six channels. The single Hexagon collision query succeeded on [retry](audit-retry.jsonl) at 21:46:47. GitHub's REST rate limit affected five head and two tree requests on the closing pass. The nine repository and issue searches succeeded. The [GitHub connector](audit-github.json) and [Git remote checks](audit-heads.jsonl) independently returned all five earlier heads. Both trees are tied to these unchanged revisions, so the earlier successful tree results were retained. Across the two passes and retry, all 31 URL samples have successful responses. Comparing entries as sets with the previous closing samples revealed no new returned records. This does not resolve priority.

| Channel | Counts for the matched passes | Limits and follow-up |
|---|---|---|
| [DataCite](https://api.datacite.org/dois) | 17 engine and 55 title/date matches, both times | DOI prefix 10.5281. Each request allowed 80 results. The first query uses keywords across metadata and the second limits updates to 3 December onward. The focused queries reported 13 and 14. |
| [OpenAIRE Graph](https://api.openaire.eu/graph/v3/research-products) | 1 exotic four-sphere, 25 monopole degrees, 0 skein width, 4 homotopy four-spheres, 11 skein lasagna | First 40 per title query. The title filter also returned distant subjects. The four focused totals were 0, 0, 0 and 1. The DataCite and OpenAIRE identifier sets agreed across the matched passes, even where ordering changed. |
| [GitHub REST](https://api.github.com/) | 16/16 successful at opening and closing. The intermediate repeat returned all nine search responses and seven core-rate-limit errors. | The repeat still covered the three named repositories in issue searches and PalomarArchive in repository searches. The [GitHub connector](github.json) and [Git transport](heads.jsonl) independently checked the five heads. The focused REST searches all succeeded, including the additional PalomarArchive result below. |
| [Hexagon](https://hexagonmath.org/) | 9 sphere, 1 methods and 2 collision hits | The focused search reported 166 and 1. Only 60 results per query were requested. Several matches were irrelevant. |
| [arXiv](https://export.arxiv.org/api/query) | 181 sphere, 35 methods, 157 collision, 1 exact ID | Last-updated ordering, capped at 60 per query. Focused totals were 43 and 48. [2612.09805v1](https://arxiv.org/abs/2612.09805v1) was read at the pinned version. |
| [Lemmata](https://lemmata.iol.berlin/lemmata.json) | 96 records, zero matches for the stated regular expression | The test covers serialized catalogue entries. It does not search the full text of linked manuscripts. |

The opening [OpenAI head](https://github.com/openai/math/commit/25d68c071b4859f800ddbe07a3d51f37830104d2), [Anthropic head](https://github.com/anthropics/formal-math/commit/6bb031d7ecd6f25331359cd20e5d4333f389da9b), [community revision](https://github.com/mathcommunity/oai-math-revised/commit/f0a646a3f3e5a4e1214f78ce7cbe647ce76b752f) and [Palomar template](https://github.com/PalomarRegistry/PalomarTemplate/commit/40509cb5b9a2721d6b662ad4f44dcb59e1b7d3b6) remained unchanged in the independent head check. [Palomar policy](https://github.com/PalomarRegistry/PalomarPolicy/commit/b2579a43a7f1e8a1393307ef790bcd490cddae11) changed from ba588aa3f76d to b2579a43a7f1, then to [e82841006f41](https://github.com/PalomarRegistry/PalomarPolicy/commit/e82841006f41e7f9d7504869134b7989e3a73d07). The contribution guide compared equal at these checks. The Anthropic recursive tree request returned 7,587 entries without truncation. The community tree response was truncated at 55,071. The script only retains selected paths of shallow depth. This is not a full code search.

## 1. Sweeps and surgery

* [Manolescu–Neithalath, Theorem 1.2](https://arxiv.org/abs/2009.08520v2) already computes the ordinary sphere cap. [Chari–Greenstein, §2.5](https://arxiv.org/pdf/math/0612206#page=10) contains the classical current extension calculation. [Frohman–Gelca](https://arxiv.org/abs/math/9806107) supplies the skein product formula. A separate trace note records the specialization and its kernel caveat. Neither Chebyshev recurrence nor the first fundamental trace relation is claimed as a new identity.
* Closely related directions include [cornered skein theory](https://arxiv.org/abs/2512.05861v1), [spectral sequences](https://arxiv.org/abs/2608.23909v1), [handle decompositions](https://arxiv.org/abs/2206.04616v2) and [the STOAT notes](https://arxiv.org/abs/2612.06028v1). They warrant comparison before any priority claim. The potential contributions here are the **unlifted puncture** calculation through row $-1$ for injective rectangular data and the optimal initial segment for simultaneous paired moments.
* [Akhmedov–Park, §1 and Proposition 6](https://arxiv.org/pdf/2612.08655v3) already study circle surgery and positive first Betti number. The exact category, charge grading and the scope of the determinant argument matter. [Verjovsky, Corollaries 7, 18 and 20](https://arxiv.org/pdf/2612.09805v1) addresses punctures, eventual stabilization and a cover obstruction.

## 2. Monopole degrees and stabilization

* [Baykur, Theorem A](https://hexagonmath.org/pdf/2612.01801v1) gives a single stabilization by either sphere bundle for finite sums of knot-bar spheres. [Akhmedov–Park, Theorem 1, Corollary 2 and Lemma 9](https://arxiv.org/pdf/2612.08655v3) discuss projective planes with reversed knot-bar summands and Yamabe applications with free first homology. [The Hexagon version](https://hexagonmath.org/abs/2612.02506v3) is overlapping coverage. No priority claim for these applications is warranted.
* [Goel, Theorems 1.1–1.4](https://hexagonmath.org/pdf/2612.01696v1) and the [Zenodo deposit](https://doi.org/10.5281/zenodo.25349047) claim definite nonspin extensions with triple twisting and odd-order spun lens factors. They do not by themselves justify the signed lifted even-order count in this package. That count requires separate determinant and analytic scrutiny. The two main comparisons for review are D Proposition 12.2 versus [Energy](../2-degrees/Energy.md), and D Lemmas 9.1 and 10.1 versus [Affine](../2-degrees/Affine.md).

## 3. Connected sums and orientation

* [Zhang, §§3.2–3.4](https://doi.org/10.5281/zenodo.24989551) already discusses group completion, cancellation, units and stabilizers. Theorem 3.2 on pp.31–32 is the ordinary stable equality criterion. A targeted check of the PDF covered those statements and searched for the collision and monopole language. The criterion is background to the uniform witness and Tverberg argument. The convex partition step is classical [Sarkaria](https://real.mtak.hu/89736/1/1712.06119v2.pdf#page=4).
* The [orientation argument](../3-monoid/Orientation.md) concerns the **same** crossed filling in opposite orientations. This is different from reversing a knot-bar orientation for a blowup, considering an exotic self-map of finite order as in [arXiv 2612.20233v1](https://arxiv.org/abs/2612.20233v1), or tracking the sign ambiguity of a scalar count. The focused metadata search found no identified statement of this specific implication. The search is not evidence that no such result exists.
* The [sharp collision bound](../3-monoid/Collision.md) concerns the axioms of M 5.1. It does not purport to optimize a geometric construction with additional constraints. The [Stein domain work](https://arxiv.org/abs/2612.24357v1) is related background on manifolds with boundary.

## 4. Lean and audit

* [Sonny's audit](https://doi.org/10.5281/zenodo.24992864) describes a verification of the smooth-input **topological** recognition step at an earlier OpenAI revision. [The 83-vertex triangulation](https://arxiv.org/abs/2612.25448v1) addresses a separate computational problem. The initial assertion of no related Zenodo work and just one external follow-up is unsafe.
* PalomarArchive searches for sphere, Poincare and Khovanov returned a sphere-packing project, a Ginibre inequality project and zero results respectively. The additional Yamabe search found [Goel's archive](https://github.com/PalomarArchive/david44hello--paper_exotic-cp2-negative-yamabe--a6daddb97475). Its README identifies an unsigned finite comparison theorem. That scalar certification differs from the paired moment and cancellation statements checked here.
* The repository also contains a [YamabeFamily challenge](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/YamabeFamily.lean) with uniform bounds on a family and a [community counterpart](https://github.com/mathcommunity/oai-math-revised/blob/f0a646a3f3e5a4e1214f78ce7cbe647ce76b752f/lean/ComparatorChallenges/YamabeFamily.lean). A challenge alone establishes no proof. [The audit](../4-lean/README.md) is rooted specifically at the target linked in 381.md.

## Repeating the search

Run in a scratch location with Python, requests, PyMuPDF and Git. Each survey creates a new file and refuses to overwrite existing records. Respect public service rate limits. From the package root one can use

~~~powershell
python -B -X utf8 sources/survey.py ../381-new-survey.jsonl
python -B -X utf8 sources/targeted.py ../381-new-focused.jsonl
python -B -X utf8 sources/heads.py ../381-new-heads.jsonl
python -B -X utf8 sources/obtain.py ../381-new-source-cache
~~~

Compare the last command's omitted-sources.json with [originals.json](originals.json). The large source documents and Lean exports are excluded from the release.

[Anchors](Anchors.md) · [Index](../README.md)
