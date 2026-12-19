"""M1, Chapter 4, fig:car-on-hill. A car parked on a hill, held by static friction.

The hill rises at 12 degrees. The forces on the car: the weight from its centre of mass, the normal force and the
static friction from the road at the tyres. Panel (a) draws the weight and the normal force on the car; the friction,
at the road, is hidden by the wheels there, so panel (b) gives all three forces in the free-body diagram. Static friction
points up the hill and has the size F_g sin theta = 0.21 F_g. The car stays while tan theta <= mu_s.
"""

import math

from _m1_04 import FRICTION, NORMAL, WEIGHT, add, body_dot, car, force, ground, mul, polar, rot, slope_line

from phb.figlib import WIDE, figure, style

TH = 12.0
S = 2.0
assert abs(math.sin(math.radians(TH)) - 0.208) < 1e-3

ALT = ("A car parked on a road that rises at 12 degrees to the right. In the drawing, two arrows act on the car: "
       "the weight straight down from its middle and the normal force out of the road. A free-body diagram beside it "
       "adds the static friction up the road.")


@figure("m1-04-car-on-hill", size=(WIDE, 2.0), panels=2, ratios=(1.5, 0.8), alt=ALT)
def car_hill(a, b):
    ground(a, -3.4, -2.6, 0)
    slope_line(a, (-2.6, 0), 5.6, TH)
    a.arc((-2.6, 0), 1.0, 0, TH, color="ink", width=style.CTRL)
    a.helper((-2.6, 0), (-1.2, 0))
    a.label(add((-2.6, 0), polar(1.0, TH / 2)), "\\theta", pos="right", size="footnotesize")
    u = polar(1, TH)
    n = rot(u, 90)
    p = add((-2.6, 0), mul(3.0, u))
    cm = car(a, p, TH, length=1.8, color="ink")
    cs, sn = math.cos(math.radians(TH)), math.sin(math.radians(TH))
    force(a, cm, (0, -S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(a, add(p, mul(-0.15, u)), mul(S * cs, n), "\\mathbf{F}_N", color=NORMAL, pos="left")

    o = (0, 0)
    body_dot(b, o)
    force(b, o, (0, -S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, o, mul(S * cs, n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(b, o, mul(S * sn, u), "\\mathbf{F}_{f,s}", color=FRICTION, pos="right")
    q = (-1.4, -1.2)
    b.arrow(q, add(q, mul(0.6, u)), color="muted", width=style.CTRL, label="x", pos="right")
    b.arrow(q, add(q, mul(0.6, n)), color="muted", width=style.CTRL, label="y", pos="left")
