"""F3, Chapter 11, fig:eig-exr-shear. The shear S = [[1, 0.5], [0, 1]] of exr:eig-shear.

The unit square and the unit circle (muted, dashed) and their images (ink): the square goes to a parallelogram with
the top edge slid 0.5 to the right, the circle to a tilted ellipse. The x axis (accent) goes to itself: (1, 0) is the
only eigenvector, with the eigenvalue 1 twice (asserted: the characteristic polynomial is (1 - lambda)^2, and
S - I has rank 1). The vector (0, 1) goes to (0.5, 1) (arrow).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = np.array([[1.0, 0.5], [0.0, 1.0]])
assert np.allclose(np.linalg.eigvals(S), (1, 1)) and np.linalg.matrix_rank(S - np.eye(2)) == 1
assert np.allclose((S - np.eye(2)) @ (1, 0), 0) and np.allclose(S @ (0, 1), (0.5, 1))
SQ = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)
TS = np.linspace(0, 2 * math.pi, 145)
CIRC = np.stack([np.cos(TS), np.sin(TS)], axis=1)

ALT = ("A unit square and a unit circle, dashed, and their images under the shear. The square becomes a "
       "parallelogram whose top edge has slid half a unit to the right, and the circle becomes a tilted ellipse. "
       "An arrow from the origin to 0, 1 goes to an arrow to 0.5, 1. The x axis, in the accent colour, stays on "
       "its line.")


@figure("f3-11-exr-shear", size=(3.7, 2.3), alt=ALT)
def exr_shear(c):
    c.path([(-1.5, 0), (1.9, 0)], color="accent", width=style.CURVE, arrow="->")
    c.path([(0, -1.3), (0, 1.5)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.9, 0), "x", pos="below", gap=3)
    c.label((0, 1.5), "y", pos="left", gap=3)
    c.path(SQ, color="muted", width=style.CTRL, dash="dashed", closed=True)
    c.path(CIRC, color="muted", width=style.CTRL, dash="dashed")
    c.path(SQ @ S.T, color="ink", width=style.VECTOR, closed=True)
    c.path(CIRC @ S.T, color="ink", width=style.VECTOR)
    c.arrow((0, 0), (0.5, 1), color="ink", width=style.VECTOR, label=r"\mathsf{S}\mathbf{e}_2", pos="above right")
