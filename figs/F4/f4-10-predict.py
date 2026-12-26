"""F4, Chapter 10, fig:bsl-predict. The drum head of the prediction, from above, with the two places of the strike.

A disc of radius 1 (the head, a light tint) with its rim thick, the centre C and the point H at r = a/2 on the line
phi = 0 as dots. A stick (two lines and a round end) comes in from the upper right toward H, drawn grey and thin so it
does not hide the points. A dimension line under the disc gives the radius a, and a short one gives a/2 to H.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A drum head seen from above as a circle with a thick rim. A dot C marks its centre and a dot H sits halfway "
       "from the centre to the rim. A drumstick comes in from the upper right toward H. Measures under the circle "
       "give the radius a and the distance a/2 from C to H.")


@figure("f4-10-predict", size=(WIDE, 2.0), alt=ALT)
def predict(c):
    c.circle((0, 0), 1.0, color=None, fill=tint("ink", 0.92), layer=1)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE)
    c.point((0, 0), color="ink", r=2.0)
    c.point((0.5, 0), color="accent", r=2.0)
    c.label((0, 0), "\\mathrm{C}", pos="above left", gap=2.5)
    c.label((0.5, 0), "\\mathrm{H}", pos="above left", gap=2.5)
    tip = (0.62, 0.14)
    end = (1.75, 1.0)
    d = (end[0] - tip[0], end[1] - tip[1])
    ln = math.hypot(*d)
    nx, ny = -d[1] / ln * 0.025, d[0] / ln * 0.025
    c.path([(tip[0] + nx, tip[1] + ny), (end[0] + nx * 1.6, end[1] + ny * 1.6)], color="muted", width=style.CTRL)
    c.path([(tip[0] - nx, tip[1] - ny), (end[0] - nx * 1.6, end[1] - ny * 1.6)], color="muted", width=style.CTRL)
    c.circle(tip, 0.06, color="muted", width=style.CTRL)
    c.text((1.8, 1.02), "stick", pos="right", size="small")
    ph.dimension(c, (0, -1.25), (1.0, -1.25), "a")
    ph.dimension(c, (0, -0.25), (0.5, -0.25), "a/2")
