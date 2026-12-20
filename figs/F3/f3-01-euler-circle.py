"""F3, Chapter 1, fig:vec-euler-circle. Euler's formula e^{i phi} = cos phi + i sin phi on the unit circle.

The point e^{i phi} is drawn at phi = 50 degrees; cos phi = 0.643 is its shadow on the real axis and sin phi = 0.766
its height. The points 1, i, -1 and -i are at phi = 0, pi/2, pi and 3 pi/2 (asserted).
"""

import cmath
import math

from phb.figlib import figure, style

PHI = math.radians(50)
P = (math.cos(PHI), math.sin(PHI))
QUARTERS = ((1, 0, "1", "above right"), (0, 1, "i", "above left"), (-1, 0, "-1", "above left"),
            (0, -1, "-i", "below left"))
for k, (x, y, _, _) in enumerate(QUARTERS):
    assert abs(cmath.exp(1j * k * math.pi / 2) - complex(x, y)) < 1e-12

ALT = ("The unit circle about the origin of the complex plane, with the real axis Re and the imaginary axis Im. An "
       "arrow from the origin to a point on the circle at the angle phi, labelled e to the i phi. A dashed line drops "
       "from the point to the real axis: the part of the real axis from the origin to its foot is cos phi, and the "
       "dashed line is sin phi. Dots on the circle mark 1 on the right, i at the top, minus 1 on the left and minus i "
       "at the bottom.")


@figure("f3-01-euler-circle", size=(3.4, 2.9), alt=ALT)
def euler(c):
    c.path([(-1.45, 0), (1.55, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -1.35), (0, 1.45)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.55, 0), "\\operatorname{Re}", pos="right")
    c.label((0, 1.45), "\\operatorname{Im}", pos="right")
    c.circle((0, 0), 1.0, color="muted", width=style.VECTOR)
    for x, y, name, pos in QUARTERS:
        c.point((x, y), name, pos=pos, r=1.9)
    c.segment((0, 0), (P[0], 0), color="ink", width=style.CURVE)
    c.label((P[0] / 2, 0), "\\cos\\varphi", pos="below", gap=3)
    c.segment(P, (P[0], 0), color="ink", width=style.CTRL, dash="dashed")
    c.label((P[0], P[1] / 2), "\\sin\\varphi", pos="right")
    c.arrow((0, 0), P, color="accent", width=style.CURVE)
    c.point(P, "e^{i\\varphi}", pos="above right", color="accent", lcolor="accent", r=2.2)
    c.angle((0, 0), (1, 0), P, label="\\varphi", r=18)
    c.right_angle((P[0], 0), (0, 0), P, s=5)
