"""E3, Chapter 2, fig:rfr-window. Snell's window: an eye at the depth h = 2 units under water (n = 1.333) sees the
sky through a circle of radius h tan(theta_c) = 1.13 h (asserted). The rays from the sky are drawn for the surface
points 0, -1.2 and the edges; the edge rays arrive almost grazing. Beyond the edge, at x = 3.6, the eye sees the water
by total internal reflection.
"""

import math

import numpy as np

from _e3_02 import N_WATER, W, mark, ray, snell, water
from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 2.0
TC = math.degrees(math.asin(1 / N_WATER))
R = H * math.tan(math.radians(TC))
assert round(TC, 1) == 48.6 and round(R / H, 2) == 1.13
EYE = np.array([0.0, -H])
GRAZE = 85.0
EDGE = H * math.tan(math.radians(snell(GRAZE, 1.0, N_WATER)))
XR = 3.6
TR = math.degrees(math.atan2(XR, H))
assert TR > TC


def sky_ray(c, x, length=1.9):
    tw = math.degrees(math.atan2(abs(x), H))
    ta = 0.0 if x == 0 else snell(tw, N_WATER, 1.0)
    s = math.copysign(1.0, x) if x else 0.0
    q = np.array([x, 0.0])
    p = q + length * np.array([s * math.sin(math.radians(ta)), math.cos(math.radians(ta))])
    ray(c, p, q, width=style.VECTOR)
    ray(c, q, EYE, width=style.VECTOR)


ALT = ("A diver's eye under water at the depth h, below a flat surface. Rays from the sky come down through the air, "
       "bend at the surface towards the normal, and reach the eye. The steeper the ray in the air, the further out it "
       "meets the surface; the rays that arrive almost along the surface meet it at the edge of a circle of radius h "
       "tan theta c above the eye. In the water these edge rays make the angle theta c with the vertical through the "
       "eye. Further out, a ray from the water below is reflected by the surface to the eye.")


@figure("e3-02-window", size=(W(0.8), 2.4), alt=ALT)
def window(c):
    c.view(-3.9, 5.5, -2.55, 2.85)
    water(c, -3.8, 5.4, -2.45, 0.0)
    c.segment((-3.8, 0.0), (5.4, 0.0), color="ink", width=style.VECTOR)
    c.segment(EYE, (0.0, 0.0), color="muted", width=style.CONSTR, dash="dotted")
    for x in (-EDGE, -1.2, EDGE):
        sky_ray(c, x, length=1.9 if abs(x) < 2 else 2.4)
    sky_ray(c, 0.0, length=2.4)
    q = np.array([XR, 0.0])
    src = q + 1.8 * np.array([math.sin(math.radians(TR)), -math.cos(math.radians(TR))])
    ray(c, src, q, width=style.VECTOR, color="muted")
    ray(c, q, EYE, width=style.VECTOR, color="muted")
    mark(c, EYE, (0.0, 0.0), (EDGE, 0.0), r"\theta_\mathrm{c}", r=34)
    c.point(EYE, None)
    c.text(EYE, "eye", pos="below")
    ph.dimension(c, (0.0, 0.0), (R, 0.0), r"h\tan\theta_\mathrm{c}", offset=0.45)
    ph.dimension(c, (-3.3, -H), (-3.3, 0.0), "h", offset=0.0)
    c.text((5.4, 0.4), "air", pos="above left")
    c.text((5.4, -2.45), "water", pos="above left")
