"""Q2, Chapter 2, fig:sst-count. The number of bound states N = 1 + floor(2 z_0/pi) of eq:sst-count, with the
three wells of fig:sst-circle.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import radius  # noqa: E402

ALT = ("A staircase of the number of bound states N against z zero, from 0 to 7. It starts at 1 and goes up by one "
       "step at one half pi, pi, three halves pi and 2 pi. Dots on the steps mark the wells of 1 electronvolt at "
       "1.28 with one state, of 10 electronvolts at 4.05 with three, and of 20 electronvolts at 5.73 with four.")


@figure("q2-02-count", size=(WIDE, 2.2), alt=ALT)
def count(c):
    g = ph.Frame(c, (0, 7), (0, 5.4), box=(0, 0, 8.0, 3.6))
    g.axes("z_0", "N", "", "", xticks=[0, math.pi / 2, math.pi, 1.5 * math.pi, 2 * math.pi], yticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["0", r"\pi/2", r"\pi", r"3\pi/2", r"2\pi"], over=(0.2, 0.1))
    for n in range(1, 6):
        x0, x1 = (n - 1) * math.pi / 2, min(7, n * math.pi / 2)
        c.segment(g(x0, n), g(x1, n), color="ink", width=style.CURVE)
        if n < 5:
            c.segment(g(x1, n), g(x1, n + 1), color="muted", width=style.CTRL, dash="dotted")
    for u in (1, 10, 20):
        r = radius(u, 0.5)
        n = 1 + math.floor(2 * r / math.pi)
        c.point(g(r, n), color="accent", r=2.6)
        c.label(g(r, n), rf"{u}\,\mathrm{{eV}}", pos="above", color="accent", size="footnotesize", gap=4)
