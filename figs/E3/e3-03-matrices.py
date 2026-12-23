"""E3, Chapter 3, fig:lns-matrices. The two steps of the matrix method, paraxial, in units of the drawing: the slope
of a drawn ray is its angle in radians.

(a) A gap of length d = 1.6: the ray at h_1 = 0.25 with alpha = 0.35 keeps its angle and reaches
h_2 = h_1 + d alpha = 0.81.
(b) A thin lens of focal length f = 1.0: the ray at h = 0.60 with alpha_1 = 0.30 keeps its height and leaves with
alpha_2 = alpha_1 - h/f = -0.30. A ray parallel to the axis at the same height leaves with -h/f and crosses the axis
at F', at x = f.
Each ray is the line of its matrix step; the code asserts the heights and the angles.
"""

import numpy as np

from _e3_03 import W, axis, lens, mark, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

D, H1, ALPHA = 1.6, 0.25, 0.35
H2 = H1 + D * ALPHA
assert round(H2, 6) == 0.81

F, H, A1 = 1.0, 0.60, 0.30
A2 = A1 - H / F
assert round(A2, 6) == -0.30
A_PAR = -H / F
assert abs(H + F * A_PAR) < 1e-12


def at(p, slope, x):
    """The point at x of the line through p with the given slope."""
    return np.array([x, p[1] + slope * (x - p[0])])


ALT = ("Two drawings of a ray near the axis. (a) A gap of length d. The ray rises at the angle alpha from the height "
       "h1 on the left to the height h2 on the right, and its angle stays the same. (b) A thin lens of focal length "
       "f. A ray meets the lens at the height h, rising at the angle alpha1. It leaves at the same height, going "
       "down at the angle alpha2. A second ray, parallel to the axis at the same height, leaves towards the focal "
       "point F' on the axis.")


@figure("e3-03-matrices", size=(W(1.0), 1.95), panels=2, alt=ALT)
def matrices(a, b):
    a.view(-0.4, 2.0, -0.42, 1.12)
    axis(a, -0.35, 1.95)
    for x in (0.0, D):
        a.segment((x, -0.12), (x, 1.05), color="muted", width=style.CONSTR, dash="dashed")
    p1, p2 = np.array([0.0, H1]), np.array([D, H2])
    assert np.allclose(at(p1, ALPHA, D), p2)
    ray(a, at(p1, ALPHA, -0.3), at(p1, ALPHA, D + 0.3), width=style.VECTOR, at=0.45)
    for p in (p1, p2):
        a.segment(p, p + (0.3, 0.0), color="muted", width=style.CTRL, dash="dotted")
        mark(a, p, p + (0.3, 0.0), at(p, ALPHA, p[0] + 0.3), r=14)
        a.label(p + (0.3, 0.0), r"\alpha", pos="right")
    ph.dimension(a, (0.08, 0.0), (0.08, H1), "h_1", ext=False, offset=-1e-9)
    ph.dimension(a, (D + 0.08, 0.0), (D + 0.08, H2), "h_2", ext=False, offset=-1e-9)
    ph.dimension(a, (D, -0.2), (0.0, -0.2), "d")
    a.caption = "gap"

    b.view(-1.35, 1.85, -1.08, 1.12)
    axis(b, -1.3, 1.8)
    lens(b, 0.0, 0.74, bulge=0.085)
    q = np.array([0.0, H])
    x0, x1 = -1.25, 1.75
    ray(b, at(q, A1, x0), q, width=style.VECTOR, at=0.5)
    ray(b, q, at(q, A2, x1), width=style.VECTOR, at=0.6)
    ray(b, (x0, H), q, color="muted", width=style.VECTOR, at=0.3)
    fp = np.array([F, 0.0])
    assert np.allclose(at(q, A_PAR, F), fp)
    ray(b, q, at(q, A_PAR, x1), color="muted", width=style.VECTOR, at=0.45)
    p = at(q, A1, -0.98)
    b.segment(p, p + (0.3, 0.0), color="muted", width=style.CTRL, dash="dotted")
    mark(b, p, p + (0.3, 0.0), at(q, A1, p[0] + 0.3), r=14)
    b.label(p + (0.3, 0.0), r"\alpha_1", pos="right")
    p = at(q, A2, 0.42)
    b.segment(p, p + (0.3, 0.0), color="muted", width=style.CTRL, dash="dotted")
    mark(b, p, p + (0.3, 0.0), at(q, A2, p[0] + 0.3), r=14)
    b.label(p + (0.3, 0.0), r"\alpha_2", pos="right")
    ph.dimension(b, (-0.22, 0.0), (-0.22, H), "h", ext=False)
    for x, y in ((0.0, -0.78), (F, -0.04)):
        b.segment((x, y), (x, -1.0), color="muted", width=style.CONSTR)
    ph.dimension(b, (0.0, -0.92), (F, -0.92), "f", ext=False)
    b.point(fp, "F'", pos="above right")
    b.caption = "thin lens"
