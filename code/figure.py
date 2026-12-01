"""Redraw figures/occupancy.pdf from exact integer coefficients (needs Matplotlib).
Run from the package root: python3 code/figure.py"""
from pathlib import Path
from fractions import Fraction
import matplotlib as mpl
import matplotlib.pyplot as plt

from verify import two_factor_sequence

p, a, m = 2, 3, 3072
n = 5 * a * m
branch = (p + 1)**n * 4**m
total = 2 * branch - (p + 1)**n
ranks, mixture, left, right = [], [], [], []
streams = zip(two_factor_sequence(n, 2*m, p+a, p),
              two_factor_sequence(n, m, p+3*a, p),
              two_factor_sequence(n, 0, p, p))
for k, (f, g, empty) in enumerate(streams):
    if 31050 <= k <= 32180:
        ranks.append(k)
        mixture.append((f+g-empty) / total)
        left.append(f / total)
        right.append(g / total)
    if k == 32180:
        break

mpl.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8, 'pdf.fonttype': 42})
fig, ax = plt.subplots(figsize=(6.05, 2.35))
ax.plot(ranks, left, color='#a35a16', lw=1.35, ls=':', label='Arm of 3-cliques')
ax.plot(ranks, right, color='#6c4a8a', lw=1.35, ls='--', label='Arm of 9-cliques')
ax.plot(ranks, mixture, color='#185a5a', lw=2, label='All independent sets')
ax.set(xlabel='Size of the independent set', ylabel='Probability',
       xlim=(31105, 32090), ylim=(0, .00233))
ax.spines[['top', 'right']].set_visible(False)
ax.grid(axis='y', color='#e6e2dc', linewidth=.7)
ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(.5, 1.25), ncol=3)
fig.tight_layout()
fig.savefig(Path(__file__).resolve().parent.parent / 'figures' / 'occupancy.pdf', bbox_inches='tight')
