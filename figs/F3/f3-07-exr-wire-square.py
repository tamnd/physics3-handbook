"""F3, Chapter 7, fig:lsi-exr-wire-square. A square loop round a long wire, exr:lsi-wire-square.

A long straight wire with I = 5.0 A comes out of the page at the centre of a square of half side d. The field lines
of the wire are circles. Along one side the field turns and changes its size, but the sum of B . dl over a side is
mu0 I / 4 = 1.571e-6 T m, and over the whole loop mu0 I = 6.283e-6 T m (asserted by a sum along one side).
"""

import math

import numpy as np
from _f3_01 import out_of_page
from _f3_05 import line_with_arrow

from phb.figlib import HALF, figure, style

MU0, I = 1.25663706127e-6, 5.0                     # T m/A, \const{mu_0}; A
Y = np.linspace(-1, 1, 20001)
YM = (Y[1:] + Y[:-1]) / 2
SIDE = float(np.sum(MU0 * I / (2 * math.pi) * 1.0 / (1.0 + YM**2) * np.diff(Y)))
assert f"{SIDE:.3e}" == "1.571e-06" and f"{4 * SIDE:.3e}" == "6.283e-06"

ALT = ("A square loop drawn round a dot in a circle, a wire that carries a current out of the page at the centre of "
       "the square. Grey circles round the wire show the field lines. The half side d of the square is marked. "
       "Arrows on the square show the way round, anticlockwise, and arrows on the circles show the field going "
       "anticlockwise too.")


@figure("f3-07-exr-wire-square", size=(HALF, 2.2), alt=ALT)
def exr_wire_square(c):
    c.view(-1.5, 1.6, -1.45, 1.45)
    for r in (0.5, 1.0, 1.35):
        t = np.linspace(0, 2 * math.pi, 181)
        c.path(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), color="muted", width=style.CONSTR, closed=True)
        a = math.radians(115)
        p = r * np.array([math.cos(a), math.sin(a)])
        c.path([p, p + 0.12 * np.array([-math.sin(a), math.cos(a)])], color="muted", width=style.VECTOR, arrow="->")
    sq = np.array([(1, -1), (1, 1), (-1, 1), (-1, -1), (1, -1)], float)
    c.path(sq, color="accent", width=style.CURVE)
    line_with_arrow(c, np.linspace(sq[0], sq[1], 21), color="accent", width=style.CURVE, at=0.5, head=0.08)
    line_with_arrow(c, np.linspace(sq[2], sq[3], 21), color="accent", width=style.CURVE, at=0.5, head=0.08)
    out_of_page(c, (0, 0), r=0.1)
    c.label((0.1, 0.1), r"I", pos="above right", gap=1)
    c.path([(0, 0), (1, 0)], color="ink", width=style.CONSTR, dash="dashed")
    c.label((0.6, 0), r"d", pos="below", gap=2, halo=True)
