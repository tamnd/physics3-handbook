"""Q2, Chapter 9, fig:spn-ex-levels. The distance of two levels of a superconducting ring. SIMULATED with a fixed seed: the
distance is sqrt(5.4^2 + (1.9 x)^2) GHz, with a spread of 0.06 GHz.
"""

import math
import random
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

DRAW = random.Random(9)
POINTS = [(x / 2, math.hypot(5.4, 0.95 * x) + DRAW.gauss(0, 0.06)) for x in range(-14, 15)]
assert near(math.hypot(5.4, 1.9 * 6), 12.6, 1) and near(5.4 / 1.9, 2.8, 1) and near(5.4 * math.sqrt(2), 7.6, 1)
ALT = ("Simulated dots on a curve that is open upwards, against a current from minus 7 to 7 microamperes. The lowest dot "
       "is at 5.4 gigahertz at zero current. At 6 microamperes the dots are at 12.6. Far from the middle the two arms are almost "
       "straight.")


@figure("q2-09-ex-levels", size=(WIDE, 2.6), alt=ALT)
def ex_levels(c):
    g = ph.Frame(c, (-7.5, 7.5), (0, 15), box=(0, 0, 6.2, 3.4))
    g.axes(r"x\ (\mu\mathrm{A})", r"\Delta E/h", "", "GHz", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[0, 5, 10, 15], over=(0.12, 0.1))
    c.segment(g(-7.5, 5.4), g(7.5, 5.4), color="light", width=style.AXIS)
    c.segment(g(0, 0), g(0, 15), color="light", width=style.AXIS)
    for x, y in POINTS:
        g.point(x, y, color="accent")
