"""Q2, Chapter 9, fig:spn-arrow. Ammonia in a field as an arrow, and its two levels. The numbers are those of fig:brk-ammonia.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

HALF, DIP = 0.04936, 4.92e-30 * 1e6 / 1.602176634e-19 * 1e3  # meV, and meV for each MV/m
FIELDS = (0, 1, 2, 3)
assert near(HALF / DIP, 1.61, 2)
ALT = ("Picture a: four arrows from one point in a plane with the axes c x and c z, in millielectronvolts. All of them reach the "
       "same distance to the left, 0.049. Their heights are 0, 0.031, 0.061 and 0.092, for the fields 0, 1, 2 and 3 megavolts "
       "per metre. Picture b: two curves against the field from 0 to 4 megavolts per metre, one above and one below zero. "
       "They start at plus and minus 0.049 and move apart. Four pairs of dots mark the four fields.")


@figure("q2-09-arrow", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def arrow(a, b):
    f = ph.Frame(a, (-0.09, 0.03), (-0.01, 0.11), box=(0, 0, 3.4, 3.4))
    f.axes("c_x", "c_z", "meV", "meV", xticks=[-0.08, -0.04, 0], yticks=[0, 0.05, 0.1], over=(0.12, 0.1))
    a.segment(f(-0.09, 0), f(0.03, 0), color="light", width=style.AXIS)
    a.segment(f(0, -0.01), f(0, 0.11), color="light", width=style.AXIS)
    for e in FIELDS:
        a.arrow(f(0, 0), f(-HALF, DIP * e), color="accent", width=style.VECTOR)
        a.label(f(-HALF, DIP * e), str(e), pos="left", size="footnotesize", gap=5)
    g = ph.Frame(b, (0, 4), (-0.15, 0.15), box=(0, 0, 4.2, 3.4))
    g.axes(r"\mathcal{E}", "E - E_0", "MV/m", "meV", xticks=[0, 1, 2, 3, 4], yticks=[-0.1, 0, 0.1], over=(0.12, 0.1))
    b.segment(g(0, 0), g(4, 0), color="light", width=style.AXIS)
    for s in (1, -1):
        g.curve(lambda x, s=s: s * math.hypot(HALF, DIP * x), n=80, color="ink")
        for e in FIELDS:
            g.point(e, s * math.hypot(HALF, DIP * e), color="accent")
    a.caption, b.caption = "four arrows", "the two levels"
