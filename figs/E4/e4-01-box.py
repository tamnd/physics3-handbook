"""E4, Chapter 1, fig:bnd-box. A cube with one face at V0: the series and its first term.

Units with a = 1 and V0 = 1. eq:bnd-box summed over odd n, m up to 79 (box_series of _e4_01). (a) The cut y = 1/2:
equipotentials 0.1 to 0.9, x across and z up, the hot face z = 1 on top. The grid is computed once with numpy and
the contour reads it at its own nodes. (b) The potential on the axis x = y = 1/2 against z: the sum (ink) and the
first term (16/pi^2) sinh(sqrt2 pi z)/sinh(sqrt2 pi) (dashed). Asserted: the sum at the centre is 1/6 to 1e-3 and
the first term 0.1738 to 1e-4.
"""

import math

import numpy as np

from _e4_01 import box_series
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 120
XS = np.linspace(0.0, 1.0, N + 1)
GX, GZ = np.meshgrid(XS, XS)
GRID = box_series(GX, 0.5, GZ)
GRID[-1, 1:-1] = 1.0
GRID[-1, 0] = GRID[-1, -1] = 0.0


def cut(x, z):
    return GRID[int(round(z * N)), int(round(x * N))]


G1 = math.sqrt(2) * math.pi


def first(z):
    return 16 / math.pi ** 2 * math.sinh(G1 * z) / math.sinh(G1)


def axis(z):
    return float(box_series(0.5, 0.5, z))


assert abs(axis(0.5) - 1 / 6) < 1e-3
assert abs(first(0.5) - 0.1738) < 1e-4

ALT = ("(a) A square, the cut through the middle of the cube, with a thick top edge at V0 and grounded sides. "
       "Nine equipotentials from 0.1 to 0.9 are nested under the top edge: the high ones hug the top and bend down "
       "into the corners, the low ones sag to the middle and lower. (b) The potential on the axis against height "
       "from 0 to 1. The ink curve, the full sum, rises from 0 to 1. The dashed first term lies close to it in "
       "the lower half and passes 1 near the top. Two dots at height one half mark one sixth and 0.1738.")


@figure("e4-01-box", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def box(a, b):
    a.view(-0.25, 1.25, -0.15, 1.2)
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
    for k in range(1, 10):
        for p in ph.contour(cut, (0.0, 1.0, 0.0, 1.0), k / 10, n=N):
            a.path(p, color="ink", width=style.VECTOR)
    a.path([(0, 1), (0, 0), (1, 0), (1, 1)], color="ink", width=style.CURVE)
    a.segment((0, 1), (1, 1), color="accent", width=style.CURVE * 2)
    a.label((0.5, 1.0), "V_0", pos="above", color="accent")
    a.label((0.0, 0.5), "0", pos="left")
    a.label((1.0, 0.5), "0", pos="right")
    a.label((0.5, 0.0), "0", pos="below")
    a.caption = "the cut through the middle"

    f = ph.Frame(b, (0.0, 1.0), (0.0, 1.1), box=(0, 0, 2.4, 1.8))
    f.axes("z/a", "V/V_0", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], grid=False)
    f.curve(axis, 0.0, 1.0, color="ink", n=200)
    f.curve(first, 0.0, 0.9, color="ink", dash="dashed", n=200)
    f.point(0.5, 1 / 6, color="accent")
    f.point(0.5, first(0.5), color="accent")
    b.caption = "the axis"
