"""Q2, Chapter 4, fig:qho-ex-weights. The weights of the levels of a moved lowest state with the mean 2.5, on squared
paper.
"""

import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04b import poisson  # noqa: E402

MEAN = 2.5
P = [poisson(MEAN, n) for n in range(10)]
assert [f"{p:.3f}" for p in P[:4]] == ["0.082", "0.205", "0.257", "0.214"]
ALT = ("Bars for the levels n from 0 to 9 on squared paper, with probabilities from 0 to 0.28. From n = 0 on the "
       "heights are 0.082, 0.205, 0.257, 0.214, 0.134, 0.067, 0.028, 0.010, 0.003 and 0.001.")


@figure("q2-04-ex-weights", size=(WIDE, 2.4), alt=ALT)
def ex_weights(c):
    g = ph.Frame(c, (-0.7, 9.7), (0, 0.28), box=(0, 0, 8.0, 3.6))
    for n, p in enumerate(P):
        c.region([g(n - 0.32, 0), g(n + 0.32, 0), g(n + 0.32, p), g(n - 0.32, p)], color="accent", k=0.5)
    for i in range(29):
        c.segment(g(-0.7, i / 100), g(9.7, i / 100), color="muted", width=style.CTRL if i % 5 == 0 else 0.2)
    g.axes("n", "", "", "", xticks=list(range(10)), yticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25], over=(0.15, 0.1))
