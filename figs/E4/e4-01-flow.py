"""E4, Chapter 1, fig:bnd-flow. One family of curves, two problems.

Units with the radius a = 1, U = 1 and E0 = 1, on the box -3.2 <= x <= 3.2, -2.2 <= y <= 2.2. (a) The ideal flow
past a cylinder of eq:anf-cylinder, the complex potential z + 1/z: streamlines y (1 - 1/r^2) = k (ink) at
k = +-0.3, ..., +-2.1 and 0, with arrows to the right; the wall r = 1 is the streamline k = 0. (b) The same curves
turned by 90 degrees, x (1 - 1/r^2) = const, are the equipotentials of the bare tin of eq:bnd-cyl-conductor (muted),
V = -x (1 - 1/r^2); the lines of current y (1 + 1/r^2) = k (ink) end on the tin. Asserted: the speed at the top of
the wall is 2, the field at the front and back of the tin is 2, and the turned streamline function equals -V.
"""

import math

import numpy as np

from _e4_01 import keep
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BOX = (-3.2, 3.2, -2.2, 2.2)
KLEV = [0.3 * k for k in range(-7, 8) if k != 0]
VLEV = [0.5 * k for k in range(-6, 7)]


def stream(x, y):
    r2 = x * x + y * y
    return y * (1 - 1 / r2) if r2 > 1e-9 else 0.0


def v_tin(x, y):
    r2 = x * x + y * y
    return -x * (1 - 1 / r2) if r2 > 1e-9 else 0.0


def cur_tin(x, y):
    r2 = x * x + y * y
    return y * (1 + 1 / r2) if r2 > 1e-9 else 0.0


H = 1e-6
R = 1 + 1e-5
assert abs((stream(0, R + H) - stream(0, R - H)) / (2 * H) - 2) < 1e-3
assert abs((v_tin(-R + H, 0) - v_tin(-R - H, 0)) / (2 * H) + 2) < 1e-3
for x, y in ((1.3, 0.4), (-2.0, 1.1), (0.5, -1.7)):
    assert abs(stream(-y, x) + v_tin(x, y)) < 1e-12


def outside(x, y):
    return x * x + y * y > 1.0


def arrows(c, p, at=-2.6):
    i = int(np.argmin(np.abs(p[:, 0] - at)))
    if 0 < i < len(p) - 2 and abs(p[i, 0] - at) < 0.1:
        j = i + 1 if p[i + 1, 0] > p[i, 0] else i - 1
        d = p[j] - p[i]
        c.arrow(p[i], p[i] + 0.05 * d / np.hypot(*d), color="ink", width=style.VECTOR)


ALT = ("Two views of the same family of curves round a disc. (a) Streamlines of a flow from left to right bend "
       "round a light disc, crowding over its top and under its bottom, marked 2 U; the line through the centre "
       "splits at the front and joins at the back. (b) The same curves turned a quarter turn are now grey "
       "equipotentials round a dark disc, the bare tin, crowding at its front and back; dark lines of current "
       "with arrows run from left to right and end on the tin at its front and leave from its back, marked 2 E0.")


@figure("e4-01-flow", size=(FULL, 1.75), panels=2, alt=ALT)
def flow(a, b):
    a.view(*BOX)
    for k in KLEV:
        for p in keep(ph.contour(stream, BOX, k, n=200), outside):
            a.path(p, color="ink", width=style.VECTOR)
            arrows(a, p)
    a.segment((-3.2, 0.0), (-1.0, 0.0), color="ink", width=style.VECTOR)
    a.segment((1.0, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.85))
    a.label((0.0, 1.0), "2U", pos="above", halo=True)
    a.label((0.0, -1.0), "2U", pos="below", halo=True)
    a.caption = "flow past a wall"

    b.view(*BOX)
    for lev in VLEV:
        for p in keep(ph.contour(v_tin, BOX, lev, n=200), outside):
            b.path(p, color="muted", width=style.GRID)
    for k in KLEV:
        for p in keep(ph.contour(cur_tin, BOX, k, n=200), outside):
            b.path(p, color="ink", width=style.VECTOR)
            arrows(b, p)
    b.segment((-3.2, 0.0), (-1.0, 0.0), color="ink", width=style.VECTOR)
    b.segment((1.0, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
    b.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.6))
    b.label((-1.0, 0.0), "2E_0", pos="above left", halo=True)
    b.label((1.0, 0.0), "2E_0", pos="above right", halo=True)
    b.caption = "current round a tin"
