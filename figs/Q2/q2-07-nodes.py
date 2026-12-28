"""Q2, Chapter 7, fig:agm-nodes. The sign of the real part of the harmonics with l = 3 on balls.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import Ball, signs  # noqa: E402

ALT = ("Four balls with an axis at the top. First, m equal to 0: three circles around the axis cut the ball into four belts, in turn "
       "red and white. Second, m equal to 1: two circles around the axis and one circle through the poles. Third, m equal to 2: the "
       "equator and two circles through the poles. Fourth, m equal to 3: three circles through the poles cut the ball like an "
       "orange, and the slices are red and white in turn.")


@figure("q2-07-nodes", size=(FULL, 1.75), alt=ALT)
def nodes(c):
    for m in range(4):
        signs(Ball(c, (2.7 * m, 0), 1.1), 3, m)
        c.label((2.7 * m, -1.1), f"m_l = {m}", pos="below", size="footnotesize", gap=5)
