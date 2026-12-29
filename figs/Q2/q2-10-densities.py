"""Q2, Chapter 10, fig:idp-densities. The density of two particles in the states 1 and 2 of a box, for the three cases.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near, pair, plane  # noqa: E402

TOP = max(pair(1, 2, 1)(i / 200, i / 200) for i in range(201))
assert near(TOP, 4.74, 0.01)   # 2 a^2 b^2 = 8 sin^2 sin^2
ALT = ("Three squares with x 1 to the right and x 2 upwards, shaded by the density. Picture a: two dark spots at mid width, one "
       "below and one above the middle. Picture b: two dark spots on the diagonal, at the lower left and the upper right. "
       "Picture c: two dark spots off the diagonal, at the upper left and the lower right, and a white band along the diagonal.")


@figure("q2-10-densities", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def densities(a, b, c):
    for p, sign, name in ((a, 0, "two that differ"), (b, 1, "plus sign"), (c, -1, "minus sign")):
        plane(p, pair(1, 2, sign), top=TOP)
        p.caption = name
