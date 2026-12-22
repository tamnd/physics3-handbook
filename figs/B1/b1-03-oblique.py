"""B1, Chapter 3, fig:bnc-oblique, Section 3 (spin and angle). A ball that hits the floor at an angle with no spin.
The velocity arrives at the angle of fig:bnc-three-spins, atan(6/20) = 16.7 degrees. The normal force N acts up through
the centre; the friction f acts at the contact point along the floor, against the sliding of the bottom of the ball
(u = v_x > 0, so f points back). The forces have the colours of their kinds; the drawing is not to scale."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

VX, VY = 20.0, 6.0
ANG = math.degrees(math.atan2(VY, VX))
assert abs(ANG - 16.7) < 0.05
R = 0.5

ALT = ("A ball touches a hatched floor, and a dot marks its centre. An arrow labelled v comes down from the upper "
       "left toward the ball at a small angle to the floor. A long arrow labelled N points up from the contact point "
       "through the centre of the ball. A shorter arrow labelled f points to the left from the contact point, a "
       "little above the floor. Small axes show x along the floor to the right and y up.")


@figure("b1-03-oblique", size=(4.0, 2.0), alt=ALT)
def oblique(c):
    ph.ground(c, -2.6, 1.6, 0.0)
    ph.ball(c, (0, R), r=R)
    c.point((0, R), r=1.2)
    d = (math.cos(math.radians(ANG)), -math.sin(math.radians(ANG)))
    tip = (-(R + 0.12) * d[0], R - (R + 0.12) * d[1])
    c.arrow((tip[0] - 1.6 * d[0], tip[1] - 1.6 * d[1]), tip, color="ink", label="v", pos="above", at=0.4)
    ph.force(c, (0, 0), (0, 1.55), "N", kind="normal", pos="right")
    ph.force(c, (0, 0.06), (-0.8, 0), "f", kind="friction", pos="above")
    ph.coord_axes(c, origin=(1.05, 0.45), length=0.45, labels=("x", "y"))
