"""M1, Chapter 2, fig:exr-wall (Problem exr:clear-the-wall).

A ball is kicked from the ground at 18 m/s toward a wall 4.0 m high, 20 m away. The paths at 31.7 and 69.6 degrees
just touch the top of the wall; the angles between them clear it. Drawn to scale.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ground  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

V0, D, WALL = 18.0, 20.0, 4.0
K = G * D * D / (2 * V0 * V0)
DISC = D * D - 4 * K * (WALL + K)
assert DISC > 0

ALT = ("A ball on the ground at the left, a wall 4.0 m high 20 m to the right, and a dashed path from the ball "
       "over the wall at an unknown angle theta.")


@figure("m1-02-exr-wall", size=(HALF + 0.5, 1.7), alt=ALT)
def wall(c):
    ground(c, -1.5, 30, step=1.0)
    c.polygon([(D, 0), (D + 0.6, 0), (D + 0.6, WALL), (D, WALL)], color="ink", width=0.7, fill="black!15")
    th = math.radians(50)
    vx, vy = V0 * math.cos(th), V0 * math.sin(th)
    tf = 2 * vy / G
    pts = [(vx * t, vy * t - 0.5 * G * t * t) for t in [tf * k / 80 for k in range(81)]]
    c.curve(pts, color="accent", dash="dashed")
    c.circle((0, 0.3), 0.3, color="ink", width=0.6)
    c.vector((0, 0.3), (2.5 * math.cos(th), 2.5 * math.sin(th)), color="ink", label=r"\mathbf{v}_0", pos="left")
    c.angle((0, 0.3), (1, 0.3), (math.cos(th), 0.3 + math.sin(th)), r"\theta", r=16)
    c.arrow((0, -1.2), (D, -1.2), color="ink", width=0.5, both=True)
    c.label((D / 2, -1.2), r"20\ \mathrm{m}", pos="below")
    c.arrow((D + 1.4, 0), (D + 1.4, WALL), color="ink", width=0.5, both=True)
    c.label((D + 1.4, WALL / 2), r"4.0\ \mathrm{m}", pos="right")
