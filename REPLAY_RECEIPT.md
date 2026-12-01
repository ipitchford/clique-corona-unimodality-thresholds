# Replay receipt (0.1.0-candidate)

Release replay by the Evidence Press publication agent, 1 December 2026, from fresh copies of `code/` with the package
root as working directory, on macOS (Apple silicon).

| Run | Interpreter (printed inside the run) | Command | Result |
|---|---|---|---|
| 1 | CPython 3.12.11 | `python -I -B -O code/verify.py --output results/verification.json` | exit 0, `PASS (0 failures)`; JSON byte-identical to the shipped file |
| 2 | CPython 3.14.7 | same | exit 0, `PASS (0 failures)`; JSON byte-identical to the shipped file |
| 3 (negative control) | CPython 3.12.11 | same, with the expected Section 6 valley 31616 changed to 31617 in `verify.py` | exit 1, `FAIL (1 failures)`, failure "Section 6 example shape" |

Key outputs (results/verification.json): 3,297 small-graph cases with no failure; two-arm examples with strict maxima
[5510, 5626], [31500, 31733], [21261, 21491] and strict minima [5568], [31616], [21376]; Baker's base of order 2,037 with
minimum 1,095; witnesses p = 1 (base 1,968, maxima 1,059 and 1,066, minimum 1,065), p = 2 (base 6,623, maxima 4,544 and
4,555, minimum 4,546), p = 3 (base 15,184, maxima 11,560 and 11,576, minimum 11,564).

Comparator controls (`tools/compare_outputs.py`): accepts runs 1 and 2 and a copy with added interpreter and timing
fields; rejects an integer change (31616 to 31617), a change of K_lower in the sixth significant digit, and the output
of run 3. Since every comparison is exact (no tolerance), every perturbation exceeds every tolerance in use.

Comparison policy: interpreter/environment and timing fields excluded (verify.py writes none); everything else exact.
Continuous integration (`.github/workflows/replay.yml`) reruns verify.py under `python -O` on Linux with Python 3.12,
compares under this policy, and repeats the negative controls.

Only the title-page DOI line of `manuscript.tex`, the rebuilt PDF and the release records changed after the approved
candidate; the code, results and figure are byte-identical to it.
