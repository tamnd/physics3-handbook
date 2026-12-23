"""F3, Chapter 11, fig:eig-not-symmetric. A matrix that is not symmetric, and the symmetric sheet.

(a) B = [[2, 1], [0, 1]] of @eq:eig-not-symmetric. Its eigenvalues are 2 and 1 with the eigenvectors (1, 0) and
(1, -1)/sqrt 2, at 45 degrees to each other (asserted). The unit circle goes to an ellipse whose semi-axes, from the
singular values of B, are 2.288 and 0.874 along the directions at 13.3 and 103.3 degrees (asserted); the eigenvectors
are 13.3 and 31.7 degrees from the nearest axis (asserted), so neither lies along an axis. Drawn: the circle (muted), the
ellipse (ink), its axes (dashed), and the images of the two unit eigenvectors, 2 (1, 0) and (1, -1)/sqrt 2 (accent).
(b) The sheet A = [[2, 1], [1, 2]] for comparison: the ellipse has semi-axes 3 and 1 along 45 and 135 degrees, and the
eigenvectors (accent) lie along them.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

B = np.array([[2.0, 1.0], [0.0, 1.0]])
A = np.array([[2.0, 1.0], [1.0, 2.0]])
LB, VB = np.linalg.eig(B)
order = np.argsort(-LB)
LB, VB = LB[order].real, VB[:, order].real
assert np.allclose(LB, (2, 1))
assert np.allclose(np.abs(VB[:, 0]), (1, 0)) and np.allclose(np.abs(VB[:, 1]), (1 / math.sqrt(2),) * 2)
assert abs(math.degrees(math.acos(abs(VB[:, 0] @ VB[:, 1]))) - 45) < 1e-9
U, S, _ = np.linalg.svd(B)
ANG = [math.degrees(math.atan2(U[1, i], U[0, i])) % 180 for i in range(2)]
assert [round(s, 3) for s in S] == [2.288, 0.874]
assert [round(t, 1) for t in ANG] == [13.3, 103.3]
OFF = []
for v in (VB[:, 0], VB[:, 1]):
    t = math.degrees(math.atan2(v[1], v[0])) % 180
    OFF.append(min(abs((t - u + 90) % 180 - 90) for u in ANG))
assert [round(x, 1) for x in OFF] == [13.3, 31.7]
E1, E2 = 2 * np.array([1.0, 0.0]), np.array([1.0, -1.0]) / math.sqrt(2)
assert np.allclose(B @ np.array([1.0, 0.0]), E1) and np.allclose(B @ (np.array([1.0, -1.0]) / math.sqrt(2)), E2)

ALT = ("Two panels at one scale. (a) A unit circle and the ellipse it becomes under the matrix B, which is not "
       "symmetric. The ellipse is tilted by about 13 degrees, with its axes dashed. Two accent arrows, the images of "
       "the eigenvectors, point along the x axis, 2 long, and down to the right at 45 degrees below it, 1 long; "
       "neither lies along a dashed axis. (b) The symmetric sheet: the unit circle becomes an ellipse tilted by 45 "
       "degrees, and the two accent eigenvector arrows lie along its axes, 3 and 1 long.")


def base(c):
    r = 3.1
    c.path([(-r, 0), (r, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -2.3), (0, 2.3)], color="ink", width=style.AXIS, arrow="->")
    c.circle((0, 0), 1.0, color="muted", width=style.CTRL)


@figure("f3-11-not-symmetric", size=(FULL, 2.4), panels=2, alt=ALT)
def not_symmetric(a, b):
    base(a)
    for s, t in zip(S, ANG):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        a.path([-s * u, s * u], color="muted", width=style.CTRL, dash="dashed")
    ph.ellipse(a, (0, 0), S[0], S[1], angle=ANG[0], color="ink", width=style.VECTOR)
    a.arrow((0, 0), E1, color="accent", width=style.CURVE, label=r"2\mathbf{v}_1", pos="below right")
    a.arrow((0, 0), E2, color="accent", width=style.CURVE, label=r"\mathbf{v}_2", pos="right")
    a.caption = r"$\mathsf{B}$, not symmetric"

    base(b)
    for s, t in ((3.0, 45.0), (1.0, 135.0)):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        b.path([-s * u, s * u], color="muted", width=style.CTRL, dash="dashed")
    ph.ellipse(b, (0, 0), 3.0, 1.0, angle=45, color="ink", width=style.VECTOR)
    b.arrow((0, 0), A @ np.array([1, 1]) / math.sqrt(2), color="accent", width=style.CURVE, label=r"3\mathbf{v}_1",
            pos="right")
    b.arrow((0, 0), A @ np.array([-1, 1]) / math.sqrt(2), color="accent", width=style.CURVE, label=r"\mathbf{v}_2",
            pos="above left")
    b.caption = r"$\mathsf{A}$, symmetric"
