"""M1, Chapter 2, fig:exr-curvature-top (Problem exr:curvature-top).

A path in vacuum at 20 m/s and 60 degrees, with the circle that fits it best at the top. At the top the velocity is
horizontal, v0 cos(theta) = 10 m/s, and all of g is across the path, so rho = (v0 cos(theta))^2 / g = 10.19 m. The
centre of the circle is 15.29 - 10.19 = 5.10 m above the ground. Drawn to scale.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ground, vacuum_path  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

V0, TH = 20.0, 60.0
path, TF = vacuum_path(V0, TH)
VX = V0 * math.cos(math.radians(TH))
XTOP = VX * V0 * math.sin(math.radians(TH)) / G
YTOP = (V0 * math.sin(math.radians(TH))) ** 2 / (2 * G)
RHO = VX ** 2 / G
assert abs(RHO - 10.19) < 0.01 and abs(YTOP - 15.29) < 0.01

ALT = ("A tall parabolic path. At its top a dashed circle fits the path, with its centre below the top. A radius "
       "of the circle is marked rho. At the top the velocity points to the right and g points down, toward the "
       "centre.")


@figure("m1-02-exr-curvature-top", size=(HALF + 0.3, 2.6), alt=ALT)
def curvature_top(c):
    ground(c, -2, 38, step=1.4)
    c.curve(path, color="ink", width=0.9)
    c.circle((XTOP, YTOP - RHO), RHO, color="accent", dash="dashed", width=0.7)
    c.point((XTOP, YTOP - RHO), None, r=1.4)
    ex, ey = math.cos(math.radians(-35)), math.sin(math.radians(-35))
    c.segment((XTOP, YTOP - RHO), (XTOP + RHO * ex, YTOP - RHO + RHO * ey), color="accent", width=0.6)
    c.label((XTOP + 0.5 * RHO * ex, YTOP - RHO + 0.5 * RHO * ey), r"\rho", pos="above right", color="accent")
    c.vector((XTOP, YTOP), (5.0, 0.0), color="ink", label=r"\mathbf{v}", pos="above")
    c.vector((XTOP, YTOP), (0.0, -3.5), color="ink", label=r"\mathbf{g}", pos="left")
    c.vector((0, 0), (0.25 * VX, 0.25 * V0 * math.sin(math.radians(TH))), color="ink", label=r"\mathbf{v}_0",
             pos="left")
