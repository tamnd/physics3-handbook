"""M1, Chapter 2, fig:projectile-components.

A projectile at 12 m/s and 55 degrees, marked every 0.2 s, and its two shadows. The shadow on the x axis moves at the
constant speed v0 cos(theta): the marks are equally spaced. The shadow on the y axis moves as a ball thrown straight up
at v0 sin(theta): the marks close up toward the top and open out again.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ground, vacuum_path  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402

V0, TH, DT = 12.0, 55.0, 0.2
VX, VY = V0 * math.cos(math.radians(TH)), V0 * math.sin(math.radians(TH))
path, TF = vacuum_path(V0, TH)

ALT = ("A parabolic path with dots at equal time steps. Dashed lines carry each dot down to the x axis, where the "
       "dots are equally spaced. The dots on the y axis mark the heights; they are close together near the top and "
       "far apart near the ground.")


@figure("m1-02-projectile-components", size=(WIDE, 2.5), alt=ALT)
def components(c):
    off = -1.6
    c.curve(path, color="ink", width=0.7)
    c.arrow((off, 0), (VX * TF + 1.0, 0), color="ink", width=0.5)
    c.arrow((off, 0), (off, 6.6), color="ink", width=0.5)
    c.label((VX * TF + 1.0, 0), r"x", pos="below")
    c.label((off, 6.6), r"y", pos="left")
    n = int(TF / DT)
    for k in range(n + 1):
        t = k * DT
        x, y = VX * t, VY * t - 0.5 * G * t * t
        c.helper((x, y), (x, 0))
        c.point((x, y), None, color="accent", r=1.8)
        c.point((x, 0), None, color="ink", r=1.4)
        c.point((off, y), None, color="ink", r=1.4)
    c.vector((0, 0), (0.25 * VX, 0.25 * VY), color="accent", label=r"\mathbf{v}_0", pos="left")
