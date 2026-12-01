# SPDX-License-Identifier: MIT
"""Compare a regenerated results/verification.json with the shipped one.

Policy (also stated in README.md, ENVIRONMENT.txt and REPLAY_RECEIPT.md):
- Excluded before comparing: interpreter/environment fields and timing fields, that is, any key (at any depth) whose
  name starts with "interpreter", "python", "platform", "environment", "timing", "elapsed", "runtime" or "seconds".
  code/verify.py writes none of these, so in practice every field is compared.
- Everything else must be equal exactly: integers, strings, lists, booleans and the four floats in "constants" (float
  renderings of exact rationals, identical on every IEEE-754 platform). No numerical tolerance is used.
Usage: compare_outputs.py SHIPPED NEW   (exit 0 when equal under this policy, 1 otherwise; no assert, so the same
behaviour under python -O).
"""
import json
import sys

EXCLUDED = ("interpreter", "python", "platform", "environment", "timing", "elapsed", "runtime", "seconds")


def strip(x):
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if not k.lower().startswith(EXCLUDED)}
    if isinstance(x, list):
        return [strip(v) for v in x]
    return x


def diffs(a, b, path="$"):
    if type(a) is not type(b):
        return [f"{path}: type {type(a).__name__} != {type(b).__name__}"]
    if isinstance(a, dict):
        out = [f"{path}: keys differ {sorted(set(a) ^ set(b))}"] if set(a) != set(b) else []
        for k in sorted(set(a) & set(b)):
            out += diffs(a[k], b[k], f"{path}.{k}")
        return out
    if isinstance(a, list):
        out = [f"{path}: lengths {len(a)} != {len(b)}"] if len(a) != len(b) else []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diffs(x, y, f"{path}[{i}]")
        return out
    return [] if a == b else [f"{path}: {a!r} != {b!r}"]


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    try:
        old, new = (json.load(open(p, encoding="utf-8")) for p in argv[1:3])
    except (OSError, ValueError) as e:
        print("COMPARISON FAILED: unreadable JSON:", e)
        return 1
    bad = diffs(strip(old), strip(new))
    if not bad and new.get("status") != "PASS":
        bad.append("regenerated status is not PASS")
    if bad:
        print("COMPARISON FAILED:", "; ".join(bad[:10]))
        return 1
    print(f"outputs match: {argv[2]} equals {argv[1]} (interpreter/environment and timing fields excluded;"
          f" everything else exact, no tolerance)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
