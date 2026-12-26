"""E3, Chapter 7, exr:ifr-gas-cell. A Michelson, seen from above, not to scale, with a glass cell of length L and
flat windows in the arm of M2. A pump empties the cell through a tube, and a light sensor at the centre of the
fringes counts them. The beams out and back are drawn a little apart (by 2 E) so that both can be seen. The answers
of the exercise are not shown.
"""

import math

import numpy as np

from _e3_02 import glass
from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

E = 0.06
HP, TP = 0.38, 0.08         # half the length and the thickness of BS
XL = -2.0                   # the end of the laser
XM2, YM1, YSN = 2.6, 1.5, -1.45
CX0, CX1, CH = 0.75, 1.95, 0.24     # the cell: its ends and its half height
WT = 0.07                   # the thickness of a window
TAN = np.array([1.0, 1.0]) / math.sqrt(2)
NRM = np.array([1.0, -1.0]) / math.sqrt(2)
K = TP / 2 * math.sqrt(2)
assert CX1 < XM2 - 0.2 and CX0 > HP

ALT = ("A Michelson interferometer seen from above, not to scale. A laser on the left sends light to the beam "
       "splitter BS. One beam goes up to the mirror M1 and back. The other goes to the right through a glass cell of "
       "length L with flat windows, to the mirror M2, and back through the cell. A tube joins the cell to a pump "
       "below it. The returning beams go down to a light sensor at the centre of the fringes.")


@figure("e3-07-exr-gas-cell", size=(W(0.75), 2.5), alt=ALT)
def exr_gas_cell(c):
    a, b = -HP * TAN, HP * TAN
    h = TP / 2 * NRM
    pts = [a - h, b - h, b + h, a + h]
    glass(c, pts, k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    c.segment(a + h, b + h, color="ink", width=2.0)
    ph.surface(c, (XM2, -0.42), (XM2, 0.42))
    ph.surface(c, (K + 0.42, YM1), (K - 0.42, YM1))
    # the laser
    c.polygon([(XL - 0.75, E - 0.17), (XL, E - 0.17), (XL, E + 0.17), (XL - 0.75, E + 0.17)], color="ink",
              width=style.CTRL, fill="muted!45")
    c.text((XL - 0.375, E), "laser", pos="center")
    # the cell: two windows of glass and the walls, filled with the gas
    c.region([(CX0, -CH), (CX1, -CH), (CX1, CH), (CX0, CH)], color="muted", k=0.93)
    for x in (CX0, CX1 - WT):
        w = [(x, -CH), (x + WT, -CH), (x + WT, CH), (x, CH)]
        glass(c, w, k=0.6)
        c.polygon(w, color="ink", width=style.CTRL)
    c.segment((CX0, CH), (CX1, CH), color="ink", width=style.VECTOR)
    c.segment((CX0, -CH), (CX1, -CH), color="ink", width=style.VECTOR)
    # the tube and the pump
    xt = 0.5 * (CX0 + CX1)
    c.segment((xt - 0.04, -CH), (xt - 0.04, -0.85), color="ink", width=style.CTRL)
    c.segment((xt + 0.04, -CH), (xt + 0.04, -0.85), color="ink", width=style.CTRL)
    c.polygon([(xt - 0.42, -0.85), (xt + 0.42, -0.85), (xt + 0.42, -1.25), (xt - 0.42, -1.25)], color="ink",
              width=style.CTRL, fill="muted!45")
    c.text((xt, -1.05), "pump", pos="center")
    ph.dimension(c, (CX0, CH), (CX1, CH), "L", offset=0.25)
    # the sensor
    xb = -E + K
    c.polygon([(xb - 0.2, YSN - 0.16), (xb + 0.2, YSN - 0.16), (xb + 0.2, YSN), (xb - 0.2, YSN)], color="ink",
              width=style.CTRL, fill="ink")
    c.text((xb + 0.2, YSN - 0.08), "sensor", pos="right", gap=4)
    # the beams
    xo = E + K
    ray(c, (XL, E), (xo, E), at=0.55)
    ray(c, (xo, E), (XM2, E), at=0.2)
    ray(c, (XM2, -E), (xb, -E), at=0.12)
    ray(c, (xo, E), (xo, YM1), at=0.6)
    ray(c, (xb, YM1), (xb, -E), at=0.5)
    ray(c, (xb, -E), (xb, YSN), at=0.6)
    c.label(b + (0.04, 0.04), r"\mathrm{BS}", pos="right", gap=2)
    c.label((XM2, 0.42), "M_2", pos="above left", gap=2)
    c.label((K + 0.42, YM1), "M_1", pos="right", gap=4)
