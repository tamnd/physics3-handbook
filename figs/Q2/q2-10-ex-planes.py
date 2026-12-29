"""Q2, Chapter 10, fig:idp-ex-planes. Four densities on the plane of two places, for the exercise idp-planes.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near, pair, plane  # noqa: E402

A, B, C, D = pair(1, 3, 1), pair(2, 3, -1), pair(2, 3, 0), pair(2, 2, 0)
for x, y in ((0.13, 0.41), (0.3, 0.77), (0.6, 0.2)):
    assert near(A(x, y), A(1 - x, y), 1e-9) and not near(B(x, y), B(1 - x, y), 0.05) and near(B(x, y), B(y, x), 1e-9)
assert B(0.3, 0.3) < 1e-12 and not near(C(0.13, 0.41), C(0.41, 0.13), 0.05)
ALT = ("Four shaded squares with a dashed diagonal. A: a dark spot in the middle, dark spots in the four corners and paler "
       "ones at the sides. B: white along the diagonal, two dark spots on each side of it and paler ones further off. "
       "C: six equal spots in two columns and three rows. D: four equal spots in two columns and two rows.")


@figure("q2-10-ex-planes", size=(FULL, 1.75), alt=ALT)
def planes(c):
    for k, (rho, name) in enumerate(zip((A, B, C, D), "ABCD")):
        f = plane(c, rho, x=3.0 * k, line="dashed", steps=8, top=max(rho(i / 60, j / 60) for i in range(61) for j in range(61)),
                  names=(k == 3, k == 0))
        c.text(f(0.5, 1), name, pos="above", gap=5)
