"""Q3, Chapter 1, fig:sym-opening. The decay of cobalt nuclei with their spins in line, and its image in a mirror. The rate of the
electrons in the direction t from the spin goes as 1 - 0.6 cos t, for full alignment and electrons with 0.6 times the speed of light.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, polar  # noqa: E402

BETA, R, UNIT = 0.6, 0.8, 1.15
ANGLES = [11.25 + 22.5 * i for i in range(16)]           # from the upper end of the axis
assert abs(sum(1 - BETA * math.cos(t * DEG) for t in ANGLES) - 16) < 1e-9
ALT = ("Two pictures on the two sides of a double line, which is a mirror. Left: a ball turns around its vertical axis, and its front side "
       "moves to the right. A thick arrow, the spin I, points up. Thin arrows leave the ball in all directions. Those that go down "
       "are up to four times as long as those that go up. Right: the front side of the ball moves to the left, and the thick arrow points "
       "down. The thin arrows are the same as on the left, so the long ones go along the spin now.")


def nucleus(c, x0, s):
    for t in ANGLES:
        n = 1 - BETA * math.cos(t * DEG)
        p, q = polar(R + 0.1, 90 - t), polar(R + 0.1 + UNIT * n, 90 - t)
        c.arrow((x0 + p[0], p[1]), (x0 + q[0], q[1]), color="muted", width=style.VECTOR)
    c.circle((x0, 0), R, color="ink", width=style.VECTOR, fill="light")
    arc = [(x0 + 0.62 * math.sin(a * DEG), -0.05 - 0.26 * math.cos(a * DEG)) for a in range(-75, 76, 5)][::s]
    c.path(arc[:-2], color="ink", width=style.VECTOR)
    c.arrow(arc[-4], arc[-1], color="ink", width=style.VECTOR)
    c.arrow((x0, s * R), (x0, s * 2.45), color="accent", width=1.6 * style.CURVE)
    c.label((x0, s * 2.45), r"\mathbf{I}", pos="above" if s > 0 else "below", color="accent", gap=3)


@figure("q3-01-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    nucleus(c, -3.1, 1)
    nucleus(c, 3.1, -1)
    for x in (-0.05, 0.05):
        c.segment((x, -2.7), (x, 2.7), color="ink", width=style.AXIS)
    c.text((-5.4, 2.6), "(a)", pos="center")
    c.text((0.8, 2.6), "(b)", pos="center")
    c.view(-5.7, 5.7, -3.0, 3.0)
