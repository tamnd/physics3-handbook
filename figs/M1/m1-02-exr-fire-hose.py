"""M1, Chapter 2, fig:exr-fire-hose (Problem exr:fire-hose).

A firefighter holds a nozzle 1.0 m above the ground, 15 m from a wall. The sill of an open window is 10 m above the
ground. The water leaves the nozzle at 18 m/s. The two jets that reach the sill leave at 47.8 and 73.1 degrees. Drawn
to scale; the figure shows only the set-up, with one jet dashed.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ground  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

V0, D, H0, SILL = 18.0, 15.0, 1.0, 10.0
K = G * D * D / (2 * V0 * V0)
assert D * D - 4 * K * (SILL - H0 + K) > 0

ALT = ("A firefighter at the left holds a nozzle 1.0 m above the ground. A wall stands 15 m to the right with an "
       "open window whose sill is 10 m up. A dashed jet of water rises from the nozzle toward the window.")


@figure("m1-02-exr-fire-hose", size=(HALF + 0.3, 2.4), alt=ALT)
def hose(c):
    ground(c, -2, 19, step=0.8)
    c.polygon([(D, 0), (D + 1.2, 0), (D + 1.2, 14), (D, 14)], color="ink", width=0.7, fill="black!10")
    c.polygon([(D, SILL), (D + 1.2, SILL), (D + 1.2, SILL + 2.2), (D, SILL + 2.2)], color="ink", width=0.6,
              fill="white")
    c.segment((-0.4, 0), (-0.4, 1.4), color="ink", width=1.2)
    c.circle((-0.4, 1.75), 0.3, color="ink", width=0.7)
    c.segment((-0.4, 1.0), (0, H0), color="ink", width=1.0)
    th = math.radians(47.8)
    vx, vy = V0 * math.cos(th), V0 * math.sin(th)
    t1 = D / vx
    pts = [(vx * t, H0 + vy * t - 0.5 * G * t * t) for t in [t1 * k / 60 for k in range(61)]]
    c.curve(pts, color="accent", dash="dashed")
    c.arrow((0, -1.0), (D, -1.0), color="ink", width=0.5, both=True)
    c.label((D / 2, -1.0), r"15\ \mathrm{m}", pos="below")
    c.arrow((D + 2.0, 0), (D + 2.0, SILL), color="ink", width=0.5, both=True)
    c.label((D + 2.0, SILL / 2), r"10\ \mathrm{m}", pos="right")
    c.arrow((1.0, 0), (1.0, H0), color="ink", width=0.5, both=True)
    c.label((1.0, H0 / 2), r"1.0\ \mathrm{m}", pos="right", size="footnotesize")
