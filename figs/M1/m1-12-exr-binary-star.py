"""M1, Chapter 12, fig:exr-binary-star. The double star of exr:binary-speeds.

Two stars on circles around their centre of mass C, seen from above, with the speeds 80 km/s and 120 km/s and the
period 4.00 d. The radii are a_i = v_i T / (2 pi): 4.40e6 km and 6.60e6 km, drawn to scale in units of 1e6 km. The
two stars are always on opposite sides of C, on one line through it. The program checks a1 / a2 = v1 / v2.
"""

import math

from phb.figlib import HALF, figure, style

T = 4.00 * 86400
V1, V2 = 80e3, 120e3
A1, A2 = V1 * T / (2 * math.pi) / 1e9, V2 * T / (2 * math.pi) / 1e9      # 1e6 km
assert abs(A1 / A2 - V1 / V2) < 1e-12 and abs(A1 - 4.40) < 0.01 and abs(A2 - 6.60) < 0.01
ANG = math.radians(35)

ALT = ("Two circles around a common centre C, a smaller one and a larger one. A large dot, star 1, sits on the small "
       "circle and a smaller dot, star 2, on the large circle, on the opposite side of C along one straight line. "
       "Arrows at the stars show their velocities, in opposite directions, the one of star 2 longer.")


@figure("m1-12-exr-binary-star", size=(HALF, 2.3), alt=ALT)
def binary_star(c):
    c.view(-8.2, 8.2, -7.2, 7.2)
    c.circle((0, 0), A1, color="muted", width=style.VECTOR)
    c.circle((0, 0), A2, color="muted", width=style.VECTOR)
    p1 = (A1 * math.cos(ANG + math.pi), A1 * math.sin(ANG + math.pi))
    p2 = (A2 * math.cos(ANG), A2 * math.sin(ANG))
    c.segment(p1, p2, color="ink", width=style.CONSTR, dash="dashed")
    c.point((0, 0), "C", pos="below right", r=2.0, hollow=True)
    k = 0.03
    c.arrow(p1, (p1[0] + k * V1 / 1e3 * math.sin(ANG), p1[1] - k * V1 / 1e3 * math.cos(ANG)), color="accent",
            width=style.CURVE, label=r"v_1", pos="right")
    c.arrow(p2, (p2[0] - k * V2 / 1e3 * math.sin(ANG), p2[1] + k * V2 / 1e3 * math.cos(ANG)), color="accent",
            width=style.CURVE, label=r"v_2", pos="left")
    c.point(p1, "1", pos="above left", r=4.0)
    c.point(p2, "2", pos="below right", r=3.0)
    c.label((A1 * math.cos(ANG + math.pi) / 2, A1 * math.sin(ANG + math.pi) / 2), "a_1", pos="above left")
    c.label((A2 * math.cos(ANG) / 2, A2 * math.sin(ANG) / 2), "a_2", pos="above left")
