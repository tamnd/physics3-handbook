"""E4, Chapter 1, fig:bnd-exr-ellipse. The map of exr:bnd-ellipse.

Units with R = 1 and E0 = 1. (a) The plane of zeta on the box -3..3 by -2..2: the circle |zeta| = 1 (ink, tinted)
and the equipotentials Re F (muted) of F = -(zeta - 1/zeta) at 0, +-0.5, ..., +-3; dots at zeta = +-1. (b) The
plane of z after the map z = zeta + k/zeta with k = 1/2: the circle becomes the ellipse a_x = R + k/R = 1.5,
a_y = R - k/R = 0.5, and the same values of F, with zeta = (z + sqrt(z^2 - 4k))/2 on the branch |zeta| >= 1, give
the equipotentials round it; dots at z = +-1.5. Asserted: a_x/a_y = 3, the map sends +-1 to +-1.5, and each
equipotential of (b) maps back onto the one of (a) with the same value.
"""

import cmath
import math

import numpy as np

from _e4_01 import keep
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

KK = 0.5
AX, AY = 1 + KK, 1 - KK
BOX = (-3.0, 3.0, -2.0, 2.0)
LEV = [0.5 * k for k in range(-6, 7)]


def joukowski(s):
    return s + KK / s


def zeta(x, y):
    z = complex(x, y)
    w = cmath.sqrt(z * z - 4 * KK)
    z1, z2 = (z + w) / 2, (z - w) / 2
    return z1 if abs(z1) >= abs(z2) else z2


def f_zeta(x, y):
    s = complex(x, y)
    return 0.0 if abs(s) < 1 else -(s - 1 / s).real


def f_z(x, y):
    if (x / AX) ** 2 + (y / AY) ** 2 < 1:
        return 0.0
    s = zeta(x, y)
    return -(s - 1 / s).real


assert abs(AX / AY - 3) < 1e-12
assert abs(joukowski(1) - AX) < 1e-12 and abs(joukowski(-1) + AX) < 1e-12
for x, y in ((1.7, 0.4), (-0.9, 1.3), (0.3, -1.8), (2.4, 1.1)):
    w = joukowski(complex(x, y))
    assert abs(f_z(w.real, w.imag) - f_zeta(x, y)) < 1e-9


def out_circle(x, y):
    return x * x + y * y > 1.0


def out_ellipse(x, y):
    return (x / AX) ** 2 + (y / AY) ** 2 > 1.0


ALT = ("(a) A dark disc in the plane of zeta with grey equipotentials round it, crowding at its left and right "
       "edges, where two dots mark zeta equal to plus and minus R. (b) The same picture after the map: the disc is "
       "now a flat ellipse three times as long as it is wide, the equipotentials crowd at its two pointed ends, "
       "and the two dots sit at the tips.")


@figure("e4-01-exr-ellipse", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def ellipse(a, b):
    for c, fun, outside, shape, tip, name in (
            (a, f_zeta, out_circle, (1.0, 1.0), 1.0, "before the map"),
            (b, f_z, out_ellipse, (AX, AY), AX, "after the map")):
        c.view(*BOX)
        for lev in LEV:
            for p in keep(ph.contour(fun, BOX, lev, n=220), outside):
                c.path(p, color="muted", width=style.GRID)
        pts = [(shape[0] * math.cos(t), shape[1] * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
        c.polygon(pts, fill=tint("ink", 0.6), color="ink", width=style.CURVE)
        c.point((-tip, 0.0), color="accent")
        c.point((tip, 0.0), color="accent")
        c.caption = name
    a.label((1.0, 0.0), "R", pos="above right", halo=True)
    a.label((-1.0, 0.0), "-R", pos="above left", halo=True)
    b.label((AX, 0.0), "a_x", pos="above right", halo=True)
    b.label((-AX, 0.0), "-a_x", pos="above left", halo=True)
