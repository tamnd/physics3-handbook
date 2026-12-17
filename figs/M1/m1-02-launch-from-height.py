"""M1, Chapter 2, fig:launch-from-height.

A ball rolls off a table 0.90 m high at 1.6 m/s. It lands after sqrt(2h/g) = 0.428 s, 0.685 m from the table, with
the velocity (1.6, -4.20) m/s: 4.50 m/s at 69.2 degrees below the horizontal. Drawn to scale; the velocity arrows at
0.08 m for each m/s.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ground, table, vacuum_path  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

H, U = 0.90, 1.6
path, TF = vacuum_path(U, 0.0, H)
VY = G * TF
assert abs(TF - 0.4284) < 1e-4 and abs(U * TF - 0.6854) < 1e-4
assert abs(math.hypot(U, VY) - 4.496) < 1e-3 and abs(math.degrees(math.atan2(VY, U)) - 69.16) < 0.01
S = 0.08

ALT = ("A ball leaves the edge of a table 0.90 m high, moving horizontally, and follows half a parabola to the floor "
       "0.685 m from the table. At the floor its velocity arrow points steeply down, at 69 degrees below the "
       "horizontal, with dashed horizontal and vertical parts.")


@figure("m1-02-launch-from-height", size=(HALF + 0.4, 2.4), alt=ALT)
def launch(c):
    ground(c, -0.5, 1.05, step=0.05)
    table(c, -0.45, 0.0, H)
    c.curve(path, color="accent")
    c.vector((0, H), (S * U, 0), color="ink", width=0.9, label=r"\mathbf{v}_0", pos="above")
    land = path[-1]
    c.helper((land[0], land[1]), (land[0] + S * U, land[1]))
    c.helper((land[0] + S * U, land[1]), (land[0] + S * U, land[1] - S * VY))
    c.arrow(land, (land[0] + S * U, land[1] - S * VY), color="ink", width=0.9, label=r"\mathbf{v}", pos="right")
    c.angle(land, (land[0] + S * U, land[1] - S * VY), (land[0] + 1, land[1]), r"69^\circ", r=16)
    c.arrow((0.0, 0.04 - 0.40), (land[0], 0.04 - 0.40), color="ink", width=0.5, both=True)
    c.label((land[0] / 2, -0.36), r"0.685\ \mathrm{m}", pos="below")
    c.arrow((-0.52, 0), (-0.52, H), color="ink", width=0.5, both=True)
    c.label((-0.52, H / 2), r"0.90\ \mathrm{m}", pos="left")
