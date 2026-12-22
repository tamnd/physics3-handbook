"""F2, Chapter 3, fig:rep-s-spread. The experimental standard deviation s from simulated sets of n normal readings
with sigma = 0.0707 s: histograms of s from 10 000 sets for n = 3, 10 and 30 (seed 20261226), with s in units of
sigma on one scale from 0 to 2.6, and a vertical line at sigma.

Asserted, for the text: for n = 3 the values of s spread from almost zero to about twice sigma; for n = 30 about two
thirds lie within 13 percent of sigma; the relative standard deviation of s is near 1/sqrt(2(n - 1)), 0.50, 0.24 and
0.13; the mean of s is below sigma by about 11 percent for n = 3 and 3 percent for n = 10.
"""

import math

import numpy as np

from _f2_03 import SIG, hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RNG = np.random.default_rng(20261226)
NS = (3, 10, 30)
SETS = 10_000
S = {n: RNG.normal(0, SIG, (SETS, n)).std(axis=1, ddof=1) / SIG for n in NS}   # s in units of sigma
BW = 0.1
EDGES = np.arange(0, 2.6 + 1e-9, BW)
COUNT = {n: np.histogram(S[n], bins=EDGES)[0] for n in NS}
assert np.quantile(S[3], 0.01) < 0.15 and 1.8 < np.quantile(S[3], 0.99) < 2.4
assert 0.6 < np.mean(np.abs(S[30] - 1) < 0.13) < 0.72
for n, r in zip(NS, (0.50, 0.24, 0.13), strict=True):
    assert round(1 / math.sqrt(2 * (n - 1)), 2) == r
assert abs(S[10].std() - 0.24) < 0.02 and abs(S[30].std() - 0.13) < 0.01
assert abs(1 - S[3].mean() - 0.11) < 0.01 and abs(1 - S[10].mean() - 0.03) < 0.01
assert all(COUNT[n].sum() >= 0.995 * SETS for n in NS)
TOP = max(int(COUNT[n].max()) for n in NS)

ALT = ("Simulated data, in three panels, each a histogram of the experimental standard deviation s of 10 000 sets of "
       "readings, in units of sigma, on a horizontal scale from 0 to 2.6, with a vertical line at 1. (a) For n = 3 "
       "the bars are low and spread from near 0 to past 2. (b) For n = 10 they form a peak just below 1, spread "
       "from about 0.4 to 1.7. (c) For n = 30 they form a tall narrow peak near 1, from about 0.6 to 1.4.")


@figure("f2-03-s-spread", size=(FULL, 1.6), panels=3, alt=ALT)
def s_spread(*cs):
    for c, n in zip(cs, NS, strict=True):
        f = ph.Frame(c, (0, 2.6), (0, TOP * 1.08), box=(0, 0, 1.5, 1.1))
        f.axes(r"s/\sigma", "", "", "", xticks=(0, 1, 2), yticks=[], grid=False, over=0.08)
        for k, m in enumerate(COUNT[n]):
            if m:
                hbar(c, f, EDGES[k], EDGES[k + 1], int(m))
        c.segment(f(1, 0), f(1, TOP * 1.08), color="ink", width=style.VECTOR)
        c.caption = f"n = {n}"
