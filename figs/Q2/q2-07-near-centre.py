"""Q2, Chapter 7, fig:agm-near-centre. The factor u/r of the lowest states in a round well for l = 0 to 3.
"""

import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import bessel, near, roots  # noqa: E402

FIRST = [roots(l, 8)[0] for l in range(4)]
LOOK = [("ink", "solid"), ("accent", "solid"), ("ink", "dashed"), ("accent", "dashed")]


def values(l, n=200):
    raw = [(i / n, bessel(l, FIRST[l] * i / n) / (FIRST[l] * i / n)) for i in range(1, n + 1)]
    top = 1.0 if l == 0 else max(y for _, y in raw)
    return [(0.0, 1.0 if l == 0 else 0.0)] + [(x, y / top) for x, y in raw]


DATA = [values(l) for l in range(4)]
PEAK = [max(d, key=lambda q: q[1])[0] for d in DATA]
assert near(FIRST[2], 5.7635, 4) and near(FIRST[3], 6.9879, 4) and PEAK[0] == 0 and near(PEAK[1], 0.46, 1)
ALT = ("Four curves against r from 0 to R, all with the largest value 1 and all zero at R. The curve for l equal to 0 starts at 1 in the "
       "centre. The curve for 1 starts at zero with a straight rise and has its top at 0.46 R. The curve for 2 starts flat and has its top at "
       "0.58 R. The curve for 3 stays close to zero for longer and has its top at 0.65 R.")


@figure("q2-07-near-centre", size=(WIDE, 2.5), alt=ALT)
def centre(c):
    g = ph.Frame(c, (0, 1), (0, 1), box=(0, 0, 7.4, 3.6))
    g.axes("r/R", "u/r", "", "", xticks=[0, 0.5, 1], yticks=[0, 1], over=(0.3, 0.35))
    for l, (col, dash) in enumerate(LOOK):
        c.path([g(*q) for q in DATA[l]], color=col, width=style.CURVE, dash=dash)
    for l, y, pos in ((0, 0.93, "above right"), (1, 0.5, "above left"), (2, 0.34, "above left"), (3, 0.12, "below right")):
        side = DATA[l] if l == 0 else [q for q in DATA[l] if q[0] < PEAK[l]]
        x, y = min(side, key=lambda q: abs(q[1] - y))
        c.label(g(x, y), f"l = {l}" if l == 0 else str(l), pos=pos, size="footnotesize", gap=2)
