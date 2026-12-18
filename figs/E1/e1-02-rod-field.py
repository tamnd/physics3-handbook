"""E1, Chapter 2, fig:efl-rod-field. The field of a rod of length L and charge Q on its bisector,
E = kQ/(x sqrt(x^2 + L^2/4)), in units of kQ/L^2, against x/L on log-log axes, with its two limits: the infinite
line 2k lambda/x = 2kQ/(Lx) near the rod (slope -1) and the point charge kQ/x^2 far away (slope -2). Marked: the
Example, L = 20 cm, x = 5 cm (x/L = 0.25)."""

import numpy as np

from _e1_02 import K, Frame, log_ticks

from phb.figlib import WIDE, figure


def exact(u):
    return 1 / (u * np.sqrt(u * u + 0.25))


assert abs(K * 10e-9 / (0.05 * np.sqrt(0.05**2 + 0.01)) - 1.608e4) < 5

ALT = ("A log-log graph of the field of a charged rod on its bisector against the distance in units of the rod "
       "length, from 0.01 to 100. Close to the rod the curve follows a dashed line of slope -1, the field of an "
       "infinite line. Far from the rod it follows a dotted line of slope -2, the field of a point charge. The bend "
       "between the two is near x = L/2.")


@figure("e1-02-rod-field", size=(WIDE, 2.7), alt=ALT)
def rodfield(c):
    f = Frame(c, (0.01, 100), (1e-4, 1e3), (0, 0, 6.6, 4.2), logx=True, logy=True)
    xv, xl = log_ticks(-2, 2)
    yv, yl = log_ticks(-4, 3)
    f.axes(xlabel=r"x/L", ylabel=r"E\,/\,(kQ/L^2)", xticks=xv, yticks=yv, xticklabels=xl, yticklabels=yl)
    u = np.geomspace(0.01, 100, 300)
    f.curve(u, exact(u), color="accent")
    u1 = np.geomspace(0.01, 3, 50)
    f.curve(u1, 2 / u1, color="ink", width=0.8, dash="dashed")
    u2 = np.geomspace(0.08, 100, 50)
    f.curve(u2, 1 / u2**2, color="ink", width=0.8, dash="dotted")
    c.label(f(0.9, 2 / 0.9), r"2k\lambda/x", pos="above right")
    c.label(f(0.1, 1 / 0.1**2), r"kQ/x^2", pos="above right")
    f.mark(0.25, exact(0.25), color="ink")
    c.text(f(0.25, exact(0.25)), "Example", pos="below left", gap=3)
