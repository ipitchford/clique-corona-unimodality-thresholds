"""Float screening: least base order n with a nonunimodal unweighted corona sequence
in the family  join( u K_alpha , v K_beta + w K_(beta+1) ),  private K_p, z = 1."""
import sys, math, json
import numpy as np
from scipy.stats import binom
from scipy.signal import fftconvolve

def law(n, parts, p):
    # parts: list of (count, clique size d); remaining n - sum counts ordinary factors
    k0 = n - sum(c for c, _ in parts)
    b = p / (p + 1)
    out = binom.pmf(np.arange(k0 + 1), k0, b)
    for c, d in parts:
        if c == 0: continue
        pi = (p + d) / (p + d + 1)
        out = fftconvolve(out, binom.pmf(np.arange(c + 1), c, pi))
    return np.clip(out, 0, None)

def nonunimodal(c, rel=1e-9):
    m = c.max()
    pre = np.maximum.accumulate(c)
    suf = np.maximum.accumulate(c[::-1])[::-1]
    inner = np.minimum(pre[:-2], suf[2:])
    gap = inner - c[1:-1]
    j = int(np.argmax(gap))
    return gap[j] > rel * m, j + 1

def run(p, nmax, amax, bmax):
    a = p + 1
    best = None
    for alpha in range(1, amax + 1):
        la = math.log1p(alpha / a)
        for beta in range(alpha + 1, bmax + 1):
            lb, lg = math.log1p(beta / a), math.log1p((beta + 1) / a)
            for u in range(1, nmax // alpha + 1):
                L = u * la
                for tot in {int(L // lb), int(L // lg) + 1}:
                    # choose w in [0,tot] best balancing v*lb + w*lg ~ L
                    if tot <= 0: continue
                    w = min(tot, max(0, round((L - tot * lb) / (lg - lb))))
                    v = tot - w
                    n = u * alpha + v * beta + w * (beta + 1)
                    if n > nmax or (best and n >= best[0]): continue
                    r = math.exp(v * lb + w * lg - L)
                    c = law(n, [(u, alpha)], p) + r * law(n, [(v, beta), (w, beta + 1)], p)
                    c = c - math.exp(-L) * law(n, [], p)
                    bad, j = nonunimodal(c)
                    if bad:
                        best = (n, alpha, u, beta, v, w, j)
                        print('found', best, flush=True)
    return best

if __name__ == '__main__':
    p, nmax, amax, bmax = map(int, sys.argv[1:5])
    print(json.dumps({'p': p, 'best': run(p, nmax, amax, bmax)}))
