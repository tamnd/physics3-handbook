"""M2, Chapter 7, fig:trw-end-force. The force that the left part of a string exerts on the right part.

At a point x on the front of a pulse that moves to +x the string slopes down, so dy/dx < 0. The left part pulls on
the right part with the tension F_T along the string, up and to the left. Its part along y is -F_T dy/dx, up. The
point of the string moves up as well, with the velocity dy/dt = -v dy/dx. The force and the velocity point the same
way, so the left part does positive work on the right part: the power -F_T (dy/dx)(dy/dt) of der:trw-power.
"""

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ALT = ("A pulse on a string moving to the right. At a point on its front side, where the string slopes down to the "
       "right, an arrow of the tension pulls along the string up and to the left, from the left part on the right "
       "part. Its vertical part points up. A second arrow at the same point shows the velocity of the string, "
       "pointing up.")

H, W, X0, XP = 0.9, 0.55, 0.0, 0.42


def y(x):
    return H * np.exp(-((x - X0) / W) ** 2)


@figure("m2-07-end-force", size=(HALF, 1.9), alt=ALT)
def end_force(c):
    xs = np.linspace(-1.2, 1.6, 300)
    c.path(list(zip(xs, y(xs))), color="ink", width=1.4)
    c.segment((-1.2, 0), (1.6, 0), color="muted", width=style.CONSTR)
    yp = float(y(XP))
    s = float(-2 * (XP - X0) / W ** 2 * y(XP))              # dy/dx at XP, negative
    u = np.array([-1.0, -s]) / np.hypot(1.0, s)              # along the string, toward the left part
    ph.force(c, (XP, yp), 0.75 * u, "F_\\mathrm{T}")
    top = yp + 0.75 * u[1]
    c.segment((XP + 0.75 * u[0], top), (XP - 0.08, top), color="muted", width=style.CTRL, dash="dashed")
    c.arrow((XP - 0.08, yp), (XP - 0.08, top), color="accent", width=style.CTRL)
    c.label((XP - 0.08, top + 0.12), "-F_\\mathrm{T}\\,\\partial y/\\partial x", pos="right", color="accent")
    c.arrow((XP + 0.1, yp), (XP + 0.1, yp + 0.45), color="ink", width=style.VECTOR)
    c.label((XP + 0.1, yp + 0.3), "\\partial y/\\partial t", pos="right")
    c.point((XP, yp), r=2.0)
    c.arrow((-1.0, 1.0), (-0.5, 1.0))
    c.label((-0.5, 1.0), "v", pos="right")
