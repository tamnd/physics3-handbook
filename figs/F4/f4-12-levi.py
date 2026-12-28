"""F4, Chapter 12, fig:tns-levi. (a) The Levi-Civita symbol as a circle of the indices: 1 at the top, 2 at the lower
right, 3 at the lower left, with arrows from 1 to 2 to 3 and back to 1 (clockwise). Reading with the arrows gives
+1, against them -1. (b) The Earth seen from the side, its axis upright with Omega, the equator dashed, a point r at
the latitude 21.0 degrees on the right-hand rim, and its velocity Omega x r, east, into the page (a circled cross),
434 m/s (asserted in _f4_12).
"""

import math

import numpy as np

from _f4_12 import LAT, VEAST

from phb.figlib import FULL, figure, style

assert round(VEAST) == 434 and LAT == 21.0

ALT = ("(a) The digits 1, 2 and 3 placed round a circle, 1 at the top, 2 at the lower right and 3 at the lower left, "
       "with arrows on the circle going from 1 to 2 to 3 and back to 1. Below, the even orders 123, 231 and 312 give "
       "plus one and the odd orders 132, 213 and 321 give minus one. (b) The Earth as a circle with its axis upright "
       "and an arrow Omega along it, the equator as a dashed line, and a point on the right-hand rim at the latitude "
       "21 degrees, joined to the centre by the arrow r. At the point a circled cross shows the velocity v pointing "
       "into the page, east, 434 metres per second.")


@figure("f4-12-levi", size=(FULL, 2.1), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def levi(a, b):
    r = 0.62
    ang = {1: 90, 2: -30, 3: 210}
    a.circle((0, 0), r, color="light", width=style.CONSTR)
    for i, j in ((1, 2), (2, 3), (3, 1)):
        a0, a1 = ang[i] - 17, ang[j] + 17
        if a1 > a0:
            a1 -= 360
        t = np.radians(np.linspace(a0, a1, 40))
        a.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color="accent", width=style.VECTOR, arrow="->")
    for k, deg in ang.items():
        t = math.radians(deg)
        a.label((r * math.cos(t), r * math.sin(t)), str(k), pos="center")
    a.label((0, -1.0), "\\varepsilon_{123} = \\varepsilon_{231} = \\varepsilon_{312} = +1", pos="center")
    a.label((0, -1.3), "\\varepsilon_{132} = \\varepsilon_{213} = \\varepsilon_{321} = -1", pos="center")
    a.caption = "the order of the indices"

    R = 1.0
    b.circle((0, 0), R, color="ink", width=style.VECTOR)
    b.path([(-R, 0), (R, 0)], color="muted", width=style.CTRL, dash="dashed")
    b.path([(0, -R - 0.15), (0, R + 0.1)], color="muted", width=style.CTRL)
    b.arrow((0, R + 0.1), (0, R + 0.5), color="ink", width=style.VECTOR)
    b.label((0, R + 0.5), "\\boldsymbol{\\Omega}", pos="right", gap=3)
    t = math.radians(LAT)
    p = np.array([R * math.cos(t), R * math.sin(t)])
    b.arrow((0, 0), p, color="ink", width=style.VECTOR)
    b.label(0.55 * p, "\\mathbf{r}", pos="above left", gap=2)
    b.arc((0, 0), 0.38, 0, LAT, color="ink", width=style.CTRL)
    b.label((0.38 * math.cos(t / 2), 0.38 * math.sin(t / 2)), "21.0^\\circ", pos="right", size="small", gap=2)
    rr = 0.09
    b.circle(p, rr, color="accent", width=style.VECTOR)
    d = rr / math.sqrt(2)
    b.path([p + (-d, -d), p + (d, d)], color="accent", width=style.VECTOR)
    b.path([p + (-d, d), p + (d, -d)], color="accent", width=style.VECTOR)
    b.label(p + (rr, 0), "\\mathbf{v}", pos="right", gap=3)
    b.label(p + (rr, -0.22), "434\\,\\mathrm{m/s}", pos="right", size="small", gap=3)
    b.caption = "the turning Earth"
