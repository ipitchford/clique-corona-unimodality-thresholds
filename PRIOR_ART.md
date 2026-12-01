# Prior art and positioning (0.1.0-candidate)

Dated record of the literature check behind the paper. It records the scrutiny performed (25 November 2026), not a
priority claim beyond these searches.

## Searches (25 November 2026)

- arXiv API: "clique corona"; corona AND "independence polynomial"; "leaf corona"; "Levit-Mandrescu";
  "independence polynomial" AND log-concav; W_p or well-covered AND unimodal.
- Semantic Scholar: works citing Hoang et al. (Ars Math. Contemp.) and arXiv:2409.00827.
- General web search for a threshold statement of this kind.
- Result: no earlier uniform-in-base threshold orders for clique coronas were found.

## Closest work and what is new here

| Work | What it proves | Relation |
|---|---|---|
| Hoang, Levit, Mandrescu, Pham, Ars Math. Contemp. (2026) | Unimodal if p >= 2 and (p+1)(p+2) >= n+1 (Theorem 4.2(v)); ratio bounds (Theorem 4.2(iii)); averaging identity (Corollary 3.6) | Sharpened to 4p(p+1)^2 >= n and shown sharp in order; ratio bounds recovered (Remark 8) and credited |
| Hoang, Levit, Mandrescu, Pham, Discrete Math. 349 (2026) 115109 | Log-concave if p >= n^2/(4(n+1)) (Corollary 3.10); Problem 4.1 | Sharpened to 16p(p+1)(n+1) >= n^2 and shown sharp in order; answers the extremal clique-corona case of Problem 4.1 |
| Levit and Mandrescu, survey, Mat. Contemp. 45 (2017) | Corona formula (Theorem 3.1(iii)); Conjecture 3.3 (leaf coronas unimodal) | Context; the conjecture is refuted by Baker's example and by the smaller witness here |
| Baker, public post (July 2026) | 4,074-vertex leaf corona that is not unimodal; base a join of isolated vertices with a union of cliques | Credited for the p = 1 counterexample and the join-of-clique-unions device; reproduced exactly |
| Zhu, Discrete Appl. Math. 206 (2016) | Log-concave base gives log-concave coronas; Brenti's translation lemma (arXiv Lemma 3.2) | Used in Section 7 for monotonicity in p for a fixed base |
| Levit, arXiv:2610.41102 | Forest bases give strictly log-concave coronas for all p | Context for fixed bases |
| Cutler and Pebody, J. Combin. Theory Ser. A 145 (2017) | Roller-Coaster Conjecture for well-covered graphs (free order) | Contrast: free order allows wild behaviour; corona order is fixed |
| Metriq PRISM preprint MF-PRISM-MATH-2026-11 v1.1 | Weighted Roller-Coaster analogue for connected W_p graphs; peak counts (Corollaries 5.1, 5.3) | Contrast with fixed order; the window bound here is about a factor p+1 lower |
| Pereyra, arXiv:2605.14076 | Coefficient criteria for W_p graphs | Context; no corona-order thresholds |

New in the searches: the second-difference bound (Lemma 7), the sharp orders n^(1/3) and n^(1/2) with explicit
constants, the critical scale H(p,z), the peak window (Proposition 3), unboundedly many separated peaks for fixed p
(Corollary 4) and the exact 1,968-vertex leaf-corona witness. The lower-bound device (joins of clique unions with equal
partition functions) follows the mechanism of Baker's example, as credited.

All cited works were obtained and read at the passages used.
