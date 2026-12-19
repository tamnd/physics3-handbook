"""M1, Chapter 8, fig:torque-cross-product. The torque about O as a vector, tau = r x F. With r and F in the horizontal
plane, tau stands at right angles to both, along the axis, in the sense that the right-hand rule gives: here up, since
F turns r counterclockwise seen from above. The program checks the direction."""

import numpy as np

from phb.figlib import WIDE, figure, style

ALT = ("A view in space of a horizontal plane through a point O. The vector r goes from O to a point P in the plane, and "
       "a force F acts at P, also in the plane, at an angle phi to r. The torque vector tau stands up from O at right "
       "angles to the plane, so at right angles to both r and F.")

R = np.array([1.6, 0.0, 0.0])
FV = np.array([0.55, 0.85, 0.0])
TAU = np.cross(R, FV)
assert TAU[2] > 0 and abs(TAU[0]) < 1e-12 and abs(TAU[1]) < 1e-12


@figure("m1-08-torque-cross-product", size=(WIDE, 2.4), view=(-60, 22), alt=ALT)
def cross(c):
    s = 1.6
    c.polygon3([(-0.9, -1.0, 0), (2.6, -1.0, 0), (2.6, s, 0), (-0.9, s, 0)], fill="muted", k=0.88, opacity=0.6,
               edge="muted")
    o = np.zeros(3)
    c.arrow3(o, R, color="ink")
    c.label(0.5 * R, r"\mathbf{r}", pos="below")
    c.arrow3(R, R + FV, color="accent", label=r"\mathbf{F}", pos="right")
    c.segment3(R, R + 0.6 * R / np.linalg.norm(R), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow3(o, 1.5 * TAU / np.linalg.norm(TAU), color="accent", width=style.CURVE,
             label=r"\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}", pos="right")
    c.point(o, "O", pos="below left")
    c.point(R, "P", pos="below")
