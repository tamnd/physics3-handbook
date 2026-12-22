"""F4, Chapter 3, fig:ftr-exr-sinc-path. The indented path of exr:ftr-sinc-integral.

In the plane of z, drawn with r = 0.5 and R = 3: the real axis from -R to -r, the small half circle C_r of radius r
above 0 from -r to r (clockwise), the real axis from r to R, and the large half circle C_R from R back to -R
(counterclockwise), all in ink with arrows. The point 0 (hollow dot) lies outside the region the path encloses: the
path winds round it 0 times (asserted).
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts

from phb.figlib import WIDE, figure, style

r, R = 0.5, 3.0
LEFT = np.linspace(-R, -r, 120) + 0j
SMALL = circle_pts(0, r, math.pi, 0.0, 80)
RIGHT = np.linspace(r, R, 120) + 0j
BIG = circle_pts(0, R, 0.0, math.pi, 300)
LOOP = np.concatenate([LEFT, SMALL[1:], RIGHT[1:], BIG[1:]])
assert round(float(np.sum(np.diff(np.unwrap(np.angle(LOOP))))) / (2 * math.pi), 9) == 0.0

ALT = ("A complex plane with a closed path: along the real axis from minus R to minus r, over a small half circle "
       "above the origin, along the axis from r to R, and back over a large half circle above the axis. Arrows show "
       "the direction. A hollow dot at the origin lies under the small half circle, outside the path.")


@figure("f4-03-exr-sinc-path", size=(WIDE, 1.9), alt=ALT)
def exr_sinc_path(c):
    c.view(-3.8, 4.0, -0.6, 3.45)
    zaxes(c, -3.6, 3.6, -0.4, 3.3, xticks=[], yticks=[])
    for seg in (LEFT, SMALL, RIGHT, BIG):
        c.path(xy(seg), color="ink", width=style.CURVE)
    along(c, xy(LEFT), 0.5, width=style.CURVE)
    along(c, xy(RIGHT), 0.5, width=style.CURVE)
    along(c, xy(SMALL), 0.5, width=style.CURVE)
    along(c, xy(BIG), 0.3, width=style.CURVE)
    c.point((0.0, 0.0), r=2.0, hollow=True)
    c.label((-R, 0.0), "-R", pos="below", gap=2)
    c.label((R, 0.0), "R", pos="below", gap=2)
    c.label((-r, 0.0), "-r", pos="below left", gap=1)
    c.label((r, 0.0), "r", pos="below right", gap=1)
    c.label((r * math.cos(0.8), r * math.sin(0.8)), "C_r", pos="above right", gap=2)
    c.label((R * math.cos(1.0), R * math.sin(1.0)), "C_R", pos="above right", gap=2)
