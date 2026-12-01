# How large must the private cliques be?

**Sharp orders for unimodality and log-concavity of clique corona independence polynomials** (version 0.1.0-candidate)

DOI [10.5281/zenodo.24733843](https://doi.org/10.5281/zenodo.24733843) (all versions:
[10.5281/zenodo.24733842](https://doi.org/10.5281/zenodo.24733842)). Release page:
https://evidencepress.org/releases/clique-corona-unimodality-thresholds/ . Author: Anonymous. Text CC0-1.0, code MIT
(see [LICENSE.md](LICENSE.md)).

Status: **unrefereed research candidate**. Assurance is internal AI-assisted review and computational checks only, not
external peer review (see [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md)).

## What this is about

Take a network (a graph). An *independent set* is a group of nodes no two of which are linked. Counting them by size
gives numbers s_0, s_1, s_2, ..., the coefficients of the *independence polynomial*; physicists know the same object as
the partition function of the hard-core gas.

A *clique corona* gives every node of an n-node base network its own private "club" of p extra nodes, all linked to each
other and to their owner. Picture n houses, each with its own fenced garden of p plots: you may use at most one spot per
house-and-garden.

Do the counts rise and then fall (*unimodal*), or even rise and fall smoothly (*log-concave*: each count squared is at
least the product of its two neighbours)? Levit and Mandrescu conjectured that p = 1 always gives unimodal counts; Baker
(2026) announced a 4,074-vertex counterexample. For large p the counts behave. So how large must p be?

Hoang, Levit, Mandrescu and Pham proved unimodality once p >= 2 and (p+1)(p+2) >= n+1 (p about the square root of n),
and log-concavity once p >= n^2/(4(n+1)) (p about n/4), and asked which conditions guarantee these properties.

## What is shown

Over all n-node bases:

- unimodality is guaranteed exactly when p is of order the **cube root** of n: every corona is unimodal if
  4p(p+1)^2 >= n, and some base fails whenever n >= 2^20 p(p+1)^2;
- log-concavity is guaranteed exactly when p is of order the **square root** of n: every corona is log-concave if
  16p(p+1)(n+1) >= n^2, and some base fails whenever n >= 2^22 p^2.

One formula explains both: at activity z the critical base size is H = p^2(1+pz)^2/(pz). There are at most about
pn/(2H) peaks, and for fixed p the number of well-separated peaks is unbounded. Exact computer checks give a 1,968-node
base whose leaf corona (3,936 vertices) is not unimodal, slightly smaller than Baker's example.

**Idea of the proof.** The count of size k is a binomial factor times an average over random k-sets of base nodes. That
average curves upward only a little (a new second-difference bound), so the binomial curvature wins where it matters.
For the counterexamples, join two networks made of disjoint cliques whose partition functions are equal but whose
typical independent sets have different sizes: the counts become a mixture of two bell curves.

**Limits.** The constants are far from tight: the proved range for the critical ratio n/H runs from about 1 to 2^20,
and computations show failures near 300 to 510 H at z = 1. The witness table comes from a screened, non-exhaustive
family, so the least failing size is open. The peak count is open between about n^(1/4)/p and n/p^2. Only equal clique
sizes are treated.

## Contents

| Path | What it is |
|---|---|
| [manuscript.pdf](manuscript.pdf), [manuscript.tex](manuscript.tex), [figures/occupancy.pdf](figures/occupancy.pdf) | The paper (11 pages) and its figure |
| [code/verify.py](code/verify.py) | Exact checks of every number in Section 6 (integers and fractions; standard library only; exits 1 on any failure, also under `python -O`) |
| [results/verification.json](results/verification.json) | Output of `code/verify.py` |
| [code/screen.py](code/screen.py) | Floating-point screening that found the witnesses (optional; numpy, scipy) |
| [code/figure.py](code/figure.py) | Redraws the figure (optional; matplotlib) |
| [requirements.txt](requirements.txt) | Pinned versions for the optional scripts |
| [refs.bib](refs.bib) | The bibliography |
| [AI_INDEX.md](AI_INDEX.md) | Machine-oriented map of claims, evidence and limits |
| [PRIOR_ART.md](PRIOR_ART.md), [RESEARCH_GATES.json](RESEARCH_GATES.json) | Positioning against earlier work; research-gate record |
| [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md), [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt) | Assurance, replay and environment |
| [tools/compare_outputs.py](tools/compare_outputs.py), [.github/workflows/replay.yml](.github/workflows/replay.yml) | Output comparison and continuous-integration replay |
| [MANIFEST.sha256](MANIFEST.sha256) | SHA-256 of every file |

## Replay

From the package root:

```
python3 -I -B -O code/verify.py --output results/verification.json
```

Expected: exit 0 and the final line `PASS (0 failures)` after a few minutes (the p = 3 witness dominates). Compare with
the shipped file using `python3 -I -B tools/compare_outputs.py SHIPPED NEW`. **Comparison policy:** interpreter/
environment and timing fields are excluded (verify.py writes none); everything else, including the four floats in
`constants` (renderings of exact rationals), must match exactly, with no tolerance. On macOS (CPython 3.12.11 and
3.14.7) the output is byte-identical to the shipped file; continuous integration repeats this on Linux with Python 3.12.
