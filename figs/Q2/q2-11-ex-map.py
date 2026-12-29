"""Q2, Chapter 11, fig:ptb-ex-map. Lines of equal u21^2 + u12^2 on a square drum.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

def both(x, y):
    a, b = math.sin(math.pi * x) ** 2, math.sin(math.pi * y) ** 2
    return 16 * a * b * (2 - a - b)


PEAK = 0.304
assert near(both(PEAK, PEAK), 4.74, 5e-3) and near(both(0.5, 0.5), 0, 1e-12) and near(both(0.2, 0.4), 3.75, 0.02)
ALT = ("A square drum with x and y from 0 to 1. Around each of four dots, at 0.30 and 0.70 in both directions, closed lines for the values 4, 3 "
       "and 2 are nested. The line for 1 runs near the edge around all four dots, and a second one runs around the middle.")


@figure("q2-11-ex-map", size=(0.62 * FULL, 2.9), alt=ALT)
def chart(c):
    g = ph.Frame(c, (0, 1), (0, 1), box=(0, 0, 4, 4))
    g.axes("x/L", "y/L", "", "", xticks=[i / 10 for i in range(0, 11, 2)], yticks=[i / 10 for i in range(0, 11, 2)], over=(0.15, 0.15))
    c.path([g(0, 0), g(1, 0), g(1, 1), g(0, 1)], color="ink", width=style.AXIS, closed=True)
    for at in (1, 2, 3, 4):
        for p in ph.contour(both, (0, 1, 0, 1), at, 160):
            c.path([g(*q) for q in p], color="accent" if at == 4 else "ink", width=style.AXIS)
        x = next(i / 1000 for i in range(1, 500) if both(i / 1000, PEAK) > at)
        c.label(g(x, PEAK), str(at), pos="center", size="footnotesize", color="accent" if at == 4 else "ink", halo=True)
    for x in (PEAK, 1 - PEAK):
        for y in (PEAK, 1 - PEAK):
            c.point(g(x, y), color="ink", r=1.8)
