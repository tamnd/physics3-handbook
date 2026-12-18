"""M1, Chapter 4, exr:flat-curve. A flat curve of radius 50 m, seen from above, for the exercise on the top
speed on a dry and on a wet road (mu_s = 0.70 and 0.50). The figure gives the data only, not the answer."""

import math

from _m1_04 import BODY, add, mul, polar

from phb.figlib import WIDE, figure, style, tint

R = 50.0
assert abs(math.sqrt(0.70 * 9.81 * R) - 18.53) < 0.01

ALT = ("A view from above of a flat road that turns through a quarter of a circle around a centre point O. A dashed "
       "line from O to the middle of the road marks the radius, 50 metres. A car drives on the curve. A note gives "
       "the coefficient of static friction: 0.70 on a dry road and 0.50 on a wet road.")


@figure("m1-04-exr-flat-curve", size=(WIDE, 2.2), alt=ALT)
def exr_flat(c):
    Rd, w = 2.4, 0.45
    outer = [polar(Rd + w, t) for t in range(0, 91, 2)]
    inner = [polar(Rd - w, t) for t in range(90, -1, -2)]
    c.polygon(outer + inner, fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    c.path([polar(Rd, t) for t in range(0, 91, 2)], color="muted", width=style.CTRL, dash="dashed")
    c.point((0, 0), "O", pos="below left")
    c.segment((0, 0), polar(Rd, 20), color="muted", width=style.CTRL)
    c.label(polar(Rd * 0.5, 20), "r = 50\\,\\mathrm{m}", pos="below right", size="footnotesize")
    th = 55
    p = polar(Rd, th)
    u = polar(1, th + 90)
    car = [add(p, mul(0.32, u), polar(0.16, th)), add(p, mul(0.32, u), polar(-0.16, th)),
           add(p, mul(-0.32, u), polar(-0.16, th)), add(p, mul(-0.32, u), polar(0.16, th))]
    c.polygon(car, fill=BODY, color="ink", width=style.VECTOR)
    c.arrow(add(p, mul(0.4, u)), add(p, mul(1.1, u)), color="ink", width=style.CURVE, label="\\mathbf{v}",
            pos="above")
    c.text((3.6, 2.2), "dry road", pos="right", size="footnotesize")
    c.label((5.2, 2.2), "\\mu_s = 0.70", pos="right", size="footnotesize")
    c.text((3.6, 1.7), "wet road", pos="right", size="footnotesize")
    c.label((5.2, 1.7), "\\mu_s = 0.50", pos="right", size="footnotesize")
