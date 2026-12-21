"""F3, Chapter 4, fig:mul-exr-hyperbolas. A region with curved sides mapped onto a rectangle (exr:mul-hyperbola-map).

(a) Axes x and y in units of ell, 0 to 4.5, equal scales. The hyperbolas xy = 1 and xy = 4 and the lines y = x and
y = 4x (solid) bound the region (grey) with the corners (1, 1), (2, 2), (1, 4) and (0.5, 2) (asserted). Inside it, thin
curves of constant u = 2, 3 (hyperbolas) and constant v = 2, 3 (lines y = vx). (b) Axes u and v, 0 to 4.5: its image
under u = xy/ell^2, v = y/x, the rectangle 1 <= u <= 4, 1 <= v <= 4 (grey), with the same thin lines. The arrow from
(a) to (b) carries the map. The Jacobian determinant d(u, v)/d(x, y) = 2y/x = 2v (checked by finite differences), so
|J| = 1/(2v), and the area is the integral of 1/(2v) over the rectangle, (3/2) ln 4 = 2.079 ell^2, equal to the area
of (a) computed by quadrature in x and y (asserted).
"""

import math

import numpy as np
from phb.figlib import figure, style, tint
from phb.figlib import physics as ph


def uv(x, y):
    return np.array([x * y, y / x])


XG, WG = np.polynomial.legendre.leggauss(48)    # Gauss-Legendre nodes and weights on [-1, 1]


def quad(f, a, b):
    """The integral of f from a to b by Gauss-Legendre quadrature of 48 points."""
    x = (a + b) / 2 + (b - a) / 2 * XG
    return (b - a) / 2 * float(np.dot(WG, [f(t) for t in x]))


def dbl(f, a, b, lo, hi):
    """The integral of f(y, x) for y from lo(x) to hi(x) and x from a to b."""
    return quad(lambda x: quad(lambda y: f(y, x), lo(x), hi(x)), a, b)


CORNERS = [(1, 1), (2, 2), (1, 4), (0.5, 2)]
assert [tuple(np.round(uv(*p), 12)) for p in CORNERS] == [(1, 1), (4, 1), (4, 4), (1, 4)]
for x, y in ((0.8, 1.7), (1.3, 2.9), (1.7, 1.9)):
    h = 1e-6
    jac = np.column_stack([(uv(x + h, y) - uv(x - h, y)) / (2 * h), (uv(x, y + h) - uv(x, y - h)) / (2 * h)])
    assert abs(np.linalg.det(jac) - 2 * y / x) < 1e-6
AREA_XY = quad(lambda x: 4 * x - 1 / x, 0.5, 1) + quad(lambda x: 4 / x - x, 1, 2)     # the strips in y at fixed x
AREA_UV = dbl(lambda v, u: 1 / (2 * v), 1, 4, lambda u: 1.0, lambda u: 4.0)
assert abs(AREA_XY - 1.5 * math.log(4)) < 1e-9 and abs(AREA_UV - 1.5 * math.log(4)) < 1e-9
assert round(1.5 * math.log(4), 3) == 2.079

ALT = ("(a) Axes x and y in units of ell, from 0 to 4.5. Two hyperbolas, xy = 1 and xy = 4, and two lines through "
       "the origin, y = x and y = 4x, enclose a grey region with curved sides and the corners (1, 1), (2, 2), (1, 4) "
       "and (0.5, 2). Thin curves inside it, two hyperbolas and two lines, cut it into nine curved cells. An arrow "
       "labelled u = xy over ell squared, v = y over x leads to (b): axes u and v from 0 to 4.5, with the grey "
       "square 1 to 4 by 1 to 4, cut by thin lines at 2 and 3 into nine equal squares.")

R0, R1 = 0.0, 4.5
TICKS = [0, 1, 2, 3, 4]


@figure("f3-04-exr-hyperbolas", size=(4.2, 2.15), alt=ALT)
def hyperbolas(c):
    f = ph.Frame(c, (R0, R1), (R0, R1), box=(0, 0, 2.0, 2.0))
    f.axes("x/\\ell", "y/\\ell", xticks=TICKS, yticks=TICKS, grid=False, over=0.2)
    xs = np.linspace(1, 0.5, 61)
    edge = np.vstack([f.pts(xs, 1 / xs), f.pts([0.5, 1], [2, 4]), f.pts(xs[::-1] * 2, 4 / (2 * xs[::-1])),
                      f.pts([2, 1], [2, 1])])
    c.region(edge, color="ink", k=0.8)
    for u in (2, 3):
        x = np.linspace(math.sqrt(u / 4), math.sqrt(u), 61)
        c.path(f.pts(x, u / x), color="muted", width=style.CONSTR)
    for v in (2, 3):
        c.path([f(math.sqrt(1 / v), math.sqrt(v)), f(math.sqrt(4 / v), 2 * math.sqrt(v))], color="muted",
               width=style.CONSTR)
    for k in (1, 4):
        x = np.linspace(k / R1, R1, 241)
        c.path(f.pts(x, k / x), color="ink", width=style.VECTOR)
    c.path([f(0, 0), f(R1, R1)], color="ink", width=style.VECTOR)
    c.path([f(0, 0), f(R1 / 4, R1)], color="ink", width=style.VECTOR)
    c.label(f(3.3, 1 / 3.3), "xy = 1", pos="above right", gap=2)
    c.label(f(3.3, 4 / 3.3), "xy = 4", pos="above right", gap=2)
    c.label(f(3.9, 3.9), "y = x", pos="right", gap=3)
    c.label(f(R1 / 4, R1), "y = 4x", pos="right", gap=3)

    g = ph.Frame(c, (R0, R1), (R0, R1), box=(3.45, 0, 5.45, 2.0))
    g.axes("u", "v", xticks=TICKS, yticks=TICKS, grid=False, over=0.2)
    c.region([g(1, 1), g(4, 1), g(4, 4), g(1, 4)], color="ink", k=0.8, edge="ink")
    for k in (2, 3):
        c.segment(g(k, 1), g(k, 4), color="muted", width=style.CONSTR)
        c.segment(g(1, k), g(4, k), color="muted", width=style.CONSTR)

    p, q = np.array([2.5, 1.25]), np.array([3.2, 1.25])
    c.arrow(p, q, color="ink", width=style.VECTOR)
    c.label((p + q) / 2, "u = xy/\\ell^2", pos="above", gap=3)
    c.label((p + q) / 2, "v = y/x", pos="below", gap=3)
