"""Q1, Chapter 1, fig:cri-mode-count. The number of lattice points with n_x, n_y, n_z >= 1 inside a sphere of radius
R, counted exactly, against the volume pi R^3 / 6 of one eighth of the sphere (log-log axes).

The program counts the points and checks the ratios of the caption: 0.58 at R = 5 and 0.94 at R = 40.
"""

import math

from _q1_01 import log_ticks

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def count(r: float) -> int:
    r2, m, total = r * r, int(r), 0
    for i in range(1, m + 1):
        for j in range(1, m + 1):
            rest = r2 - i * i - j * j
            if rest >= 1:
                total += math.isqrt(int(rest))
    return total


RS = [2, 3, 4, 5, 7, 10, 14, 20, 28, 40, 50]
NS = [count(r) for r in RS]
RATIO = {r: n / (math.pi * r ** 3 / 6) for r, n in zip(RS, NS)}
assert f"{RATIO[5]:.2f}" == "0.58" and f"{RATIO[40]:.2f}" == "0.94"
assert all(n < math.pi * r ** 3 / 6 for r, n in zip(RS, NS))

ALT = ("A log-log plot of the number of lattice points with positive whole coordinates inside a sphere of radius"
       " R, against R from 2 to 50. Dots from the exact count lie a little below a straight line of slope 3, the"
       " formula pi R cubed over 6, and come closer to it as R grows.")


@figure("q1-01-mode-count", size=(WIDE, 2.5), alt=ALT)
def mode_count(c):
    x0, x1, y0, y1 = 0.0, math.log10(60), 0.0, 5.0
    g = ph.Frame(c, (x0, x1), (y0, y1), box=(0, 0, 5.0, 3.0))
    c.path([g(x0, y0), g(x1, y0) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([g(x0, y0), g(x0, y1) + (0, 0.3)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, 0, 1, y0, labels={0: "1", 1: "10"})
    for m in (2, 3, 4, 5):
        c.tick(g(1 + math.log10(m), y0), (0, 1), length=1.6)
    c.label(g(math.log10(50), y0), "50", pos="below", size="footnotesize", gap=2.6, tick=True)
    log_ticks(c, g, 0, 5, x0, which="y", minor=False)
    c.label(g(x1, y0) + (0.3, 0), "R", pos="right", gap=3)
    c.label(g(x0, y1) + (0, 0.3), r"\text{number of points}", pos="right", gap=4)
    g.curve(lambda x: math.log10(math.pi * 10 ** (3 * x) / 6), math.log10(1.5), x1, color="accent",
            label=r"\pi R^3/6", at=0.75, pos="above left")
    for r, n in zip(RS, NS):
        g.point(math.log10(r), math.log10(n), color="ink", r=2.0)
