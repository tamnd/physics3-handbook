"""M1, Chapter 12, fig:circular. The free-body diagram of a body on a circular orbit.

A body of mass m on a circle of radius r0 about the fixed centre (G M). The only force is gravity, of size
G M m / r0^2, toward the centre; the velocity v_c is along the tangent. The force supplies the centripetal
acceleration v_c^2 / r0, which gives v_c = sqrt(G M / r0) and the period T = 2 pi r0 / v_c. The program checks
that the drawn force and velocity are at right angles.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style

TH = math.radians(50)
P = np.array([math.cos(TH), math.sin(TH)])
T_HAT = np.array([-math.sin(TH), math.cos(TH)])
assert abs(P @ T_HAT) < 1e-12

ALT = ("A circle around a central dot. A body on the circle has an arrow F pointing to the centre and an arrow v_c "
       "along the circle. The radius r0 is marked from the centre to the body.")


@figure("m1-12-circular", size=(HALF, 2.3), alt=ALT)
def circular(c):
    c.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    c.point((0, 0), r=2.8)
    c.label((0, 0), "GM", pos="below", size="footnotesize")
    c.segment((0, 0), P, color="muted", width=style.CONSTR, dash="dashed")
    c.label(0.45 * P, "r_0", pos="above left", size="footnotesize")
    nf = 0.07 * np.array([P[1], -P[0]])
    c.arrow(P + nf, P + nf - 0.45 * P, width=style.CURVE, label=r"\mathbf{F}", pos="below right")
    c.arrow(P, P + 0.6 * T_HAT, color="accent", width=style.CURVE, label=r"\mathbf{v}_c", pos="left")
    c.point(P, r=2.6)
    c.label(P, "m", pos="above right", gap=3)
