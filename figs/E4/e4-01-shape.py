"""E4, Chapter 1, fig:bnd-shape. The field at the tip of a conducting body in a uniform field.

(a) Units with E0 = 1: a conducting elliptic cylinder with a_x = 1.5 and a_y = 0.5 along the field. By the map
z = zeta + k/zeta with R = (a_x + a_y)/2 = 1 and k = R (a_x - a_y)/2 = 0.5 (exr:bnd-ellipse), the complex potential
is F = -(zeta - R^2/zeta), zeta = (z + sqrt(z^2 - 4k))/2 on the branch with |zeta| >= R. Equipotentials Re F (muted)
at 0, +-0.5, ..., +-3 and lines of the field Im F (ink) at +-0.3, ..., +-1.8, on the box -3.2..3.2 by -2..2.
Asserted: the field at the tip is 1 + a_x/a_y = 4 and V = 0 on the ellipse.
(b) The factor at the tip against the ratio of the axes from 1 to 10: the elliptic cylinder 1 + a_x/a_y (ink) and
the prolate spheroid along its axis, 1/n_z with n_z = (1 - e^2)/e^3 (artanh e - e), e^2 = 1 - (b/c)^2 (accent).
Dots at the ratio 1: 2 and 3. Asserted: 5.76, 9.20, 17.91 and 49.30 at 2, 3, 5 and 10.
"""

import cmath
import math

import numpy as np

from _e4_01 import keep
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

AX, AY = 1.5, 0.5
RR = (AX + AY) / 2
KK = RR * (AX - AY) / 2
BOX = (-3.2, 3.2, -2.0, 2.0)


def zeta(x, y):
    z = complex(x, y)
    w = cmath.sqrt(z * z - 4 * KK)
    z1, z2 = (z + w) / 2, (z - w) / 2
    return z1 if abs(z1) >= abs(z2) else z2


def cpot(x, y):
    s = zeta(x, y)
    return -(s - RR * RR / s)


def inside(x, y):
    return (x / AX) ** 2 + (y / AY) ** 2 < 1.0


def vre(x, y):
    return 0.0 if inside(x, y) else cpot(x, y).real


def vim(x, y):
    return 0.0 if inside(x, y) else cpot(x, y).imag


def spheroid(r):
    if r == 1:
        return 3.0
    e = math.sqrt(1 - 1 / r ** 2)
    return 1 / ((1 - e * e) / e ** 3 * (math.atanh(e) - e))


H = 1e-6
TIP = AX + 1e-5
assert abs((vre(TIP + H, 0) - vre(TIP - H, 0)) / (2 * H) + 4) < 1e-3
for t in np.linspace(0.1, 3.0, 7):
    assert abs(cpot(1.0000001 * AX * math.cos(t), 1.0000001 * AY * math.sin(t)).real) < 1e-5
for r, want in ((2, 5.76), (3, 9.20), (5, 17.91), (10, 49.30)):
    assert abs(spheroid(r) - want) < 0.006


def outside(x, y):
    return not inside(x, y)


ALT = ("(a) A flat dark ellipse, three times as long as it is wide, lies along a field that runs from left to "
       "right. Grey equipotentials crowd at its two pointed ends, marked 4 E0, and are spread at its long sides; "
       "dark lines of the field end on it, most of them near the ends. (b) The factor at the tip against the ratio "
       "of the axes from 1 to 10. A straight ink line rises from 2 to 11. An accent curve for the spheroid starts "
       "at 3 and bends upward, to about 49 at 10. Dots mark 2 and 3 at the ratio 1.")


@figure("e4-01-shape", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def shape(a, b):
    a.view(*BOX)
    for lev in [0.5 * k for k in range(-6, 7)]:
        for p in keep(ph.contour(vre, BOX, lev, n=220), outside):
            a.path(p, color="muted", width=style.GRID)
    for lev in [0.3 * k for k in range(-6, 7) if k != 0]:
        for p in keep(ph.contour(vim, BOX, lev, n=220), outside):
            a.path(p, color="ink", width=style.VECTOR)
    a.segment((-3.2, 0.0), (-AX, 0.0), color="ink", width=style.VECTOR)
    a.segment((AX, 0.0), (3.2, 0.0), color="ink", width=style.VECTOR)
    ell = [(AX * math.cos(t), AY * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
    a.polygon(ell, fill=tint("ink", 0.6), color="ink", width=style.CURVE)
    a.label((-AX, 0.0), "4E_0", pos="above left", halo=True)
    a.label((AX, 0.0), "4E_0", pos="above right", halo=True)
    a.caption = "an ellipse, 3 to 1"

    f = ph.Frame(b, (1.0, 10.0), (0.0, 50.0), box=(0, 0, 2.6, 2.0))
    f.axes("a_x/a_y,\\ c/b", "E_\\mathrm{tip}/E_0", "", "", xticks=[1, 4, 7, 10], yticks=[0, 10, 20, 30, 40, 50],
           grid=False)
    f.curve(lambda r: 1 + r, color="ink")
    f.curve(spheroid, color="accent", n=300)
    f.point(1, 2, color="ink")
    f.point(1, 3, color="accent")
    b.label(f(10, 11), "1 + a_x/a_y", pos="above left", size="footnotesize")
    b.label(f(8, spheroid(8)), "1/n_z", pos="left", color="accent", size="footnotesize")
    b.caption = "factor at the tip"
