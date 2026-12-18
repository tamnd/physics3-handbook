"""E1, Chapter 4, fig:pot-gradient. The field at a point P as minus the gradient of the potential of a dipole.

Charges +1 at (1, 0) and -1 at (-1, 0), k = 1. P lies on the equipotential V = 0.5, on the ray from +q at 100 degrees
(found by bisection). The next lower line drawn is V = 0.3, so dV = 0.2. The step ds from P to that line is found
along the field direction at P, by bisection. The arrow at P is -grad V, along the field, and a small square marks
its right angle with the line through P. The assert checks that dV/ds is close to the size of the field halfway
along the step.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

CH = [(1.0, (1.0, 0.0)), (-1.0, (-1.0, 0.0))]
BOX = (-2.6, 2.6, -1.25, 2.1)
VP, DV = 0.5, 0.2


def V(p):
    return ph.potential_at(CH, p)


def bisect(f, lo, hi):
    """The root of f between lo and hi, with f(lo) > 0 > f(hi)."""
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return 0.5 * (lo + hi)


T = math.radians(100)
R = bisect(lambda r: V((1 + r * math.cos(T), r * math.sin(T))) - VP, 0.2, 3.0)
P = np.array([1 + R * math.cos(T), R * math.sin(T)])
EP = ph.field_at(CH, P)
U = EP / np.linalg.norm(EP)                  # the direction of the field: downhill on the map of V
DS = bisect(lambda s: V(P + s * U) - (VP - DV), 0.0, 2.0)
Q = P + DS * U
assert abs(V(P) - VP) < 1e-9 and abs(V(Q) - (VP - DV)) < 1e-9
assert abs(DV / DS / np.linalg.norm(ph.field_at(CH, 0.5 * (P + Q))) - 1) < 0.2
LEVELS = [0.0, 0.1, -0.1, 0.2, -0.2, 0.3, -0.3, 0.5, -0.5, 0.8, -0.8, 1.2, -1.2]
LEN = 0.75                                   # the length of the arrow in the drawing

ALT = ("A contour map of the potential of a dipole, with a positive charge on the right and a negative charge on the "
       "left, drawn with dashed lines. Two contour lines above the positive charge are solid. At a point P on the "
       "inner one, an arrow labelled minus grad V points across the line at a right angle, toward the outer line, "
       "which has the lower potential. The step between the two lines along the arrow is marked delta s.")


@figure("e1-04-gradient", size=(WIDE, 2.75), alt=ALT)
def gradient(c):
    c.view(*BOX)
    ph.equipotentials(c, CH, [v for v in LEVELS if v not in (VP, VP - DV)], box=BOX, n=200)
    for lev in (VP, VP - DV):
        for pts in ph.contour(lambda x, y: V((x, y)), BOX, lev, n=200):
            c.path(pts, color="ink", width=style.CTRL)
    ph.charge(c, (1.0, 0.0), 1.0, r=0.13)
    ph.charge(c, (-1.0, 0.0), -1.0, r=0.13)
    c.label(P + np.array([0.75, -0.45]), r"V = 0.5", pos="right", size="footnotesize", halo=True)
    tip = P + LEN * U
    c.arrow(P, tip, color="accent", width=style.VECTOR)
    c.label(tip, r"-\nabla V", pos="above left", color="accent", halo=True)
    t = np.array([-U[1], U[0]])                      # the tangent of the line through P
    s = 0.08
    c.path([P + s * t, P + s * t + s * U, P + s * U], color="ink", width=style.CONSTR)
    c.point(P, color="ink", r=2.0)
    c.label(P, "P", pos="below", gap=4, halo=True)
    ph.dimension(c, P, Q, r"\Delta s", offset=-0.25)     # to the right of the step, clear of the arrow
