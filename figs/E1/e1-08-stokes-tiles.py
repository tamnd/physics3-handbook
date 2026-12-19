"""E1, Chapter 8, fig:bsv-stokes-tiles. (a) A surface cut into 13 square tiles, each taken counterclockwise. On the
inner edge between two tiles the two arrows point opposite ways and cancel; only the outer edge C is left.
(b) A numerical check with F = (-y^3, x^3) on the unit square: the circulation round the edge, summed over 4000 steps
on each side, is 2, and the midpoint sum of the curl 3x^2 + 3y^2 over N x N tiles is 2 - h^2/2 with h = 1/N (assert).
The points go to the line of the circulation as N grows."""

import numpy as np
from _e1_02 import Frame

from phb.figlib import FULL, figure, style


def F(x, y):
    return np.array([-y**3, x**3])


s = np.linspace(0, 1, 4001)
m = 0.5 * (s[1:] + s[:-1])
ds = np.diff(s)
CIRC = float(np.sum(F(m, 0 * m)[0] * ds) + np.sum(F(0 * m + 1, m)[1] * ds) - np.sum(F(m, 0 * m + 1)[0] * ds)
             - np.sum(F(0 * m, m)[1] * ds))
assert abs(CIRC - 2) < 1e-6, CIRC
NS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
SUMS = []
for n in NS:
    h = 1.0 / n
    c = (np.arange(n) + 0.5) * h
    X, Y = np.meshgrid(c, c)
    SUMS.append(float(np.sum(3 * X**2 + 3 * Y**2) * h * h))
    assert abs(SUMS[-1] - (2 - h * h / 2)) < 1e-12
CELLS = [(i, j) for i in range(5) for j in range(3) if (i, j) not in ((0, 2), (4, 0))]
EDGE = [(0, 0), (4, 0), (4, 1), (5, 1), (5, 3), (1, 3), (1, 2), (0, 2)]

ALT = ("(a) A surface made of 13 small squares, each with a small counterclockwise arrow inside it. The outer edge C "
       "is drawn thick with arrows counterclockwise. On one inner edge two small arrows point in opposite directions. "
       "(b) A graph of the sum of the curl over the tiles against the number of tiles on a side, on a log scale from "
       "1 to 32. The points rise from 1.5 toward a dashed line at 2, the circulation round C.")


@figure("e1-08-stokes-tiles", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def stokes(a, b):
    a.view(-0.4, 5.4, -0.5, 3.5)
    for i, j in CELLS:
        a.path([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], color="muted", width=style.CTRL, closed=True)
        a.arc((i + 0.5, j + 0.5), 0.22, 30, 300, color="ink", width=style.CTRL, arrow="->")
    a.path(EDGE, color="accent", width=style.CURVE, closed=True)
    for k in range(len(EDGE)):
        p, q = np.array(EDGE[k], float), np.array(EDGE[(k + 1) % len(EDGE)], float)
        if np.linalg.norm(q - p) >= 2:
            mm, d = 0.5 * (p + q), (q - p) / np.linalg.norm(q - p)
            a.arrow(mm - 0.15 * d, mm + 0.15 * d, color="accent", width=style.CURVE)
    a.arrow((2.9, 1.3), (2.9, 1.7), color="accent", width=style.VECTOR)
    a.arrow((3.1, 1.7), (3.1, 1.3), color="accent", width=style.VECTOR)
    a.label((5.0, 3.0), "C", pos="above right", color="accent", gap=2)
    a.caption = "inner edges cancel"

    f = Frame(b, (1, 40), (1.4, 2.1), (0, 0, 3.0, 2.0), logx=True)
    f.axes(r"N", r"\sum (\nabla\times\mathbf{F})_z\,\Delta A", xticks=(1, 2, 4, 8, 16, 32), yticks=(1.5, 2.0), grid=False)
    f.hline(2.0, color="accent", width=style.CTRL, dash="dashed")
    for n, v in zip(NS, SUMS):
        f.mark(n, v)
    b.text(f(1.2, 2.0), "circulation round C", pos="above right", size="small", gap=2)
    b.caption = r"the curl summed over $N \times N$ tiles"
