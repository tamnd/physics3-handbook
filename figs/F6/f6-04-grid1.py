"""F6, Chapter 4, fig:bay-grid1. The posterior of Jeffreys for 0 counts on a grid, and where the grid fails.

(a) The density mu^(-1/2) e^-mu / sqrt(pi) (curve) and its values at the midpoints of 20 cells of width 0.2 (bars),
normalised so that the bars add up to 1. The first cell holds 0.47 of the probability under the curve but its bar,
at the midpoint 0.1, has an area of only 0.32 before the bars are scaled. The scaling spreads what the first
cell misses over all the cells, so every bar stands 19 percent above the curve at its midpoint. (b) The 95 percent point that the grid
gives against the number of cells on [0, 20]: on a grid in mu it falls slowly from 2.07 for 100 cells to 1.93 for
10 000 (dots); on a grid in s = sqrt(mu), where the density is 2 e^(-s^2) / sqrt(pi) and has no infinity, it is
1.921 from 100 cells on (crosses). The exact value is 3.8415 / 2 = 1.9207.
"""
import math

import numpy as np

from _f6_04 import gamma_pdf, grid, logpoisson, quantile, PRIORS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def jeff(mu):
    return logpoisson(0, mu) + PRIORS["jeffreys"](mu)


NS = [30, 100, 300, 1000, 3000, 10000]
Q_MU = [quantile(*grid(jeff, 0, 20, n), 0.95) for n in NS]
Q_S = [quantile(*grid(lambda s: jeff(s * s) + math.log(2 * s), 0, math.sqrt(20), n), 0.95) ** 2 for n in NS]
EXACT = 3.841459 / 2
assert [round(q, 3) for q in (Q_MU[1], Q_MU[3], Q_MU[5])] == [2.066, 1.962, 1.934]
assert all(abs(q - EXACT) < 0.001 for q in Q_S[1:])
X, P, DX = grid(jeff, 0, 4, 20)
FIRST = math.erf(math.sqrt(0.2))           # the probability under the curve from 0 to 0.2
RAW = float(gamma_pdf(0.1, 0.5)) * 0.2     # the area of the first bar before the scaling
assert round(FIRST, 2) == 0.47 and round(RAW, 2) == 0.32 and round(P[0] * DX / RAW, 2) == 1.19

ALT = ("Two graphs. (a) A curve of density against mu from 0 to 4 falls from very high near zero towards zero, and "
       "20 bars of width 0.2 follow it, each a little above the curve; the first bar stops at 1.9 while the curve "
       "goes off the top of the graph. "
       "(b) The 95 percent point, from 1.9 to 2.2, against the number of cells from 30 to 10 000 on a logarithmic "
       "axis: dots fall from 2.07 at 100 cells towards a dashed line at 1.92 but are still above it at 10 000, while "
       "crosses sit on the line from 100 cells on.")


@figure("f6-04-grid1", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def grid1(a, b):
    f = ph.Frame(a, (0, 4), (0, 2.0), box=(0, 0, 2.3, 1.7))
    f.axes("\\mu", "\\text{density}", "", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2], grid=False, over=0.1)
    for x, p in zip(X, P):
        a.polygon([f(x - DX / 2, 0), f(x + DX / 2, 0), f(x + DX / 2, p), f(x - DX / 2, p)], color="ink",
                  width=style.CTRL, fill="light")
    lo, hi = 1e-4, 1.0  # where the density reaches the top of the graph, 2
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gamma_pdf(mid, 0.5) > 2.0 else (lo, mid)
    f.curve(lambda m: float(gamma_pdf(m, 0.5)), lo, 4, color="accent")
    a.caption = "20 cells in $\\mu$"
    g = ph.Frame(b, (1.3, 4.2), (1.9, 2.2), box=(0, 0, 2.3, 1.7))
    g.axes("n", "\\mu_{95}", "", "", xticks=[2, 3, 4], xticklabels=["100", "1000", "10^4"],
           yticks=[1.9, 2.0, 2.1, 2.2], grid=False, over=0.1)
    b.segment(g(1.3, EXACT), g(4.2, EXACT), color="muted", width=style.CTRL, dash="dashed")
    for n, q in zip(NS, Q_MU):
        if q <= 2.2:
            g.point(math.log10(n), q, r=1.8, color="accent")
    for n, q in zip(NS, Q_S):
        p = g(math.log10(n), q)
        b.segment(p + (-0.04, -0.04), p + (0.04, 0.04), color="ink", width=style.CTRL)
        b.segment(p + (-0.04, 0.04), p + (0.04, -0.04), color="ink", width=style.CTRL)
    b.caption = "the 95 percent point"
