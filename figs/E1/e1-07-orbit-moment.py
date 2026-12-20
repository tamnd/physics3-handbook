"""E1, Chapter 7, fig:mag-orbit-moment. An electron on a circle is a current loop with the moment m against L.

The circle lies in the horizontal plane and is drawn as an ellipse. The electron goes round anticlockwise seen from
above, so L = m_e r x v points up. Its charge is -e, so the current goes clockwise seen from above, and by the
right-hand rule m = I A n points down: m = -(e/2m_e) L.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_07 import charge

R, S = 1.3, 0.38                  # the half axes of the drawn ellipse: S/R is the sine of the view angle
r = np.array([R, 0, 0.0])
v = np.array([0, 1.0, 0])         # anticlockwise from above at the point (R, 0)
assert np.cross(r, v)[2] > 0      # L up
assert np.cross(r, -v)[2] < 0     # the current goes the other way, so m down

ALT = ("A circle in a horizontal plane, drawn in perspective as an ellipse, with a small negative charge, the "
       "electron, on its front. An arrow v along the circle shows that the electron goes round anticlockwise seen "
       "from above. An arrow I on the far side of the circle shows that the current goes the other way. From the "
       "centre, an arrow L points up and an arrow m points down.")


@figure("e1-07-orbit-moment", size=(WIDE * 0.6, 2.6), alt=ALT)
def orbit_moment(c):
    ph.ellipse(c, (0, 0), R, S, color="ink", width=1.2)
    c.arrow((0, 0), (0, 1.15), color="ink", width=1.3, label=r"\mathbf{L}", pos="right")
    c.arrow((0, 0), (0, -1.15), color="accent", width=1.3, label=r"\mathbf{m}", pos="right")
    c.point((0, 0), r=1.6)
    # the electron at the front of the circle, at the angle -55 degrees in its plane, moving anticlockwise
    t0 = math.radians(-55)
    p = np.array([R * math.cos(t0), S * math.sin(t0)])
    tan = np.array([-R * math.sin(t0), S * math.cos(t0)])
    charge(c, p, -1, r=0.15, label="-e")
    c.arrow(p + 0.14 * tan / np.linalg.norm(tan), p + 0.6 * tan / np.linalg.norm(tan), color="ink",
            width=style.VECTOR, label=r"\mathbf{v}", pos="below right")
    # the current at the back of the circle goes the other way: to the right as drawn
    t = np.radians(np.linspace(115, 75, 30))
    back = np.stack([R * np.cos(t), S * np.sin(t)], axis=1)
    c.path(back, color="accent", width=1.6, arrow="->")
    c.label((R * math.cos(math.radians(95)), S), "I", pos="above left", color="accent")
    c.segment((0, 0), (R, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.label((R / 2, 0), "r", pos="above")
