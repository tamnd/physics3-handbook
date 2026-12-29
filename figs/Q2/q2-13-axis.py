"""Q2, Chapter 13, fig:tdp-axis. A steady coupling turns the state around an axis that the distance of the levels tilts.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import ball, circle, near, way  # noqa: E402

SIDE, LIFT = math.radians(68), math.radians(12)
LOW = {0: -1, 1: 0, 3: 0.8}  # the lowest height that the state reaches
assert all(near(circle(1, -d, math.pi)[2], z, 9) for d, z in LOW.items())
ALT = ("Three balls seen from the side, with state 1 at the upper pole and state 2 at the lower pole. Each has a red arrow from the centre and a "
       "black circle on the ball that begins at the upper pole. First ball: the arrow is level, and the circle goes through both poles. "
       "Second ball: the arrow points down to the right at 45 degrees, and the circle goes from the pole down to the equator. "
       "Third ball: the arrow points steeply down, and the circle is small and stays near the upper pole.")


@figure("q2-13-axis", size=(FULL, 2.3), panels=3, alt=ALT)
def axis(*cs):
    for c, (d, name) in zip(cs, ((0, r"\omega_0 = 0"), (1, r"\omega_0 = \Omega"), (3, r"\omega_0 = 3\,\Omega"))):
        put = ball(c, turn=SIDE, lift=LIFT)
        way(c, [circle(1, -d, math.radians(3 * k)) for k in range(121)], put, turn=SIDE)
        c.arrow(put(circle(1, -d, math.radians(70))), put(circle(1, -d, math.radians(80))), color="ink", width=style.CURVE)
        s = 1.3 / math.hypot(1, d)
        c.arrow(put((0, 0, 0)), put((s, 0, -d * s)), color="accent", width=style.CURVE)
        c.point(put(circle(1, -d, math.pi)), color="ink", r=2.2)
        c.view(-1.25, 1.5, -1.45, 1.35)
        c.caption = f"${name}$"
