"""Q2, Chapter 12, fig:vwk-ex-hills. Three hills with the same height and the same width at the energy of the electrons.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import KE, near  # noqa: E402

HILLS = (("A", [(0, 0), (0, 3), (0.8, 3), (0.8, 0)]), ("B", [(0, 0), (0, 3), (1.2, 0)]), ("C", [(0, 0), (0.6, 3), (1.2, 0)]))
G = 2 * KE * math.sqrt(2) * 0.8
assert near(G, 11.6, 0.05) and near(G * 2 / 3, 7.73, 0.01) and near((3.56 * math.exp(-G)) / 3.3e-5, 1, 0.02)
assert near(1.89 * math.exp(-2 * G / 3) / 8.3e-4, 1, 0.01) and near(math.exp(-2 * G / 3) / 4.4e-4, 1, 0.01)
ALT = ("Three hills, all 3 electronvolts high, with a red line at 1 electronvolt that is 0.8 nanometres long inside each hill. A is a box from 0 to 0.8. B "
       "jumps up at 0 and falls evenly to zero at 1.2. C rises evenly from 0 to 0.6 and falls evenly to 1.2.")


@figure("q2-12-ex-hills", size=(FULL, 1.9), alt=ALT)
def hills(c):
    for i, (name, pts) in enumerate(HILLS):
        f = ph.Frame(c, (-0.4, 1.6), (0, 3.3), box=(4.3 * i, 0, 4.3 * i + 2.9, 2.5))
        f.axes("x", "U", "nm", "eV", xticks=(0, 0.4, 0.8, 1.2), yticks=range(4), over=(0.15, 0.1))
        c.region([f(*p) for p in pts], color="ink", k=0.85)
        c.path([f(-0.4, 0), *(f(*p) for p in pts), f(1.6, 0)], color="ink", width=style.CURVE)
        c.segment(f(-0.4, 1), f(1.6, 1), color="accent", width=style.VECTOR)
        c.text(f(1.45, 2.7), name, pos="center")
