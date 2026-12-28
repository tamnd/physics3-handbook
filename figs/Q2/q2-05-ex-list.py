"""Q2, Chapter 5, exr:brk-list. The amplitudes 0.8 and -0.6 for the levels 1 and 3 of a box.
"""

import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

assert near(0.8 ** 2 + 0.6 ** 2, 1, 9) and near(0.64 + 0.36 * 9, 3.88, 9) and near((0.8 + 0.6) ** 2 * 2, 3.92, 9)
ALT = ("A bar chart for the levels 1 to 5 of a box. The bar for level 1 goes up to 0.8, the bar for level 3 goes "
       "down to minus 0.6. The others are zero.")


@figure("q2-05-ex-list", size=(WIDE, 2.0), alt=ALT)
def ex_list(c):
    g = ph.Frame(c, (0.4, 5.6), (-0.8, 1.0), box=(0, 0, 5.2, 2.7))
    for y in (-0.6, -0.4, -0.2, 0.2, 0.4, 0.6, 0.8):
        c.segment(g(0.4, y), g(5.6, y), color="light", width=style.GRID)
    g.axes("n", "c_n", "", "", xticks=[1, 2, 3, 4, 5], yticks=[-0.6, 0, 0.4, 0.8], over=(0.12, 0.1))
    c.segment(g(0.4, 0), g(5.6, 0), color="ink", width=style.AXIS)
    for n, v in ((1, 0.8), (3, -0.6)):
        c.region([g(n - 0.3, 0), g(n + 0.3, 0), g(n + 0.3, v), g(n - 0.3, v)], color="accent", k=0.5)
