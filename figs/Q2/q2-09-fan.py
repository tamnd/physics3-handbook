"""Q2, Chapter 9, fig:spn-fan. The direction across the field at five heights and five times.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import clock, near  # noqa: E402

LAG = 28.025 * 1000 * 3e-5  # the rates of top and bottom, in GHz
assert near(LAG, 0.84, 2) and near(639 / LAG / 1000, 0.76, 2)
ALT = ("Five rows of arrows, one row for each height in the beam, and five columns for the times 0, one quarter, one half, three quarters "
       "and 1. At the time 0 all arrows point to the right. The middle row never changes. Above the middle the arrows turn to the left, "
       "against the sense of a clock, and below it with the clock. The outer rows turn twice as fast as the next ones. At the time 1 the "
       "outer arrows have turned by half a turn, one in each sense.")


@figure("q2-09-fan", size=(FULL, 3.2), alt=ALT)
def fan(c):
    for i in range(5):
        x = 1.8 * i
        for k in range(-2, 3):
            clock(c, (x, 1.25 * k), 0.95 * cmath.exp(2j * math.pi * i / 4 * k / 4), 0.52)
        name = ("t = 0", r"t = \tfrac14", r"t = \tfrac12", r"t = \tfrac34", "t = 1")[i]
        c.label((x, -3.1), name, pos="below", size="footnotesize", gap=5)
    c.arrow((-1.1, -2.8), (-1.1, 2.9), color="muted", width=style.VECTOR)
    c.text((-1.2, 2.5), "top", pos="left", size="footnotesize", gap=3)
    c.text((-1.2, 0), "middle", pos="left", size="footnotesize", gap=3)
    c.text((-1.2, -2.5), "bottom", pos="left", size="footnotesize", gap=3)
    c.view(-2.9, 7.9, -3.9, 3.0)
