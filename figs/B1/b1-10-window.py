"""B1, Chapter 10, fig:col-window, Section 3 (light trapped in the water), ex:col-critical. A swimmer's eye 2 units
under a flat surface (n = 1.333). The cone of half angle 48.6 degrees (_b1_10.critical) meets the surface at
x = +-2.27. A ray from the horizon grazes the surface from the left and bends down at the edge of the cone; a ray
from overhead comes straight down. A ray from a point of the bottom at (7, -2.6) meets the surface at 56.7 degrees
from the normal, beyond the critical angle, and is reflected down to the eye."""

import math

from phb.figlib import figure

from _b1_10 import critical

ALT = ("A side view of water under a horizontal surface, with air above. An eye sits under the water near the "
       "bottom. Two lines from the eye up to the surface make a cone, with the angle between the left line and a "
       "dashed vertical line labelled 48.6°, and the full cone labelled 97.2°. A ray comes in from the far left "
       "along the surface, labelled from the horizon, and bends down along the left edge of the cone to the eye. A "
       "ray from straight above comes down to the eye. On the right, a ray from a point on the bottom goes up to "
       "the surface outside the cone and is reflected back down to the eye.")

TC = critical(1.333)
assert round(TC, 1) == 48.6
EYE = (0.0, -2.0)
XC = 2.0 * math.tan(math.radians(TC))
SRC = (7.0, -2.6)
XR = SRC[0] - SRC[0] * 2.6 / 4.6
assert math.degrees(math.atan(XR / 2.0)) > TC + 5


@figure("b1-10-window", size=(5.2, 2.4), alt=ALT)
def window(c):
    c.region([(-5, 0), (8, 0), (8, -2.6), (-5, -2.6)], color="accent", k=0.85)
    c.segment((-5, 0), (8, 0), color="ink", width=1.0)
    c.segment((-5, -2.6), (8, -2.6), color="muted", width=1.6)
    c.text((7.9, 0.1), "air", pos="above left")
    c.text((-4.9, -0.1), "water", pos="below right")
    c.segment(EYE, (0, 1.6), color="muted", width=0.6, dash="dashed")
    c.segment(EYE, (XC, 0), color="ink", width=0.8)
    c.arrow((-4.6, 0.06), (-XC, 0.0), color="accent", width=1.1)
    c.text((-4.6, 0.06), "from the horizon", pos="above right")
    c.arrow((-XC, 0.0), EYE, color="accent", width=1.1)
    c.arrow((0, 1.6), (0, 0), color="accent", width=1.1)
    c.angle(EYE, (0, 1.6), (-XC, 0), label=r"48.6^\circ", r=26)
    c.label((0, 0.6), r"97.2^\circ\ \text{cone}", pos="right")
    c.arrow(SRC, (XR, 0), color="accent", width=0.9)
    c.arrow((XR, 0), EYE, color="accent", width=0.9)
    c.text((7.45, -2.6), "bottom", pos="above")
    c.point(EYE, r=2.4)
    c.text(EYE, "eye", pos="below left")
    c.view(-5.1, 8.1, -2.9, 1.9)
