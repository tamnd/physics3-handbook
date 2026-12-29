"""F4, Chapter 13, fig:var-multiplier. The drink can of least metal for 330 cm^3, found by a multiplier.

The plane of the radius r (2 to 6.4 cm) and the height h (2 to 15 cm). The contours of the area of metal
A = 2 pi r^2 + 2 pi r h at 200, 264, 340 and 420 cm^2 (the one at 264 in ink, the others grey), and the curve
pi r^2 h = 330 (accent). The best can, r = 3.745 cm, h = 7.490 cm, A = 264.4 cm^2, where grad A = lambda grad V with
lambda = 2/r = 0.534 per cm: both gradients are drawn there, in the directions they have in the drawing. The dot
on the curve at r = 3.3 cm is a can of the usual width, h = 9.65 cm and A = 268.4 cm^2.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

V = 330.0
RB = (V / (2 * math.pi)) ** (1 / 3)
HB = 2 * RB
AB = 2 * math.pi * RB ** 2 + 2 * math.pi * RB * HB
LAM = 2 / RB
assert (round(RB, 3), round(HB, 3), round(AB, 1), round(LAM, 3)) == (3.745, 7.49, 264.4, 0.534)
RU = 3.3
HU = V / (math.pi * RU ** 2)
assert round(HU, 2) == 9.65 and round(2 * math.pi * RU ** 2 + 2 * math.pi * RU * HU, 1) == 268.4
LEVELS = (200.0, 264.0, 340.0, 420.0)
SPOT = {200.0: 3.5, 264.0: 3.5, 340.0: 6.0, 420.0: 13.0}

ALT = ("A graph with the radius r of a can across, 2 to 6 centimetres, and its height h up, 2 to 15 centimetres. "
       "Four curved contour lines of the area of metal, 200, 264, 340 and 420 square centimetres, run from the "
       "upper left to the lower right. A curve of the cans that hold 330 cubic centimetres falls steeply from the "
       "top. It touches the contour 264 at r = 3.74, h = 7.49, where two arrows, the gradients of the area and of "
       "the volume, point the same way. A second dot on the curve at r = 3.3 marks a can of the usual width.")


def area(r, h):
    return 2 * math.pi * r * r + 2 * math.pi * r * h


@figure("f4-13-multiplier", size=(WIDE, 2.7), alt=ALT)
def multiplier(c):
    f = ph.Frame(c, (2, 6.4), (2, 15), box=(0, 0, 3.0, 2.4))
    f.axes("r", "h", "cm", "cm", xticks=(2, 3, 4, 5, 6), yticks=(3, 6, 9, 12, 15))
    for lev in LEVELS:
        k = lev / (2 * math.pi)
        rs = np.linspace(2, 6.4, 300)
        hs = k / rs - rs
        ok = (hs >= 2) & (hs <= 15)
        c.path(f.pts(rs[ok], hs[ok]), color="ink" if lev == 264.0 else "muted",
               width=style.VECTOR if lev == 264.0 else style.CTRL)
        h0 = SPOT[lev]
        r0 = (-h0 + math.sqrt(h0 * h0 + 4 * k)) / 2
        c.label(f(r0, h0), f"{lev:.0f}", pos="center", size="small", halo=True)
    rs = np.linspace(math.sqrt(V / (math.pi * 15)), 6.4, 300)
    c.path(f.pts(rs, V / (math.pi * rs ** 2)), color="accent", width=style.CURVE)
    p = f(RB, HB)
    ga = np.array([(4 * math.pi * RB + 2 * math.pi * HB) / f.kx, 2 * math.pi * RB / f.ky])
    gv = np.array([2 * math.pi * RB * HB / f.kx, math.pi * RB ** 2 / f.ky])
    u = ga / np.linalg.norm(ga)
    assert abs(u @ (gv / np.linalg.norm(gv)) - 1) < 1e-12
    c.arrow(p, p + 0.62 * u, color="accent", width=style.CURVE)
    c.arrow(p, p + 0.34 * u, color="ink", width=style.VECTOR)
    nrm = np.array([-u[1], u[0]])
    c.label(p + 0.62 * u, "\\nabla V", pos="above left", gap=2, color="accent", halo=True)
    c.label(p + 0.22 * u - 0.06 * nrm, "\\nabla A", pos="below right", gap=2)
    c.point(p, r=2.2)
    f.point(RU, HU, r=2.2)
