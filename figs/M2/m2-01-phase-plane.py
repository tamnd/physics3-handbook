"""M2, Chapter 1, fig:sho-phase-plane. The phase plane of the block of ex:sho-pull-push.

omega0 = 6.32 rad/s. Each ellipse x^2/A^2 + v^2/(omega0 A)^2 = 1 is one motion; drawn for A = 1.5, 3.0, 4.36 (thick,
the example) and 5.5 cm, with the velocity in m/s. The state moves clockwise: where v > 0, x grows. The dot is the
start (3.0 cm, 0.20 m/s), which lies on the thick ellipse (assert).
"""

import math

from _m2_01 import X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = math.sqrt(20.0 / 0.50)
A_EX = math.hypot(3.0, 20.0 / W0)
assert abs((3.0 / A_EX) ** 2 + (0.20 / (W0 * A_EX / 100)) ** 2 - 1) < 1e-12
AS = [1.5, 3.0, A_EX, 5.5]

ALT = ("A graph of the velocity in metres per second against the position in centimetres, with the origin in the "
       "middle. Four ellipses round the origin, one inside the other; the third is drawn thick. Arrows on the "
       "ellipses point clockwise. A dot at 3 centimetres and 0.2 metres per second lies on the thick ellipse.")


@figure("m2-01-phase-plane", size=(FULL, 2.8), alt=ALT)
def plane(c):
    f = ph.Frame(c, (-6.5, 6.5), (-0.42, 0.42), box=(0, 0, 5.4, 3.4))
    f.axes("x", "\\dot{x}", "cm", "m/s", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[-0.4, -0.2, 0, 0.2, 0.4],
           xat=0, yat=0)
    for a in AS:
        thick = abs(a - A_EX) < 1e-9
        th = [2 * math.pi * k / 240 for k in range(241)]
        xs = [a * math.cos(t) for t in th]
        vs = [-W0 * a / 100 * math.sin(t) for t in th]
        f.curve((xs, vs), color=X if thick else "muted", width=style.CURVE if thick else style.VECTOR)
        for t0 in (0.55 * math.pi, 1.55 * math.pi):
            p = f(a * math.cos(t0), -W0 * a / 100 * math.sin(t0))
            q = f(a * math.cos(t0 + 0.06), -W0 * a / 100 * math.sin(t0 + 0.06))
            c.path([p, q], color=X if thick else "muted", width=style.VECTOR, arrow="->")
    f.point(3.0, 0.20, r=2.2)
