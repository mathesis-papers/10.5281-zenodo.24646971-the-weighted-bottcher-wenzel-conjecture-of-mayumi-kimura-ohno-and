# The weighted Böttcher–Wenzel conjecture of Mayumi, Kimura, Ohno and Chruściński: the mixed-norm case

Haobo Ma and Wenlin Zhang, 29 October 2026. CC BY 4.0.

## Rebuild

Compile `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex -interaction=nonstopmode -halt-on-error note.tex` twice.
All references are in the main file.

## Proof and exact calculations

The written proof establishes Conjecture 1(ii), equation (15), of Mayumi et al.
([arXiv:2403.04199v2](https://arxiv.org/abs/2403.04199v2)), for all positive
dimensions and all positive definite weights. The relaxation-rate inequality
in equation (6) is a written consequence using the posing paper's rate identities.

- [`WeightedBotcherWenzel.lean`](https://github.com/the-omega-institute/trureturing/blob/825c45ec540a33564ceff35e4e368ddc0e95f6ae/D5/S3/Quantum/Matrix/WeightedBotcherWenzel.lean): `result` covers equation (1), the full weighted inequality; `projection_gap` covers equation (5), the projection estimate.
- [`CommutatorGap.lean`](https://github.com/the-omega-institute/trureturing/blob/825c45ec540a33564ceff35e4e368ddc0e95f6ae/D5/S3/Quantum/Matrix/CommutatorGap.lean): `gap_nonnegative` and `translation_gap` cover Lemma 2.
- [`CartesianVariance.lean`](https://github.com/the-omega-institute/trureturing/blob/825c45ec540a33564ceff35e4e368ddc0e95f6ae/D5/S3/Quantum/Matrix/CartesianVariance.lean): `pure_variance_maximizer` gives the pure-state maximum in Lemma 1. `commutator_pure_max_bound` gives the commutator bound for each matrix; the norm bound follows by taking the supremum.

Install the dependency in `requirements.txt` and run `python3 verify_exact.py`.
The resulting JSON reports exact trace and projection identities for selected
matrices in dimensions 1–4 at every projection rank, six two-dimensional
principal-minor checks, symbolic polynomial identities, and the displayed equality
example. These calculations do not replace the all-dimensional proof.
