# Review summary (0.1.0-candidate)

Public, self-contained summary of the internal checking. It is not external peer review, independent reproduction or
formal verification.

## What was done

1. A Claude review panel in five roles (editor, methodology, domain, perspective and devil's advocate) read the
   original candidate, checked the proofs against the cited sources and asked for a minor revision; it raised no
   critical issue.
2. The lead rechecked every step of the original proofs by hand and found no error, and replayed the verification
   script from a clean copy.
3. One revision round addressed every point (below) and added three extensions: a sharper lower-bound constant
   (2^30 lowered to 2^20, with explicit two-sided bounds for U(n) and L(n)), the peak-window proposition, and exact
   witnesses from a screened family, including a leaf corona smaller than Baker's.
4. A verification re-review with a proof audit of the new and rewritten proofs found no open correctness issue; nine
   small residual points (qualifiers, citations, wording) were applied.
5. Claim-to-output binding: every number in the paper was checked against `results/verification.json`; the description
   of the screened family was checked line by line against `code/screen.py` and `code/verify.py`.
6. Release replay by the publication agent (see REPLAY_RECEIPT.md) under CPython 3.12.11 and 3.14.7 with a negative
   control. No Astra/Codex review ran in this batch.

## Objections and how they were handled

| Objection | Disposition |
|---|---|
| The first-difference bound at z = 1 is Theorem 4.2(iii) of Hoang et al., and monotone F_k is the standard W_p inequality | Credited in the remark after Lemma 7; the second-difference bound is stated as the new ingredient; the averaging identity is credited to Hoang et al. and the Levit-Mandrescu survey |
| A translation remark relied on a source whose argument was not checked | That source was removed; the remark now uses Brenti's lemma as stated by Zhu, and Hoang et al. Corollary 3.10 / Corollary 2(b) |
| The effective range is loose (lower constant 2^30; upper hypothesis with slack) | Upper hypothesis relaxed to n <= (1+1/p)H with the same proof; lower constant re-optimised to 2^20; computed failures near 300 to 510 H reported, with the gap stated as an open problem |
| (p+1)(p+2) >= n+1 needs p >= 2 | Stated with p >= 2 |
| Missing context (Alavi-Malde-Schwenk-Erdos, Roller-Coaster, Pereyra, PRISM) | Added to Section 1 with exact statements |
| Undefined terms and notation clashes | Tilted sequence and strict local maximum defined; roadmap added; clashing symbols renamed |
| Constants in the lower-bound proof hard to trace | Section 4 rewritten with every constant derived inline and checked in exact rationals by `code/verify.py` |
| Wording of the Section 6 example | States the only strict maxima and minimum and no equal neighbours, checked by `code/verify.py` |
| Journal and arXiv wording of Corollary 3.10 differ | Bibliography says the statement is quoted from arXiv:2409.00827v2 |
| Scripts must fail under `python -O` | `verify.py` uses explicit checks without `assert` and exits 1 on any failure; negative control confirmed |

## Remaining limitations

Constants far from tight; least failing order open (screened, non-exhaustive family); peak count open between about
n^(1/4)/p and n/p^2; equal clique sizes only; Baker's example is a non-archival post (credited and reproduced exactly,
not used in any proof); literature search of limited scope (dated 25 November 2026; see PRIOR_ART.md).
