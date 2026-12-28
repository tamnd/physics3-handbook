"""Q2, Chapter 7, exr:agm-read-balls. Four harmonics as signs on balls.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import Ball, signs  # noqa: E402

STATES = {"A": (2, 1), "B": (3, 3), "C": (3, 1), "D": (4, 2)}
ALT = ("Four balls with an axis at the top, in red and white parts. A: one circle through the poles and one around the axis at the equator. B: three "
       "circles through the poles and none around the axis. C: one circle through the poles and two around the axis, north and south "
       "of the equator. D: two circles through the poles and two around the axis.")


@figure("q2-07-ex-balls", size=(FULL, 1.75), alt=ALT)
def balls(c):
    for i, (name, (l, m)) in enumerate(STATES.items()):
        signs(Ball(c, (2.7 * i, 0), 1.1), l, m)
        c.text((2.7 * i, -1.1), name, pos="below", size="footnotesize", gap=5)
