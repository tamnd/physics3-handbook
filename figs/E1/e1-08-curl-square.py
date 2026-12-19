"""E1, Chapter 8, fig:bsv-curl-square. A small square in the xy plane, taken counterclockwise, in the field
F = (0.3 + 0.5 y, 0), whose x part grows with y. The circulation round the square, summed side by side, is
F_x(bottom) dx - F_x(top) dx = -(dF_x/dy) dx dy = -0.5 (assert), so a paddle wheel at the square turns clockwise."""

import numpy as np
from _e1_08 import paddle

from phb.figlib import WIDE, figure, style


def fx(y):
    return 0.3 + 0.5 * y


CIRC = fx(0.0) * 1.0 + 1.0 * 0.0 - fx(1.0) * 1.0 - 0.0
assert abs(CIRC - (-0.5)) < 1e-12

ALT = ("A square with its lower left corner at the point (x, y) and sides dx and dy, with arrows counterclockwise "
       "round it. Horizontal arrows of the field F to the right lie in rows; they grow longer upward. The bottom "
       "side is marked F_x(x, y) dx and the top side minus F_x(x, y + dy) dx. A small paddle wheel at the centre "
       "has a curved arrow clockwise.")


@figure("e1-08-curl-square", size=(WIDE, 2.2), alt=ALT)
def curlsq(c):
    c.view(-1.3, 2.6, -0.55, 1.65)
    for y in (-0.3, 0.2, 0.8, 1.3):
        for x in (-1.1, 1.5):
            L = 1.1 * fx(y)
            c.arrow((x, y), (x + L, y), color="accent", width=style.CTRL)
    c.label((1.5 + 1.1 * fx(1.3), 1.3), r"\mathbf{F}", pos="right", color="accent", gap=2)
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    c.path(sq, color="ink", width=style.CURVE, closed=True)
    for p, q in ((sq[0], sq[1]), (sq[1], sq[2]), (sq[2], sq[3]), (sq[3], sq[0])):
        p, q = np.array(p, float), np.array(q, float)
        m, d = 0.5 * (p + q), q - p
        c.arrow(m - 0.08 * d, m + 0.1 * d, color="ink", width=style.CURVE)
    c.point((0, 0), r"(x, y)", pos="below left")
    c.label((0.5, 0.0), r"F_x(x, y)\,\mathrm{d}x", pos="below", gap=4)
    c.label((0.5, 1.0), r"-F_x(x, y + \mathrm{d}y)\,\mathrm{d}x", pos="above", gap=4)
    c.label((1.0, 0.5), r"\mathrm{d}y", pos="right", gap=4)
    c.label((0.25, 0.0), r"\mathrm{d}x", pos="above", gap=2, size="small")
    paddle(c, (0.5, 0.5), r=0.16, turn=20, spin=-1)
