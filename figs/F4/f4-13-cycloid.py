"""F4, Chapter 13, fig:var-cycloid. The cycloid as the track of a point on the rim of a rolling wheel.

The wheel of the race, R = 0.5172 m, rolls along the underside of the level line through the start (drawn as a
ceiling). When it has turned by phi, its centre is at (R phi, -R) and the point that started at the origin is at
x = R (phi - sin phi), y = R (1 - cos phi) below the line. Drawn to scale for one arch, phi from 0 to 2 pi, with the
wheel at phi = 0.8, pi/2, pi and 4.5: the rim points (0.043, 0.157), (0.295, 0.517), (1.625, 1.034) and
(2.833, 0.626) m. At phi = pi the point is lowest, 2R below the line.
"""

import math

import numpy as np
from _f4_13 import R, cycloid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TURNS = (0.8, math.pi / 2, math.pi, 4.5)
NAMES = ("0.8", "\\pi/2", "\\pi", "4.5")
SIDES = ("left", "below left", "below", "right")
RIM = [cycloid(p, R) for p in TURNS]
assert [(round(float(x), 3), round(float(y), 3)) for x, y in RIM] == [(0.043, 0.157), (0.295, 0.517),
                                                                     (1.625, 1.034), (2.833, 0.626)]

ALT = ("A level line with hatching above it, and below it one arch of a cycloid that starts at the line going "
       "straight down, reaches its lowest point at the depth 2 R and rises back to the line. Four thin circles of "
       "radius R touch the line from below, the wheel at four moments as it rolls to the right. On each, a radius "
       "runs from the centre to a dot on the rim that lies on the cycloid, labelled with the angle turned: 0.8, pi "
       "over 2, pi and 4.5.")


@figure("f4-13-cycloid", size=(FULL, 1.95), alt=ALT)
def cycl(c):
    top = 2 * math.pi * R
    ph.ceiling(c, -0.25, top + 0.25, 0.0)
    x, y = cycloid(np.linspace(0, 2 * math.pi, 300), R)
    c.path(np.stack([x, -y], axis=1), color="accent", width=style.CURVE)
    for p, name, side in zip(TURNS, NAMES, SIDES):
        m = np.array([R * p, -R])
        q = cycloid(p, R)
        q = np.array([float(q[0]), -float(q[1])])
        c.circle(m, R, color="muted", width=style.CONSTR)
        c.point(m, r=1.2, color="muted")
        c.path([m, q], color="ink", width=style.CTRL)
        c.point(q, r=2.2)
        c.label(q, f"\\phi = {name}", pos=side, gap=3, halo=True)
    c.label(np.array([math.pi * R, -1.5 * R]), "R", pos="right", gap=2, halo=True)
    c.path([(math.pi * R, -2 * R), (top + 0.35, -2 * R)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (top + 0.3, 0), (top + 0.3, -2 * R), "2R", offset=0.0)
