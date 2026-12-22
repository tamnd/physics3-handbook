"""F3, Chapter 11, fig:eig-mode-split. Start C split into the two normal coordinates.

The carts of ex:eig-carts (m = 0.50 kg, k = 20 N/m; omega1 = 6.32 and omega2 = 10.95 rad/s), started at x = (1, 0) cm.
With the unit mode vectors e1 = (1, 1)/sqrt 2 and e2 = (1, -1)/sqrt 2, the normal coordinates are q1 = e1 . x and
q2 = e2 . x, so q1 = 0.707 cos omega1 t and q2 = 0.707 cos omega2 t in centimetres (asserted: q1(0) = q2(0) = 0.71).
(a) The path of (x1, x2) over 5 s, in ink, with the two mode axes (accent) and the square |q1|, |q2| <=
0.707 (dashed), whose corners are (+-1, 0) and (0, +-1); the path stays inside it (asserted). (b) q1 (upper) and q2
(lower) against time, each a single cosine.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, K = 0.50, 20.0
W1, W2 = math.sqrt(K / M), math.sqrt(3 * K / M)
E1, E2 = np.array([1, 1]) / math.sqrt(2), np.array([1, -1]) / math.sqrt(2)
X0 = np.array([1.0, 0.0])
Q0 = (E1 @ X0, E2 @ X0)
assert round(Q0[0], 2) == 0.71 and round(Q0[1], 2) == 0.71
assert round(W1 / (2 * math.pi), 2) == 1.01 and round(W2 / (2 * math.pi), 2) == 1.74
TS = np.linspace(0, 5, 2001)
Q1, Q2 = Q0[0] * np.cos(W1 * TS), Q0[1] * np.cos(W2 * TS)
XS = np.outer(Q1, E1) + np.outer(Q2, E2)
assert np.allclose(XS[0], X0)
assert np.all(np.abs(XS[:, 0]) + np.abs(XS[:, 1]) <= 1 + 1e-9)

ALT = ("Two panels. (a) A square plot of x2 against x1, both from minus 1 to 1 centimetre. Two accent lines along "
       "y equals x and y equals minus x are the mode axes, and a dashed square with its corners on the axes at plus "
       "and minus 1 has its sides along them. A tangled ink path starting at 1, 0 fills the square without leaving "
       "it. (b) Two graphs against time from 0 to 5 seconds: q1, a plain cosine at 1.01 hertz, and q2, a plain "
       "cosine at 1.74 hertz, each between minus 0.71 and 0.71 centimetres.")


@figure("f3-11-mode-split", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def mode_split(a, b):
    r = 1.3
    a.path([(-r, 0), (r, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, -r), (0, r)], color="ink", width=style.AXIS, arrow="->")
    a.label((r, 0), r"x_1", pos="below", gap=3)
    a.label((0, r), r"x_2", pos="left", gap=3)
    for p in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        a.tick(p, (1, 0) if p[0] == 0 else (0, 1))
    a.label((1, 0), "1", pos="below right", gap=2, tick=True)
    a.label((0, 1), "1", pos="above left", gap=2, tick=True)
    a.path([(1, 0), (0, 1), (-1, 0), (0, -1)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    a.path(XS, color="ink", width=style.CONSTR)
    a.arrow((-1.15, -1.15), (1.15, 1.15), color="accent", width=style.VECTOR, label="q_1", pos="right")
    a.arrow((-1.15, 1.15), (1.15, -1.15), color="accent", width=style.VECTOR, label="q_2", pos="right")
    a.point(X0, r=2.0)
    a.caption = r"$(x_1, x_2)$ in cm"

    f = ph.Frame(b, (0, 5), (-0.8, 0.8), box=(0, 1.75, 4.4, 3.15))
    f.axes("", "q_1", "", "cm", xticks=[0, 1, 2, 3, 4, 5], xticklabels=[""] * 6, yticks=[-0.71, 0, 0.71], over=0.2,
           xat=0)
    f.curve((TS, Q1), color="ink", width=style.VECTOR)
    g = ph.Frame(b, (0, 5), (-0.8, 0.8), box=(0, 0, 4.4, 1.4))
    g.axes("t", "q_2", "s", "cm", xticks=[0, 1, 2, 3, 4, 5], yticks=[-0.71, 0, 0.71], over=0.2, xat=-0.8)
    g.curve((TS, Q2), color="accent", width=style.VECTOR)
    b.caption = "the normal coordinates"
