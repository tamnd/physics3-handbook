"""F3, Chapter 8, fig:ith-green-region. A region D with a hole, and the directions of its two boundaries.

The outer boundary is the closed curve x = 1.55 r(t) cos t, y = 1.05 r(t) sin t with r(t) = 1 + 0.13 cos 2t +
0.09 sin 3t, run counterclockwise (black arrows). The hole is the closed curve about (0.4, 0.05) with the radius
0.36 (1 + 0.15 cos(2t + 0.6) + 0.06 sin 3t), stretched 1.25 times along x, run clockwise (accent arrows). D, between
the two, is light grey. At one point of each boundary a short grey arrow points to the left of the direction of the
run, and it points into D in both cases (asserted by a test of the point against the two curves). By the shoelace sum
the outer curve has a positive signed area and the hole a negative one (asserted), and the area of D from its edge,
1/2 of the integral of x dy - y dx over both boundaries, agrees with a count of the points of a fine grid in D to
0.5 percent (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

T = np.linspace(0.0, 2 * math.pi, 721)
HOLE_C = np.array([0.4, 0.05])


def outer(t):
    r = 1 + 0.13 * np.cos(2 * t) + 0.09 * np.sin(3 * t)
    return np.stack([1.55 * r * np.cos(t), 1.05 * r * np.sin(t)], axis=-1)


def hole(t):
    """The edge of the hole, run clockwise as t grows."""
    s = -t
    r = 0.36 * (1 + 0.15 * np.cos(2 * s + 0.6) + 0.06 * np.sin(3 * s))
    return np.stack([HOLE_C[0] + 1.25 * r * np.cos(s), HOLE_C[1] + r * np.sin(s)], axis=-1)


OUT, HOLE = outer(T), hole(T)


def signed_area(p):
    """1/2 of the integral of x dy - y dx around the closed polyline p (the shoelace sum)."""
    x, y = p[:-1, 0], p[:-1, 1]
    xn, yn = p[1:, 0], p[1:, 1]
    return 0.5 * float(np.sum(x * yn - xn * y))


def inside(p, poly):
    """True where the points p (an array n x 2) are inside the closed polyline poly (the count of crossings of a
    ray toward +x)."""
    p = np.atleast_2d(p)
    x, y = p[:, :1], p[:, 1:]
    a, b = poly[:-1], poly[1:]
    hit = (a[:, 1] > y) != (b[:, 1] > y)
    with np.errstate(divide="ignore", invalid="ignore"):
        xs = a[:, 0] + (y - a[:, 1]) * (b[:, 0] - a[:, 0]) / (b[:, 1] - a[:, 1])
    return np.count_nonzero(hit & (xs > x), axis=1) % 2 == 1


def in_d(p):
    return inside(p, OUT) & ~inside(p, HOLE)


A_OUT, A_HOLE = signed_area(OUT), signed_area(HOLE)
assert A_OUT > 0 and A_HOLE < 0
_h = 0.01
_gx, _gy = np.meshgrid(np.arange(-2.0, 2.0, _h) + _h / 2, np.arange(-1.4, 1.4, _h) + _h / 2)
_count = sum(int(np.count_nonzero(in_d(np.stack([_gx[k], _gy[k]], axis=1)))) for k in range(len(_gy)))
assert abs((A_OUT + A_HOLE) / (_count * _h * _h) - 1) < 0.005


def left_normal(curve, t, k):
    """A point of the curve at t, and the unit vector to the left of the direction of the run there."""
    p, q = curve(np.array([t - 1e-4, t + 1e-4]))
    d = (q - p) / np.linalg.norm(q - p)
    return curve(np.array([t]))[0], np.array([-d[1], d[0]]) * k


NORMALS = [left_normal(outer, 4.9, 0.32), left_normal(hole, 2.2, 0.26)]
for p, n in NORMALS:
    assert in_d(p + n)[0]

ALT = ("A smooth closed region D, shaded light grey, with a smaller hole inside it, to the right of its centre. The "
       "outer boundary C carries black arrows that run counterclockwise. The edge of the hole carries arrows in the "
       "accent colour that run clockwise. At one point of each boundary a short grey arrow points to the left of the "
       "direction of the run, and in both cases it points into D: D is on the left of the arrows.")


def arrows_on(c, curve, ts, color):
    for t in ts:
        pts = curve(np.linspace(t - 0.06, t + 0.03, 6))
        c.path(pts, color=color, width=1.1, arrow="->")


@figure("f3-08-green-region", size=(WIDE, 2.4), alt=ALT)
def green_region(c):
    c.path(OUT, color="ink", width=style.VECTOR, closed=True, fill=tint("ink", 0.88), layer=1)
    c.path(HOLE, color="accent", width=style.VECTOR, closed=True, fill="white", layer=1)
    arrows_on(c, outer, (0.55, 2.1, 3.65, 5.3), "ink")
    arrows_on(c, hole, (0.9, 3.0, 5.0), "accent")
    for p, n in NORMALS:
        c.arrow(p, p + n, color="muted", width=style.CTRL)
    c.label((-0.85, 0.1), "D", pos="center", size="large")
    c.text(tuple(HOLE_C), "hole", pos="center", color="muted")
    c.label(outer(np.array([0.9]))[0], "C", pos="above right", gap=3)
    p, n = NORMALS[0]
    c.text(p, "$D$ on the left", pos="below", gap=4)
