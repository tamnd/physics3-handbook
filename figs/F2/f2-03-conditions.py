"""F2, Chapter 3, fig:rep-conditions. Simulated timings of one swing under repeatability and reproducibility
conditions.

(a) The twenty timings of the text (_f2_03.ONE) by one operator, as a dot plot. (b) Twenty timings by each of three
operators, each with a reaction bias of their own, -0.015 s, +0.005 s and +0.025 s, so that the centres of the rows
(marked) differ by up to 0.04 s (seed 20261224). (c) The histogram of 200 timings by the operator of (a), from the same
model (seed 20261225), in bins 0.02 s wide from 1.55 s to 2.05 s, with the twenty timings of (a) as dots below.
"""

import numpy as np

from _f2_03 import ONE, T_PHONE, dotplot, hbar, timings

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BIAS = (-0.015, 0.005, 0.025)
assert round(max(BIAS) - min(BIAS), 3) == 0.04
RNG = np.random.default_rng(20261224)
ROWS = [timings(RNG, 20) + b for b in BIAS]
H200 = timings(np.random.default_rng(20261225), 200)
X0, X1 = 1.55, 2.05
EDGES = np.round(np.arange(1.55, 2.05 + 1e-9, 0.02), 2)
COUNT = np.histogram(H200, bins=EDGES)[0]
assert COUNT.sum() == 200 and X0 < H200.min() and H200.max() < X1
assert X0 < min(r.min() for r in ROWS) and max(r.max() for r in ROWS) < X1
TOP = int(COUNT.max()) + 4

ALT = ("Simulated data, in three panels with a horizontal scale of time from 1.55 s to 2.05 s. (a) Twenty dots of the "
       "timings of one operator, about one centre near 1.80 s. (b) Three rows of twenty dots, one row for each of "
       "three operators, with a short vertical mark at the centre of each row; the marks are 0.02 s apart. (c) A "
       "histogram of 200 timings by the operator of panel (a), in bars 0.02 s wide that form a single peak near "
       "1.80 s, with the twenty timings of panel (a) as dots between the bars and the time axis.")


@figure("f2-03-conditions", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def conditions(a, b, c):
    # (a) one operator
    f = ph.Frame(a, (X0, X1), (0, 8), box=(0, 0, 1.6, 1.5))
    f.axes("t", "", "s", "", xticks=(1.6, 1.8, 2.0), yticks=[], grid=False, over=0.08)
    dotplot(a, f, ONE, 0.4, 0.5, 0.0105, r=1.5)
    a.caption = "repeatability"
    # (b) three operators, one row each
    f = ph.Frame(b, (X0, X1), (0, 8), box=(0, 0, 1.6, 1.5))
    f.axes("t", "", "s", "", xticks=(1.6, 1.8, 2.0), yticks=[], grid=False, over=0.08)
    for i, (row, bias) in enumerate(zip(ROWS, BIAS, strict=True)):
        y = 0.4 + 2.6 * i
        h = dotplot(b, f, [float(x) for x in row], y, 0.4, 0.0105, r=1.3,
                    color=("series1", "series2", "series3")[i])
        assert h <= 5
        b.segment(f(T_PHONE + bias, y - 0.3), f(T_PHONE + bias, y + 2.0), color="ink", width=style.VECTOR)
    b.caption = "reproducibility"
    # (c) the histogram of 200 timings, with the twenty of (a) below
    f = ph.Frame(c, (X0, X1), (-TOP * 0.25, TOP), box=(0, 0, 1.6, 1.5))
    f.axes("t", "", "s", "", xticks=(1.6, 1.8, 2.0), yticks=[], grid=False, over=0.08)
    for k, n in enumerate(COUNT):
        if n:
            hbar(c, f, EDGES[k], EDGES[k + 1], int(n))
    for x in ONE:
        f.point(x, -TOP * 0.15, r=1.4)
    c.caption = "200 timings"
