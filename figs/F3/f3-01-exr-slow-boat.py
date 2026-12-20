"""F3, Chapter 1, fig:vec-exr-slow-boat. A boat slower than the current (@exr:vec-slow-boat).

u = 2.0 m/s downstream along the bank and v = 1.0 m/s, drawn 1 unit per m/s. The tips of the possible velocities over
the bed, u + v, lie on the circle of radius v round the tip of u. The path with the least drift touches the circle at
T, where v is at a right angle to u + v; it makes the angle phi with the bank, sin(phi) = v/u = 1/2, phi = 30 degrees,
and |u + v| = 1.732 m/s (asserted). Three other directions of v are drawn grey.
"""

import math

import numpy as np
from _f3_01 import pol

from phb.figlib import figure, style

U, V = 2.0, 1.0
UV = np.array([U, 0.0])
PHI = math.degrees(math.asin(V / U))
T = pol(math.sqrt(U * U - V * V), PHI)               # the tip of u + v on the path of least drift
assert abs(PHI - 30) < 1e-9 and abs(np.hypot(*T) - 1.732) < 1e-3
assert abs(np.hypot(*(T - UV)) - V) < 1e-9 and abs((T - UV) @ T) < 1e-9

ALT = ("The river flows to the right. From a start point on the bank, an arrow u to the right, along the "
       "bank. A circle of radius v is drawn round the tip of u. Three grey arrows from the tip of u to "
       "the circle show some directions in which the boat can point. A dark arrow v goes from the tip of u up and to "
       "the left to the point where a line from the start touches the circle, and the arrow u plus v goes from the "
       "start to that point, at the angle phi to the bank. A right angle is marked between v and u plus v. A dashed "
       "line continues the path beyond the circle.")


@figure("f3-01-exr-slow-boat", size=(3.8, 1.9), alt=ALT)
def slowboat(c):
    o = np.zeros(2)
    c.circle(UV, V, color="muted", width=style.CONSTR, dash="dashed")
    for deg in (40, 90, 160):
        c.arrow(UV, UV + pol(V, deg), color="muted", width=style.CTRL)
    c.segment(T, pol(2.95, PHI), color="muted", width=style.CTRL, dash="dashed")
    c.arrow(o, UV, label="\\mathbf{u}", at=0.45, pos="below")
    c.arrow(UV, T, label="\\mathbf{v}", at=0.5, pos="below left")
    c.arrow(o, T, color="accent", width=style.CURVE, label="\\mathbf{u} + \\mathbf{v}", at=0.55, pos="above left")
    c.right_angle(T, o, UV, s=5)
    c.angle(o, (1, 0), T, label="\\phi", r=26)
    c.point(o, r=1.6)
