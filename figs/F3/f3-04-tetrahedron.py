"""F3, Chapter 4, fig:mul-tetrahedron. The tetrahedron x + y + z <= a, a column in it, and its centre of mass.

The corners are (0,0,0), (a,0,0), (0,a,0) and (0,0,a), with a = 1. The slanted face is a light grey glass, so that the
column at fixed x = 0.15a and y = 0.5a (accent, 0.07a wide) shows from the floor to the face, z = a - x - y = 0.35a.
The floor edge is the line y = a - x (dashed). The volume a^3/6 and the moment a^4/24 of z are sums of columns, done
by Gauss-Legendre quadrature of the limits of the text (asserted), so z_cm = a/4, and the centre of mass is the dot at
(a/4, a/4, a/4). The camera is the one of chapter 1: x toward the lower left, y to the right, z up.
"""

import numpy as np

from phb.figlib import figure, style, tint

A = 1.0
XC, YC, W = 0.15, 0.5, 0.07                          # the foot and the width of the column


def gauss(n=12):
    x, w = np.polynomial.legendre.leggauss(n)
    return (x + 1) / 2, w / 2


def integral(f):
    """The integral of f(x, y, z) over the tetrahedron, in the order z, y, x of the text."""
    t, w = gauss()
    total = 0.0
    for tx, wx in zip(t, w):
        x = A * tx
        for ty, wy in zip(t, w):
            y = (A - x) * ty
            zs = (A - x - y) * t
            total += A * wx * (A - x) * wy * (A - x - y) * float(np.sum(w * f(x, y, zs)))
    return total


VOL = integral(lambda x, y, z: np.ones_like(z))
MZ = integral(lambda x, y, z: z)
assert abs(VOL - A ** 3 / 6) < 1e-12 and abs(MZ - A ** 4 / 24) < 1e-12 and abs(MZ / VOL - A / 4) < 1e-12
assert XC + YC + W * 2 < A

ALT = ("Three axes in space, x toward the lower left, y to the right and z up. A tetrahedron fills the corner between "
       "them: its corners are the origin and the points a on each axis. Its slanted face is light grey and see "
       "through. Its edge on the floor, from a on the x axis to a on the y axis, is dashed and labelled y = a minus "
       "x. Inside, a thin upright column in the accent stands on the floor and reaches up to the slanted face. A dot "
       "inside the tetrahedron marks the centre of mass at a over 4, a over 4, a over 4. A label gives the volume a "
       "cubed over 6.")


@figure("f3-04-tetrahedron", size=(3.7, 2.9), view=(35, 22), alt=ALT)
def tetrahedron(c):
    o, X, Y, Z = np.zeros(3), np.array([A, 0, 0]), np.array([0, A, 0]), np.array([0, 0, A])
    c.path([o, X, Y], color=None, closed=True, fill=tint("muted", 0.82), layer=0)
    c.path([o, Y, Z], color=None, closed=True, fill=tint("muted", 0.9), layer=0)
    c.path([o, Z, X], color=None, closed=True, fill=tint("muted", 0.94), layer=0)
    for v, name, pos in ((1.45 * X, "x", "below left"), (1.35 * Y, "y", "right"), (1.3 * Z, "z", "above")):
        c.path([o, v], color="ink", width=style.AXIS, arrow="->")
        c.label(v, name, pos=pos, gap=1.5)
    x0, x1, y0, y1 = XC, XC + W, YC, YC + W
    top = lambda x, y: A - x - y
    for f in ([(x1, y0, 0), (x1, y1, 0), (x1, y1, top(x1, y1)), (x1, y0, top(x1, y0))],
              [(x0, y1, 0), (x1, y1, 0), (x1, y1, top(x1, y1)), (x0, y1, top(x0, y1))],
              [(x0, y0, top(x0, y0)), (x1, y0, top(x1, y0)), (x1, y1, top(x1, y1)), (x0, y1, top(x0, y1))]):
        c.polygon(f, fill=tint("accent", 0.3), color="accent", width=style.CTRL, layer=1)
    c.path([X, Y, Z], color=None, closed=True, fill="white", opacity=0.3, layer=1)
    c.path([X, Z, Y], color="ink", width=style.VECTOR)
    c.path([X, Y], color="ink", width=style.VECTOR, dash="dashed")
    for v, pos in ((X, "left"), (Y, "below"), (Z, "right")):
        c.label(v, "a", pos=pos, gap=2.5)
    c.label((X + Y) / 2 + (0.06, 0.06, 0), "y = a - x", pos="below right", gap=2)
    c.point((A / 4, A / 4, A / 4), r=2.0)
    c.label((A / 4, A / 4, A / 4), "\\bigl(\\tfrac{a}{4}, \\tfrac{a}{4}, \\tfrac{a}{4}\\bigr)", pos="left", gap=3)
    c.text((0.05, 0.62, 0.62), "volume $a^3/6$", pos="above right")
