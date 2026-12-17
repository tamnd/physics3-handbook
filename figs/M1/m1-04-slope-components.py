"""M1, Chapter 4, fig:slope-components. The weight on a slope split into a part along the slope and a part across it.

The weight F_g of a block on a slope at theta = 30 degrees is the sum of F_g sin theta down the slope and F_g cos theta
into the slope. The angle between F_g and the line across the slope is theta, because the two lines are turned by the
same angle as the slope and the floor (similar triangles).
"""

import math

from _m1_04 import WEIGHT, add, body_dot, mul, polar, rot, wedge

from phb.figlib import WIDE, figure, style

TH = 30.0
S = 2.2

ALT = ("A slope that rises at theta. From a point on the slope the weight F sub g points straight down. Dashed lines "
       "split it into two arrows: F sub g sine theta down the slope and F sub g cosine theta into the slope, at a "
       "right angle to each other. The angle between the weight and the line across the slope is marked theta.")


@figure("m1-04-slope-components", size=(WIDE, 2.4), alt=ALT)
def components(c):
    wedge(c, (-3.4, -2.0), 6.4, TH)
    c.arc((-3.4, -2.0), 1.0, 0, TH, color="ink", width=style.CTRL)
    c.label(add((-3.4, -2.0), polar(1.0, TH / 2)), "\\theta", pos="right", size="footnotesize")
    u = polar(1, TH)
    n = rot(u, 90)
    o = add((-3.4, -2.0), mul(4.4, u), mul(0.9, n))
    cs, sn = math.cos(math.radians(TH)), math.sin(math.radians(TH))
    body_dot(c, o)
    g = add(o, (0, -S))
    along = add(o, mul(-S * sn, u))
    across = add(o, mul(-S * cs, n))
    c.arrow(o, g, color=WEIGHT, width=style.CURVE, label="\\mathbf{F}_g", pos="below")
    c.arrow(o, along, color=WEIGHT, width=style.VECTOR, dash="dashed", label="F_g\\sin\\theta", pos="left")
    c.arrow(o, across, color=WEIGHT, width=style.VECTOR, dash="dashed", label="F_g\\cos\\theta", pos="right")
    c.helper(along, g)
    c.helper(across, g)
    c.right_angle(o, along, across)
    c.angle(o, g, across, "\\theta", r=26)
