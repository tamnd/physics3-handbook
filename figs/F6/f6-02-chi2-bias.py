"""F6, Chapter 2, fig:lik-chi2-bias. Three fits of a flat level to histograms with few counts, on toy data.

For each true level b, 10 000 toy histograms of 20 bins with Poisson counts of mean b. Neyman's chi-square (weights
1/k, empty bins left out) is far too high below b = 1 and too low above it; Pearson's (weights 1/b) is too high; the
Poisson likelihood gives b on average. The same toys in Go, TestLevelToys in examples/F6/likelihood, give the table
of the text; the two runs agree to 0.02.
"""
import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

BS = [0.5, 0.7, 1, 1.5, 2, 3, 5, 7, 10, 15, 20]
rng = np.random.default_rng(7)


def ratios(b, toys=10000):
    k = rng.poisson(b, size=(toys, 20)).astype(float)
    nz = (k > 0).sum(axis=1)
    inv = np.where(k > 0, 1 / np.maximum(k, 1), 0).sum(axis=1)
    ney = np.where(nz > 0, nz / np.where(inv > 0, inv, 1), 0)
    pea = np.sqrt((k * k).mean(axis=1))
    poi = k.mean(axis=1)
    return ney.mean() / b, pea.mean() / b, poi.mean() / b


R = {b: ratios(b) for b in BS}
GO = {0.5: (2.30, 1.69, 1.00), 1: (1.32, 1.39, 1.00), 2: (0.88, 1.21, 1.00), 5: (0.79, 1.09, 1.00),
      10: (0.89, 1.05, 1.00), 20: (0.95, 1.02, 1.00)}
assert all(abs(R[b][i] - GO[b][i]) < 0.02 for b in GO for i in range(3))

ALT = ("A graph of the mean estimate divided by the true level, from 0.7 to 2.4, against the true level b on a "
       "logarithmic axis from 0.5 to 20 counts per bin. A dashed curve, Neyman, starts at 2.3, falls below 1 "
       "near b equal to 1.5, reaches about 0.8 at 5 and climbs back toward 1. A dotted curve, Pearson, starts at "
       "1.7 and falls slowly toward 1, staying above it. A solid curve, Poisson, lies on 1 everywhere.")


@figure("f6-02-chi2-bias", size=(FULL, 2.3), aspect="auto", alt=ALT)
def bias(c):
    lx = [math.log10(b) for b in BS]
    f = ph.Frame(c, (math.log10(0.4), math.log10(25)), (0.7, 2.5), box=(0, 0, 4.4, 1.8))
    f.axes("b", "\\hat b / b", "", "", xticks=[math.log10(t) for t in (0.5, 1, 2, 5, 10, 20)],
           xticklabels=["0.5", "1", "2", "5", "10", "20"], yticks=[1, 1.5, 2], grid=False, over=0.1)
    for i, (name, d, col) in enumerate((("Neyman", "dashed", "ink"), ("Pearson", "dotted", "ink"),
                                        ("Poisson", "solid", "accent"))):
        ys = [R[b][i] for b in BS]
        f.curve((lx, ys), color=col, dash=d)
        for x, y in zip(lx, ys):
            f.point(x, y, r=1.5, color=col)
    c.text(f(math.log10(0.62), 2.0), "Neyman", pos="right")
    c.text(f(math.log10(2.2), 1.25), "Pearson", pos="above right")
    c.text(f(math.log10(0.5), 1.0), "Poisson", pos="below right", color="accent")
