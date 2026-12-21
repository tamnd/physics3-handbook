"""F3, Chapter 8, fig:ith-exr-vortex-loops. The field (-y, x)/(x^2 + y^2) and three loops (exr:ith-vortex).

Arrows of F = (-y x_hat + x y_hat)/(x^2 + y^2), in pure numbers, on a grid of step 0.5 offset by 0.25 (so that no
arrow sits on a loop), over -2 <= x <= 3.5 and -2 <= y <= 2, each centred on its point. The size of F is 1/r, which
grows without bound toward the origin, so the length of an arrow is capped: it is min(0.45/r, 0.42), proportional to
|F| for r > 1.07 and fixed nearer in; the points with r < 0.8 are left out. A dot marks the origin, where F is not
defined. The square with the corners (+-1, +-1) (accent, counterclockwise arrows) holds the origin; the dashed circle
of radius 0.4 inside it too; the square 2 <= x <= 3, 0 <= y <= 1 (ink) does not. The circulations are found here by
Gauss-Legendre line integrals (64 nodes on each side) and by the trapezoid rule on the circle (400 points): 2 pi round
the big square and round the circle (to 1e-6), 0 round the far square (to 1e-9). The four sides of the far square,
counterclockwise from the bottom, give 0, arctan(1/3) = 0.32175, arctan 3 - arctan 2 = 0.14190 and -arctan(1/2) =
-0.46365 (asserted). The curl dF_y/dx - dF_x/dy is zero at the points of the grid (central differences, asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def field(x, y):
    r2 = x * x + y * y
    return np.array([-y / r2, x / r2])


_t, _w = np.polynomial.legendre.leggauss(64)


def side(p, q):
    """The line integral of F along the straight side from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    s = 0.5 * (_t + 1)
    pts = p[:, None] + np.outer(q - p, s)
    f = field(pts[0], pts[1])
    return float(0.5 * np.sum(_w * (f[0] * (q - p)[0] + f[1] * (q - p)[1])))


def loop(corners):
    return [side(corners[i], corners[(i + 1) % len(corners)]) for i in range(len(corners))]


BIG = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
FAR = [(2, 0), (3, 0), (3, 1), (2, 1)]
RC = 0.4
_a = np.linspace(0, 2 * math.pi, 401)[:-1]
_f = field(RC * np.cos(_a), RC * np.sin(_a))
CIRCLE = float(np.sum(_f[0] * -RC * np.sin(_a) + _f[1] * RC * np.cos(_a)) * 2 * math.pi / 400)
FAR_SIDES = loop(FAR)

assert abs(sum(loop(BIG)) - 2 * math.pi) < 1e-6 and abs(CIRCLE - 2 * math.pi) < 1e-6
assert abs(sum(FAR_SIDES)) < 1e-9
assert abs(FAR_SIDES[0]) < 1e-15
assert [round(v, 5) for v in FAR_SIDES[1:]] == [0.32175, 0.14190, -0.46365]
assert abs(FAR_SIDES[1] - math.atan(1 / 3)) < 1e-12 and abs(FAR_SIDES[2] - (math.atan(3) - math.atan(2))) < 1e-12

GRID = [(x, y) for x in np.arange(-1.75, 3.5, 0.5) for y in np.arange(-1.75, 2.0, 0.5) if math.hypot(x, y) >= 0.8]
_h = 1e-6
for _x, _y in GRID:
    _curl = (field(_x + _h, _y)[1] - field(_x - _h, _y)[1] - field(_x, _y + _h)[0] + field(_x, _y - _h)[0]) / (2 * _h)
    assert abs(_curl) < 1e-6
SKIP = {(-0.75, 1.25), (-1.25, 1.25), (2.25, 1.25), (2.75, 1.25), (0.25, 1.25), (0.75, 1.25)}   # under the labels

ALT = ("Arrows of the field minus y x hat plus x y hat over x squared plus y squared on a grid from minus 2 to 3.5 in "
       "x and minus 2 to 2 in y. They circle the origin counterclockwise and grow toward it; a dot marks the origin, "
       "where the field is not defined. An accent square with the corners plus or minus 1, plus or minus 1, with "
       "counterclockwise arrows, holds the origin and is labelled 2 pi; a dashed circle of radius 0.4 about the "
       "origin, inside it, is labelled 2 pi too. A black square from x = 2 to 3 and y = 0 to 1, with a "
       "counterclockwise arrow, does not hold the origin and is labelled 0.")


@figure("f3-08-exr-vortex-loops", size=(3.7, 2.75), alt=ALT)
def exr_vortex_loops(c):
    f = ph.Frame(c, (-2, 3.5), (-2, 2), box=(-2, -2, 3.5, 2))
    f.axes("x", "y", xticks=[-2, -1, 0, 1, 2, 3], yticks=[-2, -1, 0, 1, 2], grid=False, over=(0.3, 0.3))
    for x, y in GRID:
        if (round(x, 2), round(y, 2)) in SKIP:
            continue
        v = field(x, y)
        r = math.hypot(x, y)
        u = v / np.linalg.norm(v) * min(0.45 / r, 0.42)
        c.arrow((x - u[0] / 2, y - u[1] / 2), (x + u[0] / 2, y + u[1] / 2), color="ink", width=style.VECTOR)
    c.polygon(BIG, color="accent", width=style.CURVE)
    for p, q in (((1, -0.15), (1, 0.15)), ((-1, 0.15), (-1, -0.15)), ((0.15, 1), (-0.15, 1)),
                 ((-0.15, -1), (0.15, -1))):
        c.path([p, q], color="accent", width=style.CURVE, arrow="->")
    c.label((-1, 1), "\\Gamma = 2\\pi", pos="above right", color="accent", gap=2)
    c.circle((0, 0), RC, color="ink", width=style.VECTOR, dash="dashed")
    c.label((0, -RC), "2\\pi", pos="below", gap=2)
    c.point((0, 0), r=1.8)
    c.polygon(FAR, color="ink", width=style.CURVE)
    c.path([(3, 0.35), (3, 0.65)], color="ink", width=style.CURVE, arrow="->")
    c.label((2.5, 1), "\\Gamma = 0", pos="above", gap=2)
