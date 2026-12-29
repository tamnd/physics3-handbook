"""Q2, Chapter 9, fig:spn-rows. Four rows of filters and the shares behind each filter.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import bar, magnet, near, row  # noqa: E402

ROWS = ((0, 90), (0, 45, 90), (0, 180), (0, 90, 180))
assert [round(100 * row(r)) for r in ROWS] == [50, 73, 0, 25] and near(row((0, 45)), 0.854, 3)
ALT = ("Four rows of boxes, each with an arrow, and a bar with a number behind each box. Row 1: up, 100, then right, 50. "
       "Row 2: up, 100, then halfway to the right, 85, then right, 73. Row 3: up, 100, then down, 0. Row 4: up, 100, then right, "
       "50, then down, 25.")


@figure("q2-09-rows", size=(FULL, 3.6), alt=ALT)
def rows(c):
    for j, angles in enumerate(ROWS):
        y = -1.95 * j
        c.arrow((-1.3, y), (-0.55, y), color="ink", width=style.VECTOR)
        for i, t in enumerate(angles):
            x, u = 3.6 * i, math.radians(t)
            magnet(c, (x, y), None, 1.1, 1.1)
            c.arrow((x - 0.42 * math.sin(u), y - 0.42 * math.cos(u)), (x + 0.42 * math.sin(u), y + 0.42 * math.cos(u)), color="ink",
                    width=style.CURVE)
            c.label((x, y - 0.55), rf"{t}^\circ", pos="below", size="footnotesize", gap=3)
            p = row(angles[: i + 1])
            c.segment((x + 0.95, y - 0.55), (x + 1.45, y - 0.55), color="ink", width=style.AXIS)
            bar(c, x + 1.2, y - 0.55, 1.1 * p, 0.5)
            c.label((x + 1.2, y - 0.55), f"{100 * p:.0f}", pos="below", size="footnotesize", gap=3)
            if i + 1 < len(angles):
                c.arrow((x + 1.75, y), (x + 3.0, y), color="ink", width=style.VECTOR)
    c.view(-1.5, 8.9, -6.9, 0.7)
