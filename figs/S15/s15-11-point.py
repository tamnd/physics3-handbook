"""S15, Chapter 11, fig:moi-point (01, the reason for r^2). One small body of mass m at the end of a light rod
that turns counterclockwise about an axle at the origin, seen end on. The body is at the distance r from the axle;
its circular path is a dashed arc. The push F, in the accent, acts at the body along the tangent of the path, at
right angles to the rod. A curved arrow near the axle marks the angular acceleration.
"""

import numpy as np
from _s15_10a import axis_mark, turn_arrow, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 1.0
A = 25.0                                      # the direction of the rod, degrees
BODY = R * unit(A)

ALT = ("A small round body, labelled m, sits at the end of a straight rod. The other end of the rod is an axle seen "
       "end on, a small circle with a dot. The distance from the axle to the body is marked r. A dashed arc, the "
       "path of the body, passes through it round the axle. An arrow in colour, labelled F, starts at the body and "
       "points along the path, at right angles to the rod. A curved "
       "arrow round the axle, labelled alpha, turns counterclockwise.")


@figure("s15-11-point", size=(2.3, 1.9), alt=ALT)
def point(c):
    c.arc((0.0, 0.0), R, -20, 115, color="muted", width=style.CTRL, dash="dashed")
    c.segment((0.0, 0.0), tuple(BODY), color="ink", width=style.CURVE)
    ph.dimension(c, (0.0, 0.0), tuple(BODY), "r", offset=-0.16)
    t = unit(A + 90)
    ph.force(c, tuple(BODY), tuple(0.62 * t), "F")
    ph.ball(c, tuple(BODY), 0.075, fill="muted", k=0.4)
    c.label(tuple(BODY + 0.075 * unit(A)), "m", pos=A, gap=2.5)
    turn_arrow(c, (0.0, 0.0), 0.3, 40, 140)
    c.label(tuple(0.3 * unit(140)), r"\alpha", pos="left", gap=2.0)
    axis_mark(c, (0.0, 0.0), 0.045)
