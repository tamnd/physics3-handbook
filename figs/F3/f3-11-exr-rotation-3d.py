"""F3, Chapter 11, fig:eig-exr-rotation-3d. The turn that takes x to y, y to z and z to x, exr:eig-rotation-3d.

R has the rows (0, 0, 1), (1, 0, 0) and (0, 1, 0), so R e1 = e2, R e2 = e3 and R e3 = e1 (asserted). Its eigenvector
with the eigenvalue 1 is (1, 1, 1) (asserted), and its trace 0 = 1 + 2 cos theta gives theta = 120 degrees (asserted).
Drawn in space: the three axes, the axis of the turn (accent) from the origin through (1, 1, 1), and the circle
through the tips of e1, e2 and e3 about that axis (centre (1, 1, 1)/3, radius sqrt(2/3)), with arrows on it from
each tip to the next.
"""

import math

import numpy as np

from phb.figlib import figure, style

R = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
E = np.eye(3)
assert np.allclose(R @ E[0], E[1]) and np.allclose(R @ E[1], E[2]) and np.allclose(R @ E[2], E[0])
assert np.allclose(R @ np.ones(3), np.ones(3))
assert abs(math.degrees(math.acos((np.trace(R) - 1) / 2)) - 120) < 1e-9
CEN = np.ones(3) / 3
RAD = math.sqrt(2 / 3)
U = (E[0] - CEN) / np.linalg.norm(E[0] - CEN)
W = np.cross(np.ones(3) / math.sqrt(3), U)
assert abs(np.linalg.norm(E[0] - CEN) - RAD) < 1e-12 and np.allclose(CEN + RAD * (-0.5 * U + math.sqrt(3) / 2 * W),
                                                                         E[1])


def ring(t):
    return CEN + RAD * (math.cos(t) * U + math.sin(t) * W)


ALT = ("Three axes x, y and z in space with the unit arrows along them. An accent line from the origin through the "
       "point 1, 1, 1 is the axis of the turn. A circle about this axis passes through the tips of the three unit "
       "arrows, with arrows along it from the tip on x to the tip on y, from y to z and from z back to x: each a "
       "third of a turn.")


@figure("f3-11-exr-rotation-3d", size=(3.7, 2.6), view=(-10, 22), alt=ALT)
def exr_rotation_3d(c):
    c.axes3(length=1.35, labels=("x", "y", "z"), color="muted")
    for k in range(3):
        c.arrow3((0, 0, 0), E[k], color="ink", width=style.VECTOR)
    c.segment3((0, 0, 0), (1.25, 1.25, 1.25), color="accent", width=style.CURVE)
    c.label((1.25, 1.25, 1.25), "(1, 1, 1)", pos="right", color="accent")
    c.path([ring(t) for t in np.linspace(0, 2 * math.pi, 121)], color="muted", width=style.CTRL, dash="dashed")
    for k in range(3):
        t0 = 2 * math.pi * k / 3
        pts = [ring(t) for t in np.linspace(t0 + 0.25, t0 + 2 * math.pi / 3 - 0.25, 25)]
        c.path(pts, color="ink", width=style.VECTOR, arrow="->")
