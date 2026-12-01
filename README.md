# The weighted Böttcher–Wenzel conjecture of Mayumi, Kimura, Ohno and Chruściński: the mixed-norm case

**Authors:** Haobo Ma, Wenlin Zhang

We prove Conjecture 1(ii), equation (15) of Mayumi, Kimura, Ohno and Chruściński (§2, p. 6 of arXiv:2403.04199v2): for complex square matrices A,B and a positive definite weight W with extreme eigenvalues m and M, the squared weighted Frobenius norm of [A,B] is at most (1+M/m) times the squared weighted Frobenius norm of A times the squared Frobenius norm of B. The proof uses a projection estimate controlled by the unweighted commutator gap and a square completion for two-level weights. This is a different proof of the same inequality as Liu's Theorem 1.1 (doi:10.5281/zenodo.23452969).

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24646972](https://doi.org/10.5281/zenodo.24646972)
- Concept DOI: [https://doi.org/10.5281/zenodo.24646971](https://doi.org/10.5281/zenodo.24646971)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [mayumi-kimura-ohno-chruscinski-2024-weighted-bottcher-wenzel-ii](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mayumi-kimura-ohno-chruscinski-2024-weighted-bottcher-wenzel-ii?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The weighted Böttcher–Wenzel conjecture of Mayumi, Kimura, Ohno and Chruściński: the mixed-norm case. Mathesis, version 2. https://doi.org/10.5281/zenodo.24646972

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Lemma (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/825c45ec540a33564ceff35e4e368ddc0e95f6ae/D5/S3/Quantum/Matrix/WeightedBotcherWenzel.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/825c45ec540a33564ceff35e4e368ddc0e95f6ae/D5/S3/Quantum/Matrix/WeightedBotcherWenzel.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/825c45ec540a33564ceff35e4e368ddc0e95f6ae/D5/S3/Quantum/Matrix/WeightedBotcherWenzel.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
