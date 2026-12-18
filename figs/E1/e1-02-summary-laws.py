"""E1, Chapter 2, fig:efl-summary-laws. How the field falls with the distance r for the shapes of the chapter, on
log-log axes, each set to 1 at r = 1: the plane (r^0), the line (r^-1), the point charge (r^-2) and the dipole far
away (r^-3). The slope on the graph is the power."""

import numpy as np

from _e1_02 import Frame, log_ticks

from phb.figlib import WIDE, figure

ALT = ("A log-log graph of field strength against distance, from 0.1 to 10, with four straight lines through the "
       "point 1, 1: a flat line for a plane, a line of slope -1 for a long line of charge, a line of slope -2 for a "
       "point charge, and a line of slope -3 for a dipole far away.")

LAWS = [(0, r"\text{plane},\ r^0"), (-1, r"\text{line},\ r^{-1}"), (-2, r"\text{point},\ r^{-2}"),
        (-3, r"\text{dipole},\ r^{-3}")]


@figure("e1-02-summary-laws", size=(WIDE, 2.6), alt=ALT)
def laws(c):
    f = Frame(c, (0.1, 10), (1e-4, 1e3), (0, 0, 5.4, 4.0), logx=True, logy=True)
    xv, xl = log_ticks(-1, 1)
    yv, yl = log_ticks(-4, 3)
    f.axes(xlabel="r", ylabel="E", xticks=xv, yticks=yv, xticklabels=xl, yticklabels=yl)
    r = np.geomspace(0.1, 10, 50)
    for n, (k, lab) in enumerate(LAWS):
        y = r**k
        keep = (y >= 1e-4) & (y <= 1e3)
        f.curve(r[keep], y[keep], color="accent" if k == -2 else "ink", width=1.2 if k == -2 else 0.8)
        x_end = r[keep][-1]
        c.label(f(x_end, x_end**k), lab, pos="right", gap=3)
