"""F1, Chapter 10, fig:ssm-walk. Simulated random walks of steps of plus or minus 1 (_f1_10.WALKS, a fixed seed). On
the left, the first five walks of 1000 steps against the number of steps N, with the curves plus and minus sqrt(N).
On the right, the histogram of the end points of all 2000 walks in bins of 10, with the Gaussian of the standard
deviation sqrt(1000) for 2000 walkers.
"""

import math

from phb.figlib import FULL, figure, tint

from _f1_01 import Frame
from _f1_10 import ENDS, WALK_M, WALK_N, WALKS

COLS = ["series1", "series2", "series3", "series4", "series5"]
BIN = 10
EDGES = list(range(-120, 121, BIN))
COUNTS = [sum(1 for e in ENDS if a <= e < a + BIN) for a in EDGES[:-1]]
assert sum(COUNTS) == WALK_M

ALT = ("Two graphs side by side, marked simulated. On the left, the place x of a walker, from minus 100 to 100 up, "
       "against the number of steps N, from 0 to 1000 across. Five jagged lines in five colours start at 0 and "
       "wander up and down; at 1000 steps they end between about minus 50 and 50. Two smooth curves in the accent, "
       "marked plus and minus the square root of N, open out from 0 to about plus and minus 32 at 1000 steps. On "
       "the right, a histogram of the end points of 2000 walks, from minus 120 to 120 across, with the number of "
       "walkers in each bin up to about 260. The bars rise to a peak at 0 and fall on both sides, and a smooth bell "
       "curve in the accent follows their tops.")


@figure("f1-10-walk", size=(FULL, 2.6), alt=ALT)
def walk(c):
    f = Frame(c, (0, WALK_N), (-100, 100), (0, 0, 2.3, 2.0))
    f.axes(xlabel=r"$N$", ylabel=r"$x$", xticks=[0, 500, 1000], yticks=[-100, -50, 0, 50, 100],
           xticklabels=["0", "500", "1000"], yticklabels=["-100", "-50", "0", "50", "100"])
    for p, col in zip(WALKS[:5], COLS):
        c.path(f.pts(range(0, WALK_N + 1, 2), p[::2]), color=col, width=0.5)
    ns = list(range(0, WALK_N + 1, 10))
    for sgn in (1, -1):
        c.path(f.pts(ns, [sgn * math.sqrt(n) for n in ns]), color="accent", width=1.2)
    c.label(f(1000, math.sqrt(1000)), r"+\sqrt{N}", pos="above left", gap=6, color="accent")
    c.label(f(1000, -math.sqrt(1000)), r"-\sqrt{N}", pos="below left", gap=6, color="accent")
    top = 280
    g = Frame(c, (-120, 120), (0, top), (3.0, 0, 5.1, 2.0))
    g.axes(xlabel="end", ylabel="walkers", xticks=[-100, 0, 100], yticks=[0, 100, 200],
           xticklabels=["-100", "0", "100"], yticklabels=["0", "100", "200"])
    for a, n in zip(EDGES[:-1], COUNTS):
        if n:
            c.polygon([g(a, 0), g(a + BIN, 0), g(a + BIN, n), g(a, n)], fill=tint("series1", 0.65), color="series1",
                      width=0.4)
    s = math.sqrt(WALK_N)
    xs = [-120 + 240 * i / 240 for i in range(241)]
    c.path(g.pts(xs, [WALK_M * BIN * math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi)) for x in xs]),
           color="accent", width=1.2)
    c.text(f(0, 100), "simulated", pos="below right", gap=4, color="mutedtext")
    c.text(g(-120, top), "simulated", pos="below right", gap=4, color="mutedtext")
