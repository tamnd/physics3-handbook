"""Q2, Chapter 13, fig:tdp-spiral. A spin on its way to the lower pole, in the laboratory and in the turning frame.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import ball, circle, near, way  # noqa: E402

TIMES = 16  # the levels lie 16 times as far apart as the coupling


def lab(u):
    """The arrow in the laboratory at the part u of the way down: the turning frame runs clockwise."""
    x, y, z = circle(1, 0, math.pi * u)
    f = -math.pi * TIMES * u
    return x * math.cos(f) - y * math.sin(f), x * math.sin(f) + y * math.cos(f), z


assert near(lab(1)[2], -1, 9) and near(math.pi * TIMES / (2 * math.pi), 8, 9)
ALT = ("Two balls seen a little from above, with state 1 at the upper pole and state 2 at the lower pole. On the first ball a black line winds "
       "eight times around the ball on its way from the upper to the lower pole. On the second ball a black line goes straight from pole to pole, "
       "over the front, and a red arrow marked B1 points from the centre through the equator.")


@figure("q2-13-spiral", size=(FULL, 2.8), panels=2, alt=ALT)
def spiral(a, b):
    put = ball(a)
    way(a, [lab(k / 480) for k in range(481)], put, width=style.VECTOR)
    a.arrow(put((0, 0, 0)), put(lab(0.27)), color="ink", width=style.VECTOR)
    put = ball(b)
    b.arrow(put((0, 0, 0)), put((1.35, 0, 0)), color="accent", width=style.CURVE)
    b.label(put((1.35, 0, 0)), "B_1", pos="right", color="accent", gap=3)
    way(b, [circle(1, 0, math.pi * k / 60) for k in range(61)], put)
    b.arrow(put(circle(1, 0, 1.2)), put(circle(1, 0, 1.35)), color="ink", width=style.CURVE)
    for c in (a, b):
        c.view(-1.3, 1.6, -1.4, 1.35)
    a.caption, b.caption = "in the laboratory", "in the turning frame"
