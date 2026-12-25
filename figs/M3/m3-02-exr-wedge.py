"""M3, Chapter 2, fig:lag-exr-wedge. A block m on the smooth slope of a wedge M of angle alpha = 30 degrees, with the
wedge on a smooth floor; the coordinates are the position X of the wedge from a fixed mark and the distance s of the
block down the slope from the top."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib import tint

AL = math.radians(30)
ALT = ("A wedge M stands on a floor, with its slope going down to the right at the angle alpha. A block m sits on "
       "the slope. The distance s of the block is marked along the slope from the top. The position X of the "
       "wedge is marked along the floor from a fixed mark to the left.")


@figure("m3-02-exr-wedge", size=(0.6 * FULL, 2.0), alt=ALT)
def wedge(c):
    c.view(-0.95, 2.75, -0.45, 1.6)
    ph.ground(c, -0.9, 2.7, 0.0)
    x0 = 0.0
    base = 2.2
    top = np.array([x0, base * math.tan(AL)])
    pts = [np.array([x0, 0.0]), np.array([x0 + base, 0.0]), top]
    c.polygon(pts, fill=tint("muted", 0.88), color=None)
    c.polygon(pts, color="ink", width=ph.PART)
    c.label((x0 + 0.45, 0.32), "M", pos="center")
    c.angle(pts[1], top, pts[0], r"\alpha", r=18)
    u = np.array([math.cos(AL), -math.sin(AL)])
    n = np.array([math.sin(AL), math.cos(AL)])
    s0 = 1.05
    blk = ph.block(c, top + s0 * u + 0.15 * n, 0.4, 0.3, angle=-30, label="m")
    ph.dimension(c, top, top + (s0 - 0.2) * u, "s", offset=0.55)
    c.segment((-0.7, 0.0), (-0.7, -0.35), color="ink", width=style.CTRL)
    ph.dimension(c, (-0.7, -0.28), (x0, -0.28), "X", offset=0.0)
