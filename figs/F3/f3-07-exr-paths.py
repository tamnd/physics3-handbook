"""F3, Chapter 7, fig:lsi-exr-paths. The paths of exr:lsi-paths.

From O = (0, 0) to P = (2, 1): C1 the straight line, C2 the legs along x to (2, 0) and then up to P. The closed loop C3
is the boundary of the rectangle O, (2, 0), P, (0, 1), anticlockwise: C2 (solid) and then back along the dashed
sides. The muted arrows are the field G = (y, -x), at
0.25 |G|. In F = (y, x), the gradient of xy, the work is 2 on C1 and C2 and 0 round C3; in G it is 0 on C1, -2 on C2 and
-4 round C3 (all asserted).
"""

import numpy as np
from _f3_05 import arrow_grid, line_with_arrow
from _f3_07 import line_integral

from phb.figlib import HALF, figure, style


def F(x, y):
    return np.array([y, x])


def G(x, y):
    return np.array([y, -x])


def seg(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    return (lambda t: p + t * (q - p)), (lambda t: q - p)


def chain(field, pts):
    return sum(line_integral(field, *seg(pts[k], pts[k + 1])) for k in range(len(pts) - 1))


def dense(p, q):
    return np.linspace(np.asarray(p, float), np.asarray(q, float), 21)


C1 = [(0, 0), (2, 1)]
C2 = [(0, 0), (2, 0), (2, 1)]
C3 = [(0, 0), (2, 0), (2, 1), (0, 1), (0, 0)]
assert np.allclose([chain(F, C1), chain(F, C2), chain(F, C3)], [2, 2, 0])
assert np.allclose([chain(G, C1), chain(G, C2), chain(G, C3)], [0, -2, -4])

ALT = ("A plane with a field of grey arrows that turn clockwise round the origin. The straight path C1 runs from the "
       "origin O to the point P at x equal to 2 and y equal to 1. The path C2 runs along the x axis to x equal to 2 "
       "and then up to P. The closed loop C3 goes round the rectangle with the corners O, (2, 0), P and (0, 1), "
       "anticlockwise.")


@figure("f3-07-exr-paths", size=(HALF + 0.4, 1.9), alt=ALT)
def exr_paths(c):
    c.view(-0.4, 2.6, -0.35, 1.45)
    arrow_grid(c, G, np.arange(0.0, 2.41, 0.4), np.arange(0.0, 1.21, 0.4), scale=0.25, cap=0.3, least=0.05,
               color="muted")
    c.path([(2, 1), (0, 1), (0, 0)], color="ink", width=style.CURVE, dash="dashed")
    line_with_arrow(c, dense((0, 0), (2, 1)), color="accent", width=style.CURVE, at=0.55, head=0.07)
    line_with_arrow(c, dense((0, 0), (2, 0)), color="ink", width=style.CURVE, at=0.5, head=0.07)
    line_with_arrow(c, dense((2, 0), (2, 1)), color="ink", width=style.CURVE, at=0.5, head=0.07)
    line_with_arrow(c, dense((0, 1), (0, 0)), color="ink", width=style.CURVE, at=0.5, head=0.07)
    c.label((1.0, 0.5), r"C_1", pos="above left", color="accent", gap=2, halo=True)
    c.label((1.0, 0.0), r"C_2", pos="below", gap=3, halo=True)
    c.label((0.0, 0.6), r"C_3", pos="left", gap=3, halo=True)
    c.point((0, 0), "O", pos="below left")
    c.point((2, 1), "P", pos="above right")
