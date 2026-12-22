"""F2, Chapter 6, fig:prp-exr-two-angles (exr:prp-two-angles). A tower on level ground, sighted from two points on
the same side of it, a distance b apart. From each point a dashed level line at eye height runs to the tower, and a
sight line runs up to its top; the angle theta_1 is marked at the nearer eye and theta_2 at the farther one. The
height H of the top above the eye is marked beside the tower. The drawing is to the scale of the exercise (b = 20 m,
theta_1 = 50 degrees, theta_2 = 30 degrees, an eye 1.5 m above the ground), but no numbers are printed, and H is not;
the asserts check that the two sight lines meet at the top.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

K = 0.1  # units of the drawing per metre
B, T1, T2, EYE = 20.0, 50.0, 30.0, 1.5
H = B / (1 / math.tan(math.radians(T2)) - 1 / math.tan(math.radians(T1)))
D1 = H / math.tan(math.radians(T1))
X2, X1, XT = 0.0, K * B, K * (B + D1)
YE, YT = K * EYE, K * (EYE + H)
assert abs(math.tan(math.radians(T1)) * (XT - X1) - (YT - YE)) < 1e-9
assert abs(math.tan(math.radians(T2)) * (XT - X2) - (YT - YE)) < 1e-9

ALT = ("A tall narrow tower stands at the right on level hatched ground. Two sighting points stand on the ground to "
       "its left, one nearer the tower and one farther away, with a double arrow labelled b between them along the "
       "ground. From the eye at each point a dashed level line runs to the tower and a straight sight line runs up "
       "to the top of the tower. The angle between the level line and the sight line is marked theta 1 at the "
       "nearer point and theta 2 at the farther point. A double arrow labelled H beside the tower runs from eye "
       "height up to the top.")


@figure("f2-06-exr-two-angles", size=(WIDE, 2.2), alt=ALT)
def exr_two_angles(c):
    ph.ground(c, -0.3, XT + 0.6, 0.0)
    c.polygon([(XT, 0), (XT + 0.25, 0), (XT + 0.25, YT), (XT, YT)], color="ink", width=style.CURVE,
              fill=tint("muted", 0.75))
    for x, th in ((X2, r"\theta_2"), (X1, r"\theta_1")):
        c.segment((x, 0), (x, YE), color="ink", width=style.CURVE)
        c.segment((x, YE), (XT, YE), color="muted", width=style.CTRL, dash="dashed")
        c.segment((x, YE), (XT, YT), color="accent", width=style.CURVE)
        c.point((x, YE), color="ink")
        c.angle((x, YE), (XT, YE), (XT, YT), th, r=24)
    ph.dimension(c, (X2, 0), (X1, 0), "b", offset=-0.22)
    ph.dimension(c, (XT + 0.25, YE), (XT + 0.25, YT), "H", offset=-0.25)
