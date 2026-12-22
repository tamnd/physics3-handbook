"""F3, Chapter 11, fig:eig-exr-plate-square. A square plate about its corner, exr:eig-plate-square.

A square of side a = 0.20 m and mass M = 1.0 kg with one corner at the origin, the x and y axes along its edges, and
the diagonal through the corner (dashed). Its inertia tensor about the corner, for axes in its plane, is
[[M a^2/3, -M a^2/4], [-M a^2/4, M a^2/3]], with the principal moments M a^2/12 = 0.00333 along the diagonal and
7 M a^2/12 = 0.0233 kg m^2 across it (asserted), for the solution.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

M, A = 1.0, 0.20
I = np.array([[M * A ** 2 / 3, -M * A ** 2 / 4], [-M * A ** 2 / 4, M * A ** 2 / 3]])
LAM, V = np.linalg.eigh(I)
assert np.allclose(np.round(LAM, 5), (0.00333, 0.02333)) and np.allclose(LAM, (M * A ** 2 / 12, 7 * M * A ** 2 / 12))
assert abs(abs(V[0, 0]) - 1 / math.sqrt(2)) < 1e-12 and V[0, 0] * V[1, 0] > 0

ALT = ("A square plate with one corner at the origin and its edges along the x and y axes, each edge labelled a. A "
       "dashed line runs along the diagonal from the corner at the origin to the far corner.")


@figure("f3-11-exr-plate-square", size=(3.2, 2.4), alt=ALT)
def exr_plate_square(c):
    c.polygon([(0, 0), (A, 0), (A, A), (0, A)], fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    c.path([(-0.05, 0), (0.29, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -0.05), (0, 0.29)], color="ink", width=style.AXIS, arrow="->")
    c.label((0.29, 0), "x", pos="below", gap=3)
    c.label((0, 0.29), "y", pos="left", gap=3)
    c.path([(0, 0), (0.26, 0.26)], color="muted", width=style.CTRL, dash="dashed")
    c.label((A / 2, 0), "a", pos="below", gap=3)
    c.label((A, A / 2), "a", pos="right", gap=3)
    c.point((0, 0), r=2.2)
