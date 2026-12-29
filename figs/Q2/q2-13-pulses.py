"""Q2, Chapter 13, fig:tdp-pulses. Pulses of 90, 180 and 360 degrees on the ball of the turning frame.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import ball, circle, near, way  # noqa: E402

assert near(circle(1, 0, math.pi / 2)[2], 0, 9) and near(circle(1, 0, math.pi)[2], -1, 9)
ALT = ("Three balls seen a little from above, with state 1 at the upper pole and state 2 at the lower pole. Each has a red arrow for the weak "
       "field, from the centre through the equator, and a black line that begins at the upper pole. On the first ball it ends on the equator, on the second at "
       "the lower pole, and on the third it goes all the way around and ends at the upper pole. A black arrow from the centre shows the state at the end.")


@figure("q2-13-pulses", size=(FULL, 2.3), panels=3, alt=ALT)
def pulses(*cs):
    for c, n in zip(cs, (90, 180, 360)):
        put = ball(c)
        c.arrow(put((0, 0, 0)), put((1.35, 0, 0)), color="accent", width=style.CURVE)
        way(c, [circle(1, 0, math.radians(k)) for k in range(0, n + 1, 3)], put)
        c.arrow(put(circle(1, 0, math.radians(48))), put(circle(1, 0, math.radians(58))), color="ink", width=style.CURVE)
        if n == 360:
            c.arrow(put(circle(1, 0, math.radians(262))), put(circle(1, 0, math.radians(275))), color="ink", width=style.AXIS)
        c.arrow(put((0, 0, 0)), put(circle(1, 0, math.radians(n))), color="ink", width=style.CURVE)
        c.view(-1.25, 1.25, -1.45, 1.4)
        c.caption = rf"$\theta = {n}^\circ$"
