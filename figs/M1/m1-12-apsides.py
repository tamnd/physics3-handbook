"""M1, Chapter 12, fig:apsides. At the two ends of the major axis the velocity is at right angles to the radius.

An orbit with e = 0.4 (a = 1, G M = 1): at the periapsis the speed is v_p = sqrt((1 + e) / (1 - e)) and at the
apoapsis v_a = sqrt((1 - e) / (1 + e)); both velocities are at right angles to the radius, so L = m r v there and
r_p v_p = r_a v_a. The arrows have the lengths of the speeds (0.5 unit of length for a speed of 1). The program
checks r_p v_p = r_a v_a.
"""

import math

from _m1_12 import ellipse

from phb.figlib import WIDE, figure, style

A, E = 1.0, 0.4
RP, RA = A * (1 - E), A * (1 + E)
VP, VA = math.sqrt((1 + E) / (1 - E)), math.sqrt((1 - E) / (1 + E))
assert abs(RP * VP - RA * VA) < 1e-12
S = 0.5

ALT = ("An ellipse with the attracting body at the right focus. At the nearest point, on the right, a long arrow v_p "
       "points straight up; at the farthest point, on the left, a short arrow v_a points straight down. Dashed lines "
       "from the focus mark the distances r_p and r_a, at right angles to the arrows.")


@figure("m1-12-apsides", size=(WIDE, 2.2), alt=ALT)
def apsides(c):
    c.path(ellipse(A, E), color="accent", width=style.CURVE)
    c.point((0, 0), r=2.6)
    c.label((0, 0), "F", pos="below", size="footnotesize")
    c.segment((0, 0), (RP, 0), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), (-RA, 0), color="muted", width=style.CTRL, dash="dashed")
    c.label((RP / 2, 0), "r_p", pos="below", size="footnotesize")
    c.label((-RA / 2, 0), "r_a", pos="below", size="footnotesize")
    c.arrow((RP, 0), (RP, S * VP), width=style.CURVE, label=r"\mathbf{v}_p", pos="right")
    c.arrow((-RA, 0), (-RA, -S * VA), width=style.CURVE, label=r"\mathbf{v}_a", pos="left")
    c.right_angle((RP, 0), (0, 0), (RP, 1))
    c.right_angle((-RA, 0), (0, 0), (-RA, -1))
    c.point((RP, 0), r=2.0)
    c.point((-RA, 0), r=2.0)
