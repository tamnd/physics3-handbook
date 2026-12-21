"""F3, Chapter 7, fig:lsi-exr-shear. The flow near a river bank of exr:lsi-shear.

The water moves along x with the speed v = k y, which grows from 0 at the bank y = 0 (k = 0.20 /s). The square loop of
side 2.0 m stands on the bank, anticlockwise. The arrows have the length 1.8 v in the units of the drawing (m). The
circulation is -k (2.0 m)^2 = -0.80 m^2/s: the top side alone counts (asserted with the line integrals of the sides).
"""

import numpy as np
from _f3_05 import line_with_arrow
from _f3_07 import line_integral

from phb.figlib import HALF, figure, style

K, S = 0.20, 2.0


def v(x, y):
    return np.array([K * y, 0.0])


def seg(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    return (lambda t: p + t * (q - p)), (lambda t: q - p)


LOOP = [(0, 0), (S, 0), (S, S), (0, S), (0, 0)]
SIDES = [line_integral(v, *seg(LOOP[k], LOOP[k + 1])) for k in range(4)]
assert np.allclose(SIDES, [0, 0, -0.8, 0]) and round(sum(SIDES), 2) == -0.80

ALT = ("A river bank along the bottom of the drawing, with water that flows to the right above it. The arrows of the "
       "flow are short near the bank and longer away from it. A square loop of side 2.0 metres stands on the bank, "
       "with an arrow that shows the way round, anticlockwise.")


@figure("f3-07-exr-shear", size=(HALF, 2.0), alt=ALT)
def exr_shear(c):
    c.view(-1.2, 3.4, -0.4, 2.9)
    c.path([(-1.2, 0), (3.4, 0)], color="ink", width=style.CURVE)
    for x in np.arange(-1.2, 3.4, 0.25):
        c.path([(x, 0), (x - 0.15, -0.18)], color="ink", width=style.CONSTR)
    for y in (0.5, 1.0, 1.5, 2.0, 2.5):
        for x in (-1.1, 2.35):
            c.path([(x, y), (x + 0.9 * K * y * 2.0, y)], color="muted", width=style.VECTOR, arrow="->")
    c.path(LOOP, color="accent", width=style.CURVE)
    line_with_arrow(c, np.linspace((S, 0), (S, S), 21), color="accent", width=style.CURVE, at=0.5, head=0.08)
    line_with_arrow(c, np.linspace((S, S), (0, S), 21), color="accent", width=style.CURVE, at=0.5, head=0.08)
    c.label((S / 2, S), r"2.0\,\mathrm{m}", pos="above", gap=3, halo=True)
    c.label((-1.1, 2.5), r"\mathbf{v}", pos="above", gap=2)
    c.text((1.0, -0.2), "bank", pos="below", size="footnotesize")
