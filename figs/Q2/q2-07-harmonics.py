"""Q2, Chapter 7, fig:agm-harmonics. The densities of the first nine spherical harmonics as shading on balls.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import Ball, shade, theta  # noqa: E402

TOP = theta(2, 0, 0) ** 2
ALT = ("Nine balls in three rows, with an axis that leaves each ball at the top. First row, l equal to 0: one ball in an even light "
       "grey. Second row, l equal to 1: for m equal to 0 the poles are dark and the equator is white, for m equal to minus 1 and 1 "
       "there is a grey belt around the equator. Third row, l equal to 2: for m equal to 0 the poles are the darkest places of all "
       "and there is a light belt at the equator, for minus 1 and 1 two belts lie north and south of a white equator, and for minus "
       "2 and 2 there is one belt at the equator.")


@figure("q2-07-harmonics", size=(FULL, 3.5), alt=ALT)
def harmonics(c):
    r, dx, dy = 0.8, 2.0, 2.3
    for l in range(3):
        for m in range(-l, l + 1):
            shade(Ball(c, (m * dx, -l * dy), r), l, m, TOP)
        c.label((-2 * dx - 1.1, -l * dy), f"l = {l}", pos="left", size="footnotesize")
    for m in range(-2, 3):
        c.label((m * dx, -2 * dy - r), (f"m_l = {m}" if m == -2 else str(m)), pos="below", size="footnotesize", gap=5)
