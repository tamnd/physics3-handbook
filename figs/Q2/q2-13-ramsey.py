"""Q2, Chapter 13, fig:tdp-ramsey. Two half pulses with a wait between them, on the ball of the turning frame.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import arrow, ball, circle, near, turn, way  # noqa: E402

RUN = 60  # the angle of the wait in degrees
HALF = turn((1, 0), 1, 0, math.pi / 2)


def after(run, th):
    """The arrow after the first half pulse, a wait with the angle run and a second push through the angle th, all in degrees."""
    b = turn(HALF, 0, 1, math.radians(run))
    return arrow(turn(b, 1, 0, math.radians(th)))


assert near(after(0, 90)[2], -1, 9) and near(after(180, 90)[2], 1, 9)
assert all(near((1 - after(r, 90)[2]) / 2, math.cos(math.radians(r / 2)) ** 2, 9) for r in (30, 60, 120))
ALT = ("Three balls seen a little from above, with state 1 at the upper pole and state 2 at the lower pole. First ball: a line runs from the upper pole down to the "
       "equator, and an arrow points to its end. Second ball: the arrow has moved along the equator, and a curved line shows its way. Third ball: a black "
       "line runs from the first place on the equator down to the lower pole. A dashed red line runs from the opposite place up to the upper pole.")


@figure("q2-13-ramsey", size=(FULL, 2.3), panels=3, alt=ALT)
def ramsey(a, b, c):
    o = (0, 0, 0)
    for p in (a, b, c):
        put = ball(p)
        p.view(-1.25, 1.25, -1.45, 1.4)
    way(a, [circle(1, 0, math.radians(k)) for k in range(0, 91, 3)], put)
    a.arrow(put(circle(1, 0, math.radians(48))), put(circle(1, 0, math.radians(58))), color="ink", width=style.CURVE)
    a.arrow(put(o), put(circle(1, 0, math.pi / 2)), color="ink", width=style.CURVE)
    b.arrow(put(o), put(after(0, 0)), color="muted", width=style.VECTOR)
    way(b, [after(k, 0) for k in range(0, RUN + 1, 3)], put)
    b.arrow(put(o), put(after(RUN, 0)), color="ink", width=style.CURVE)
    b.label(put(tuple(0.55 * x for x in after(RUN / 2, 0))), r"\delta T", pos="center")
    for run, col, dash in ((0, "ink", None), (180, "accent", "dashed")):
        pts = [put(after(run, k)) for k in range(0, 91, 3)]
        c.path(pts, color=col, width=style.CURVE, dash=dash or "solid", arrow="->")
        c.point(pts[0], color=col, r=2.4)
    a.caption, b.caption, c.caption = "first half pulse", "wait", "second half pulse"
