"""F3, Chapter 9, fig:crv-exr-spiral. The spiral path r = b phi of the robot of exr:crv-spiral.

The path r = b phi for phi from 0 to 4 pi, with b = 0.050 m per radian, in metres; it ends at r = 4 pi b = 0.628 m
(asserted) on the positive x axis, where the robot is a dot with r-hat (accent) and phi-hat (ink) of length 0.18 m.
The start at the origin is a small hollow dot.
"""

import math

import numpy as np
from _f3_09 import phat, rhat

from phb.figlib import HALF, figure, style

b = 0.050
PH = 4 * math.pi
assert round(b * PH, 3) == 0.628
U = 0.18

ALT = ("A spiral that starts at the centre and winds outward counterclockwise for two turns, its loops evenly "
       "spaced. At the end of the second turn, on the right, a dot marks the robot, with two arrows: r hat "
       "pointing away from the centre and phi hat pointing up, along the direction of its turning.")


@figure("f3-09-exr-spiral", size=(HALF, 2.2), alt=ALT)
def exr_spiral(c):
    c.view(-0.55, 0.95, -0.62, 0.55)
    t = np.linspace(0, PH, 400)
    pts = np.stack([b * t * np.cos(t), b * t * np.sin(t)], 1)
    c.path(pts, color="ink", width=style.VECTOR)
    c.point((0, 0), r=1.6, hollow=True)
    p = np.array([b * PH, 0.0])
    c.arrow(p, p + U * rhat(0.0), color="accent", width=style.CURVE)
    c.arrow(p, p + U * phat(0.0), color="ink", width=style.CURVE)
    c.point(p, r=2.0)
    c.label(p + U * rhat(0.0), "\\hat{\\mathbf{r}}", pos="below", color="accent", gap=2)
    c.label(p + U * phat(0.0), "\\hat{\\boldsymbol{\\varphi}}", pos="right", gap=2)
