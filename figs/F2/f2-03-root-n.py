"""F2, Chapter 3, fig:rep-root-n. The 1/sqrt(n) law in simulated timings with sigma = 0.0707 s (normal errors, the
centre 1.7952 s; seed 20261227).

(a) Histograms of 10 000 means of n timings for n = 1, 4 and 16, one row each on one scale from 1.55 s to 2.05 s, in
bins 0.01 s wide: the standard deviation of the means is asserted to halve with each fourfold increase of n. (b) The
standard deviation of 10 000 means against n = 1, 2, 4, ..., 256 on logarithmic axes, as dots, and the line
sigma/sqrt(n) of slope -1/2; every dot is asserted to lie within 3 percent of the line.
"""

import math

import numpy as np

from _f2_03 import SIG, T_PHONE, hbar, logticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RNG = np.random.default_rng(20261227)
SETS = 10_000


def means(n):
    return T_PHONE + RNG.normal(0, SIG, (SETS, n)).mean(axis=1)


HIST_N = (1, 4, 16)
M = {n: means(n) for n in HIST_N}
EDGES = np.round(np.arange(1.55, 2.05 + 1e-9, 0.01), 2)
COUNT = {n: np.histogram(M[n], bins=EDGES)[0] for n in HIST_N}
SD = {n: float(M[n].std(ddof=1)) for n in HIST_N}
assert abs(SD[1] / SD[4] - 2) < 0.08 and abs(SD[4] / SD[16] - 2) < 0.08
assert COUNT[1].sum() > 0.999 * SETS
LOG_N = [2 ** k for k in range(9)]
SDN = [float(means(n).std(ddof=1)) for n in LOG_N]
assert all(abs(s * math.sqrt(n) / SIG - 1) < 0.03 for n, s in zip(LOG_N, SDN, strict=True))

ALT = ("Simulated data, in two panels. (a) Three histograms, one above the other, on one scale of time from 1.55 s to "
       "2.05 s, for means of n = 1, 4 and 16 timings. Each is a bell centred near 1.80 s; the bell for n = 4 is half "
       "as wide as that for n = 1, and the bell for n = 16 half as wide again, and taller. (b) A graph on logarithmic "
       "axes of the standard deviation of the means, in seconds, from 0.003 to 0.1, against n from 1 to 256. Nine "
       "dots lie on a straight line falling with slope -1/2, from 0.07 s at n = 1 to 0.0044 s at n = 256.")


@figure("f2-03-root-n", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def root_n(a, b):
    top = max(int(COUNT[n].max()) for n in HIST_N)
    for i, n in enumerate(HIST_N):
        f = ph.Frame(a, (1.55, 2.05), (0, top), box=(0, 1.75 - 0.85 * i, 2.4, 1.75 - 0.85 * i + 0.7))
        if i == len(HIST_N) - 1:
            f.axes("t", "", "s", "", xticks=(1.6, 1.8, 2.0), yticks=[], grid=False, over=0.08)
        else:
            a.segment(f(1.55, 0), f(2.05, 0), color="ink", width=style.AXIS)
        for k, m in enumerate(COUNT[n]):
            if m:
                hbar(a, f, EDGES[k], EDGES[k + 1], int(m), color="accent")
        a.label(f(1.56, top * 0.75), f"n = {n}", pos="right")
    a.caption = "means of n timings"
    g = ph.Frame(b, (0, math.log10(300)), (math.log10(0.003), math.log10(0.1)), box=(0, 0, 2.4, 2.4))
    g.axes("n", r"\sigma(\bar{q})", "", "s", xticks=[], yticks=[], grid=False, over=0.1)
    logticks(b, g, (1, 4, 16, 64, 256), "x")
    logticks(b, g, (0.003, 0.01, 0.03, 0.1), "y")
    g.curve((np.log10([1, 300]), np.log10([SIG, SIG / math.sqrt(300)])), color="ink", width=style.VECTOR)
    b.label(g(math.log10(30), math.log10(SIG / math.sqrt(30))), r"\sigma/\sqrt{n}", pos="above right", gap=4)
    for n, s in zip(LOG_N, SDN, strict=True):
        g.point(math.log10(n), math.log10(s), r=2.0)
    b.caption = "standard deviation of the mean"
