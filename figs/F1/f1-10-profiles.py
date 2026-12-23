"""F1, Chapter 10, fig:ssm-profiles. The concentration of sugar above a layer at the bottom of still water,
c/c_s = erfc(eta/2) with eta = x/sqrt(D t) and D = 1e-9 m^2/s (_f1_10.step_profile), at 1, 4, 16 and 64 hours. On the
left against the height x in millimetres, on the right against eta, where the four curves lie on one curve.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_10 import D_SMALL, SUGAR_T, step_profile

COLS = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "dotted", "dash dot"]


def scale(t_h):
    return math.sqrt(D_SMALL * t_h * 3600) * 1e3        # mm


ALT = ("Two graphs side by side. On the left, the concentration c over c s, from 0 to 1 up, against the height x in "
       "millimetres, from 0 to 30 across. Four falling curves start at 1 at x = 0 and reach zero further and "
       "further out; a legend at the upper right names them 1 h, 4 h, 16 h and 64 h, and the curve of 64 h is still near 0.2 at 30 mm. On "
       "the right, the same quantity against eta, from 0 to 5 across. Four curves in the same colours and dashes "
       "lie on top of each other as one curve, which falls from 1 at eta = 0 to near zero at eta = 4, and are "
       "marked 1, 4, 16 and 64 h.")


@figure("f1-10-profiles", size=(FULL, 2.5), alt=ALT)
def profiles(c):
    f = Frame(c, (0, 30), (0, 1.0), (0, 0, 2.2, 1.9))
    f.axes(xlabel=r"$x$ (mm)", ylabel=r"$c/c_\mathrm{s}$", xticks=[0, 10, 20, 30], yticks=[0, 0.5, 1.0],
           xticklabels=["0", "10", "20", "30"], yticklabels=["0", "0.5", "1"])
    g = Frame(c, (0, 5), (0, 1.0), (2.95, 0, 5.15, 1.9))
    g.axes(xlabel=r"$\eta$", ylabel=r"$c/c_\mathrm{s}$", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1.0],
           xticklabels=["0", "1", "2", "3", "4", "5"], yticklabels=["0", "0.5", "1"])
    for k, (t, col, dash) in enumerate(zip(SUGAR_T, COLS, DASH)):
        s = scale(t)
        xs = [30 * i / 300 for i in range(301)]
        c.path(f.pts(xs, [step_profile(x / s) for x in xs]), color=col, width=1.0, dash=dash)
        es = [5 * i / 200 for i in range(201)]
        c.path(g.pts(es, [step_profile(e) for e in es]), color=col, width=1.0, dash=dash)
        # the legend at the upper right of the left graph, above the curve of 64 h
        yk = 0.9 - 0.12 * k
        c.path(f.pts([17, 20.5], [yk, yk]), color=col, width=1.0, dash=dash)
        c.text(f(20.5, yk), f"{t} h", pos="right", gap=3, color=col)
    c.text(g(1.6, step_profile(1.6)), "1, 4, 16 and 64 h", pos="above right", gap=4)
