"""Q3, Chapter 1, fig:sym-steps. A quarter turn of a hand in 1, 3 and 10 steps of the form 1 - i t/N.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import near, polar  # noqa: E402

T = math.pi / 2
PATHS = {n: [(1 - 1j * T / n) ** k for k in range(n + 1)] for n in (1, 3, 10)}
for n, r in ((1, 1.86), (3, 1.44), (10, 1.13)):
    assert near(abs(PATHS[n][-1]), r, 2) and near(abs(PATHS[n][-1]), (1 + T * T / n / n) ** (n / 2), 9)
ALT = ("An arrow of length 1 points to the right from the centre. From its tip three paths lead downwards. One long straight step ends far below, at a "
       "distance of 1.86 from the centre. Three steps bend and end at 1.44. Ten small steps follow a thin quarter circle closely and end at 1.13, a "
       "little left of straight below. Thin lines join the centre with the three ends, marked N = 1, N = 3 and N = 10.")


@figure("q3-01-steps", size=(0.8 * FULL, 3.0), alt=ALT)
def steps(c):
    c.path([polar(1, -t) for t in range(0, 91, 3)], color="muted", width=style.AXIS)
    c.arrow((0, 0), (0, -1), color="muted", width=style.CTRL)
    c.arrow((0, 0), (1, 0), color="ink", width=style.CURVE)
    c.label((0.5, 0), "1", pos="above", size="footnotesize")
    for n, color in ((1, "series2"), (3, "ink"), (10, "accent")):
        pts = [(z.real, z.imag) for z in PATHS[n]]
        c.segment((0, 0), pts[-1], color=color, width=style.AXIS, dash="dashed")
        c.path(pts, color=color, width=style.CURVE)
        for p in pts[1:]:
            c.point(p, color=color)
        c.label(pts[-1], f"N = {n}", pos="right" if n == 1 else "below", size="footnotesize", color=color, gap=5)
    c.view(-0.9, 2.2, -1.75, 0.25)
