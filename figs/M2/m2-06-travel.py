"""M2, Chapter 6, fig:weq-travel. y = f(x - vt) is the shape f moved to the right by vt; y = g(x + vt) moves left.

Three rows each, at t = 0, t_1 and t_2 = 2 t_1. The shape is a lopsided bump, so that the reader sees that it keeps its
shape: f(u) = exp(-u^2) (1 + 0.6 tanh(2u)) / 1.3, and g is the mirror image of f.
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("(a) Three copies of a lopsided bump in three rows, for three times growing downward. Each copy is the one "
       "above it moved to the right by the same distance, v t 1, with no change of shape. A dashed line joins the "
       "crests. (b) The same for a bump that moves to the left.")

ROW, SH = 0.85, 1.3


def f(u):
    u = np.asarray(u, float)
    return np.exp(-u ** 2) * (1 + 0.6 * np.tanh(2 * u)) / 1.3


def draw(c, sign, start):
    xs = np.linspace(-0.3, 4.3, 300)
    crests = []
    for i in range(3):
        y0 = -i * ROW
        x0 = start + sign * SH * i
        c.segment((-0.3, y0), (4.3, y0), color="muted", width=style.CONSTR)
        c.path([(x, y0 + 0.6 * float(f(sign * (x - x0)))) for x in xs], color="ink", width=1.4)
        u = np.linspace(-2, 2, 2001)
        um = u[np.argmax(f(u))]
        crests.append((x0 + sign * um, y0 + 0.6 * float(f(um))))
        c.label((-0.4, y0), ("t = 0", "t = t_1", "t = 2t_1")[i], pos="left")
    c.path(crests, color="muted", width=style.CTRL, dash="dashed")
    y = -2 * ROW - 0.2
    c.arrow((start, y), (start + sign * SH, y), color="ink")
    c.label((start + sign * SH / 2, y), "vt_1", pos="below")
    c.view(-1.6, 4.4, -2 * ROW - 0.55, 0.75)


@figure("m2-06-travel", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def travel(a, b):
    draw(a, 1, 0.8)
    a.caption = "the shape $f(x - vt)$"
    draw(b, -1, 3.5)
    b.caption = "the shape $g(x + vt)$"
