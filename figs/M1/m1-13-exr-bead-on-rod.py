"""M1, Chapter 13, problem figure fig:exr-bead-on-rod. A rod turns at the steady rate Omega about a vertical axis
through one end; a bead slides on it with no friction, at the distance r from the axis. Seen from above."""

import math

from phb.figlib import HALF, figure, style, tint

from _m1_13 import rot

ALT = ("A rod seen from above turns anticlockwise about one end, marked by a dot. A bead sits on the rod at the "
       "distance r from the axis. A curved arrow marks the turn Omega, and an arrow along the rod shows that the "
       "bead slides outward.")

A = math.radians(22)
L, RB = 3.0, 1.6


@figure("m1-13-exr-bead-on-rod", size=(HALF, 1.8), alt=ALT)
def bead(c):
    end = rot((L, 0.0), A)
    c.segment((0, 0), end, color="ink", width=2.4)
    c.point((0, 0), r=3.0)
    p = rot((RB, 0.0), A)
    c.circle(p, 0.17, color="accent", width=style.VECTOR, fill=tint("accent", 0.55))
    c.arrow(rot((RB + 0.3, 0.32), A), rot((RB + 1.0, 0.32), A), color="accent", width=style.VECTOR)
    q0, q1 = rot((0.0, -0.32), A), rot((RB, -0.32), A)
    c.arrow(q0, q1, color="ink", width=style.CTRL, both=True)
    c.label(rot((RB / 2, -0.32), A), "r", pos="below right")
    c.arc((0, 0), 0.75, 40, 130, color="ink", width=style.CTRL, arrow="->")
    c.label(rot((0.75, 0.0), math.radians(85)), "\\Omega", pos="above")
