"""Q2, Chapter 5, exr:brk-field-line. The frequency of a line between two levels in a field, f0 = 10 GHz and d = 3.0e-30 C m.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

F0, SLOPE = 10.0, 2 * 3.0e-30 * 1e6 / 6.62607015e-34 / 1e9  # GHz, and GHz for each MV/m
assert near(math.hypot(F0, 3 * SLOPE), 28.9, 1) and near(F0 / SLOPE, 1.10, 2)
ALT = ("Seven dots against the field from 0 to 3 megavolts per metre, on a grid. The first dot is at 10 gigahertz. The "
       "dots rise slowly at first and then along a straight line, up to 29 gigahertz at the last one.")


@figure("q2-05-ex-line", size=(WIDE, 2.4), alt=ALT)
def ex_line(c):
    g = ph.Frame(c, (0, 3.2), (0, 32), box=(0, 0, 6.2, 3.3))
    for y in range(2, 33, 2):
        c.segment(g(0, y), g(3.2, y), color="light", width=style.GRID)
    for x in (0.5, 1, 1.5, 2, 2.5, 3):
        c.segment(g(x, 0), g(x, 32), color="light", width=style.GRID)
    g.axes(r"\mathcal{E}", "f", "MV/m", "GHz", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 10, 20, 30], over=(0.12, 0.1))
    for i in range(7):
        g.point(i / 2, math.hypot(F0, i / 2 * SLOPE), color="accent")
