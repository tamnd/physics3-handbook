"""E4, Chapter 1, fig:bnd-opening. A round body in the tray, in a field E0 from left to right, seen from above.

Units with E0 = 1 and the radius a = 1, on the box -3.2 <= x <= 3.2, -2.2 <= y <= 2.2. (a) The bare tin, a conductor:
V = -x (1 - 1/r^2) (sec:bnd-cylinders), and the lines of current are the curves y (1 + 1/r^2) = k, which end on the
tin. (b) The taped tin, an insulator: V = -x (1 + 1/r^2), and the lines of current y (1 - 1/r^2) = k go round it.
Equipotentials (muted) at V = 0, +-0.5, ..., +-3; lines of current (ink) at k = +-0.3, +-0.6, ..., +-2.1, with arrows to
the right. Asserted: the field at the surface is 2 at the front and back of the conductor and 0 at its sides, and 2 at
the sides of the insulator and 0 at its front, by finite differences.
"""

import math

import numpy as np

from _e4_01 import keep
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BOX = (-3.2, 3.2, -2.2, 2.2)
VLEV = [0.5 * k for k in range(-6, 7)]
KLEV = [0.3 * k for k in range(-7, 8) if k != 0]


def v_cond(x, y):
    r2 = x * x + y * y
    return -x * (1 - 1 / r2) if r2 > 1e-9 else 0.0


def v_ins(x, y):
    r2 = x * x + y * y
    return -x * (1 + 1 / r2) if r2 > 1e-9 else 0.0


def s_cond(x, y):
    r2 = x * x + y * y
    return y * (1 + 1 / r2) if r2 > 1e-9 else 0.0


def s_ins(x, y):
    r2 = x * x + y * y
    return y * (1 - 1 / r2) if r2 > 1e-9 else 0.0


def efield(v, x, y, h=1e-6):
    return math.hypot((v(x + h, y) - v(x - h, y)) / (2 * h), (v(x, y + h) - v(x, y - h)) / (2 * h))


R = 1.0 + 1e-4
assert abs(efield(v_cond, -R, 0) - 2) < 1e-3 and abs(efield(v_cond, R, 0) - 2) < 1e-3
assert efield(v_cond, 0, R) < 1e-3
assert abs(efield(v_ins, 0, R) - 2) < 1e-3 and efield(v_ins, -R, 0) < 1e-3


def outside(x, y):
    return x * x + y * y > 1.0


def draw(c, v, s, conductor):
    c.view(*BOX)
    for lev in VLEV:
        for p in keep(ph.contour(v, BOX, lev, n=200), outside):
            c.path(p, color="muted", width=style.GRID)
    for k in KLEV:
        for p in keep(ph.contour(s, BOX, k, n=200), outside):
            c.path(p, color="ink", width=style.VECTOR)
            i = int(np.argmin(np.abs(p[:, 0] + 2.6)))
            if 0 < i < len(p) - 2 and abs(p[i, 0] + 2.6) < 0.1:
                j = i + 1 if p[i + 1, 0] > p[i, 0] else i - 1
                d = p[j] - p[i]
                c.arrow(p[i], p[i] + 0.05 * d / np.hypot(*d), color="ink", width=style.VECTOR)
    if conductor:
        c.segment((-3.2, 0.0), (-1.0, 0.0), color="ink", width=style.VECTOR)
        c.segment((1.0, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
        c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.6))
        c.label((-1.0, 0.0), "2E_0", pos="above left", halo=True)
        c.label((1.0, 0.0), "2E_0", pos="above right", halo=True)
        c.label((0.0, 1.0), "0", pos="above", halo=True)
    else:
        c.segment((-3.2, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
        c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.85))
        c.label((0.0, 1.0), "2E_0", pos="above", halo=True)
        c.label((0.0, -1.0), "2E_0", pos="below", halo=True)
        c.label((-1.0, 0.0), "0", pos="above left", halo=True)


ALT = ("Two views from above of a round body in a field that runs from left to right, with grey equipotentials "
       "and dark lines of current with arrows. (a) The bare tin, a dark disc: the lines of current bend toward it "
       "and end on its left side, and leave from its right side; the equipotentials crowd at the front and the "
       "back, marked 2 E0, and the sides are marked 0. (b) The taped tin, a light disc: the lines of current bend "
       "round it and crowd past its top and bottom, marked 2 E0; the equipotentials meet the disc at right angles, "
       "and its front is marked 0.")


@figure("e4-01-opening", size=(FULL, 1.75), panels=2, alt=ALT)
def opening(a, b):
    draw(a, v_cond, s_cond, True)
    a.caption = "bare tin"
    draw(b, v_ins, s_ins, False)
    b.caption = "taped tin or bottle"
