"""Q3, Chapter 1, fig:sym-conjugate. A running wave and its star, as hands along a line.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import clock  # noqa: E402

N, STEP = 13, math.pi / 6
ALT = ("Two rows of thirteen circles along an axis x, each with a hand. In the upper row the hand starts to the right and turns by 30 degrees to the "
       "left from circle to circle, one full turn from the first to the last. An arrow above the row points to the right. In the lower row the "
       "hand turns by 30 degrees to the right from circle to circle, and the arrow points to the left. At each place the two hands are "
       "mirror images in the horizontal line.")


@figure("q3-01-conjugate", size=(FULL, 2.3), alt=ALT)
def conjugate(c):
    for y, s, name, f in ((0, 1, "(a)", r"e^{ikx}"), (-2.3, -1, "(b)", r"e^{-ikx}")):
        for j in range(N):
            clock(c, (j, y), cmath.exp(1j * s * STEP * j), 0.46)
        c.text((-1.7, y + 0.8), name, pos="center")
        c.label((-1.3, y), f, pos="center")
        c.arrow((6 - 1.6 * s, y + 0.8), (6 + 1.6 * s, y + 0.8), color="ink", width=style.VECTOR)
    c.arrow((-0.6, -3.1), (13.0, -3.1), color="muted", width=style.AXIS)
    c.label((13.0, -3.1), "x", pos="right", size="footnotesize")
    c.view(-2.1, 13.5, -3.4, 1.1)
