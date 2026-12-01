# AI index: How large must the private cliques be? (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) ("What
this is about") and the paper [manuscript.pdf](manuscript.pdf) (source [manuscript.tex](manuscript.tex); Section 1
states the objects, the question, what was known, the results, the method and a roadmap; Section 7 discusses fixed
bases and open problems and contains the AI-use statement).
DOI 10.5281/zenodo.24733843 (concept 10.5281/zenodo.24733842).
Status: unrefereed candidate; internal AI-assisted review, proof audits and exact computation only.

## Notation

G: base graph on n vertices; G o K_p: clique corona (each vertex gets a private K_p joined to it); s_k: number of
independent k-sets of G o K_p (0 <= k <= n). Tilted sequence at activity z > 0: (s_k z^k). r = pz, b = r/(1+r),
h = 1 - b, H(p,z) = p^2/(bh) = p^2(1+pz)^2/(pz); H(p,1) = p(p+1)^2; min over z is 4p^2 at z = 1/p.
U(n), L(n): least P such that G o K_p is unimodal (resp. log-concave) for every p >= P and every n-vertex base.

## Claims and where they are proved

| ID | Claim | Location | Status / evidence |
|---|---|---|---|
| MAIN-UP | If n <= (1+1/p)H(p,z), every tilted sequence (s_k z^k) is unimodal | Theorem 1(i), Section 3 | written proof |
| MAIN-LOW | If n >= 2^20 H(p,z), some connected cograph of order n gives a non-unimodal tilted sequence | Theorem 1(ii), Section 4 | written proof; constants K > 163, window masses > 0.68, > 0.54, < 0.17, D > 21, m >= 2^16 checked in exact rationals by `code/verify.py` |
| UNIM | Unimodal for all bases if n <= 4p(p+1)^2; non-unimodal cograph if n >= 2^20 p(p+1)^2 | Corollary 2(a) | written proof |
| LC | Log-concave for all bases if n^2 <= 16p(p+1)(n+1) (in particular n <= 16p^2); not log-concave for some cograph if n >= 2^22 p^2 | Corollary 2(b), Lemma 5 (tilts) | written proof |
| ORDERS | For n >= 2^22: (n/2^22)^(1/3) < U(n) <= ceil((n/4)^(1/3)), (n/2^22)^(1/2) < L(n) <= ceil(sqrt(n)/4) | Corollary 2(c) | written proof |
| SECOND | For any hereditary family: 0 <= F_{k+2} - 2F_{k+1} + F_k <= q(F_{k+1} - F_k) and F_k F_{k+2}/F_{k+1}^2 <= 1 + 1/(4p(p+1)) (new ingredient) | Lemma 7 | written proof; identity (1) and all inequalities of Lemma 7 checked exactly on 3,297 cases (all labelled graphs on 1-5 vertices, p = 1, 2, 3) |
| WINDOW | Every strict local maximum of the tilted sequence lies in an open interval of length (n+1)bh/p + 1; at most p(n+1)/(2H) + 3/2 strict maxima | Proposition 3 | written proof |
| PEAKS | For fixed p and l >= 2, connected cograph bases of order (5/2)(p+1)l(l-1)m with l local maxima separated by factors exp(-cn) | Corollary 4, Section 5 | written proof; growth of l with n is heuristic only (about n^(1/4)/(p+1)), not claimed |
| EX | p = 2 base 6144K_3 join 3072K_9 (n = 46,080; corona 138,240 vertices): strict maxima exactly at 31,500 and 31,733, strict minimum at 31,616, no equal neighbours; two further family members | Section 6 | exact integers, `results/verification.json` two_arm_examples |
| WIT | Witnesses from a screened family at z = 1: p = 1 base 1,968 (leaf corona 3,936, not unimodal), p = 2 base 6,623, p = 3 base 15,184; n/H = 492, 368, 316 | Section 6 table | exact integers, `results/verification.json` witnesses; screening (`code/screen.py`) is not exhaustive, so not minimal |
| BAKER | Baker's base 588K_1 join (39K_11 + 85K_12), order 2,037, leaf corona 4,074 vertices, valley at 1,095 | Section 6 | reproduced exactly, `results/verification.json` baker |

## Limits

- Constants far from tight: proved gap for n/H between 1 + 1/p and 2^20; observed failures near 300 to 510 H at z = 1.
- The least failing base order, for every p, is open (screened family only).
- Maximum number of peaks open between the heuristic n^(1/4)/(p+1) and the proved order n/(p+1)^2 at z = 1.
- Equal clique sizes only; heterogeneous private cliques open.
- Baker's example is a non-archival public post; it is credited and reproduced, not relied on in any proof.
- Assurance: Claude review panel in five roles, lead's proof audit, one revision round, verification re-review and proof
  audit of the new proofs, clean replays with a negative control. No Astra/Codex review ran. Not peer review,
  independent reproduction or formal verification.

## Replay

`python3 -I -B -O code/verify.py --output results/verification.json` from the package root; exit 0 and
`PASS (0 failures)`; compare with `tools/compare_outputs.py` (interpreter/environment and timing fields excluded,
everything else exact). Details: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt).

## Credits

Hoang, Levit, Mandrescu and Pham (the bounds sharpened here; their Theorem 4.2(iii) ratio bounds, which the first-difference bound of Lemma 7 recovers at
z = 1, Remark 8). Baker (the p = 1 counterexample and the same join-of-clique-unions device). Zhu (Brenti's translation
lemma). Full list: [refs.bib](refs.bib), [PRIOR_ART.md](PRIOR_ART.md).
