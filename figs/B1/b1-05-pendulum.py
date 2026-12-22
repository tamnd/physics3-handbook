"""B1, Chapter 5, fig:bik-pendulum, Section 1 (balance by steering). A bicycle and its rider from behind as an upside
down pendulum: the contact line at the bottom, the centre of mass at the distance h from it along the bicycle, the
lean phi from the vertical, the weight m g and its lever arm h sin(phi) about the contact line. The lean is drawn at
20 degrees so that the lever arm can be seen; the text uses small leans."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import H, rear, rot

PHI = 20.0
ARM = H * math.sin(math.radians(PHI))
assert abs(ARM - 0.376) < 1e-3

ALT = ("A bicycle and its rider seen from behind, leaning to the left on a hatched ground. A dot at the bottom marks "
       "the contact line. A dashed vertical line rises from it, and the bicycle makes the angle phi with it. The "
       "distance h runs along the bicycle from the contact to the centre of mass. From the centre of mass an arrow "
       "labelled m g points down. On the ground, a distance labelled h sin phi runs from the contact to the point "
       "below the centre of mass.")


@figure("b1-05-pendulum", size=(2.4, 2.6), alt=ALT)
def pendulum(c):
    ph.ground(c, -0.95, 0.45, 0.0)
    pts = rear(c, (0, 0), PHI, color="muted", cm=False)
    cm = pts["cm"]
    c.helper((0, 0), (0, 1.55))
    c.segment((0, 0), cm, color="ink", width=1.0)
    ph.cm_mark(c, cm, r=0.05)
    c.angle((0, 0), (0, 1), rot((0, 1), PHI), label=r"\phi", r=26)
    ph.dimension(c, (0, 0), cm, "h", offset=-0.2)
    ph.force(c, cm, (0, -0.55), "m g", kind="weight")
    c.helper(cm + (0, -0.55), (cm[0], 0))
    ph.dimension(c, (cm[0], 0), (0, 0), r"h\sin\phi", offset=-0.3)
    c.point((0, 0), r=2.2)
