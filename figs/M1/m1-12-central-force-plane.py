"""M1, Chapter 12, fig:central-force-plane. The angular momentum is fixed, so the motion stays in one plane.

A view in space of the plane through the centre O at right angles to L = r x (m v): the position r and the velocity
v of the body lie in the plane, and the force F along -r has no torque about O. The program checks that L is at right
angles to r and to v.
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint

R = np.array([1.3, 0.5, 0.0])
V = np.array([-0.45, 0.95, 0.0])
L = np.cross(R, V)
assert abs(L @ R) < 1e-12 and abs(L @ V) < 1e-12
LU = L / np.linalg.norm(L)

ALT = ("A tilted plane seen in perspective, with the centre O on it. An arrow r goes from O to the body, an arrow v "
       "starts at the body along the plane, and a short arrow F points from the body back toward O. An arrow L "
       "stands up from O at right angles to the plane.")


@figure("m1-12-central-force-plane", size=(WIDE, 2.4), view=(-60, 22), alt=ALT)
def plane(c):
    s = 1.9
    corners = [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)]
    c.polygon3(corners, fill="accent", k=0.88, opacity=0.6, edge="muted")
    th = np.linspace(0, 2 * np.pi, 120)
    ring = np.column_stack([1.39 * np.cos(th) * 1.0, 1.25 * np.sin(th), 0 * th])
    c.path(ring, color="accent", width=style.CTRL, dash="dashed")
    o = (0, 0, 0)
    c.point(o, "O", pos="below left")
    c.arrow3(o, R)
    c.label(0.55 * R, r"\mathbf{r}", pos="above")
    c.arrow3(R, R + V, label=r"\mathbf{v}", pos="right")
    c.arrow3(R + np.array([0, -0.12, 0]), R * 0.6 + np.array([0, -0.12, 0]), color="accent", label=r"\mathbf{F}", pos="below")
    c.arrow3(o, 1.6 * LU, color="ink", label=r"\mathbf{L}", pos="right")
    c.point(R, r=2.6)
