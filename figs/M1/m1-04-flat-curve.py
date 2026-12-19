"""M1, Chapter 4, fig:flat-curve. A car on a flat curve: the view from above, and the free-body diagram.

(a) A road that turns around the centre O with the radius r. The car moves along the road with the velocity v, and the
static friction of the road on the tyres points to O. (b) The free-body diagram in the vertical plane through O: the
weight down, the normal force up, and the friction toward the centre. The friction is drawn at mv^2/r for a car at
three quarters of its top speed, (3/4)^2 mu_s m g with mu_s = 0.8, so 0.45 of the weight.
"""

import math

from _m1_04 import BODY, FRICTION, NORMAL, WEIGHT, add, body_dot, force, mul, polar

from phb.figlib import FULL, figure, style, tint

MU = 0.8
RATIO = 0.75 ** 2 * MU
assert abs(RATIO - 0.45) < 1e-12

ALT = ("Left: a view from above of a road that curves around a centre point O, with the radius r. A car on the road "
       "has its velocity along the road, and the friction on it points to O. Right: the free-body diagram of the car "
       "seen from behind: the weight down, the normal force up, and the friction toward the centre, to the left.")


@figure("m1-04-flat-curve", size=(FULL, 2.3), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def flat_curve(a, b):
    o = (0, 0)
    R, w = 2.6, 0.5
    outer = [polar(R + w, t) for t in range(10, 101, 2)]
    inner = [polar(R - w, t) for t in range(100, 9, -2)]
    a.polygon(outer + inner, fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    a.path([polar(R, t) for t in range(10, 101, 2)], color="muted", width=style.CTRL, dash="dashed")
    a.point(o, "O", pos="below left")
    th = 55
    p = polar(R, th)
    u = polar(1, th + 90)
    car = [add(p, mul(0.35, u), polar(0.17, th)), add(p, mul(0.35, u), polar(-0.17, th)),
           add(p, mul(-0.35, u), polar(-0.17, th)), add(p, mul(-0.35, u), polar(0.17, th))]
    a.polygon(car, fill=BODY, color="ink", width=style.VECTOR)
    a.segment(o, polar(R - 0.45, th), color="muted", width=style.CTRL)
    a.label(polar(1.1, th), "r", pos="above left", size="footnotesize")
    force(a, add(p, mul(0.4, u)), mul(1.0, u), "\\mathbf{v}", color="ink", pos="above")
    force(a, p, polar(-1.0, th), "\\mathbf{F}_{f,s}", color=FRICTION, pos="below right")

    W = 1.8
    q = (0, 0)
    body_dot(b, q)
    force(b, q, (0, -W), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, q, (0, W), "\\mathbf{F}_N", color=NORMAL, pos="right")
    force(b, q, (-RATIO * W * 1.6, 0), "\\mathbf{F}_{f,s}", color=FRICTION, pos="above")
    b.arrow((-0.2, -2.3), (-1.6, -2.3), color="muted", width=style.CTRL)
    b.text((-0.9, -2.3), "to the centre", pos="below", size="footnotesize", color="muted")
