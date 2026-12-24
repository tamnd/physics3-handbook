"""F5, Chapter 1, fig:gop-convergence. The error of the landing of Land against the step, on logarithmic axes.

The drop of 20 m with dt = 0.1 s and six halvings, down to 0.0015625 s (_f5_01, the runs of TestOrder): the
errors fall from 0.050096 s to 0.000781 s, on a line of slope 1. The dashed line is the tolerance dt of TestLand.
"""

import math

from _f5_01 import ERRS, STEPS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LX = [math.log10(dt) for dt in STEPS]
LY = [math.log10(e) for e in ERRS]
SLOPE = (LY[0] - LY[-1]) / (LX[0] - LX[-1])
assert abs(SLOPE - 1) < 0.01

ALT = ("A graph with logarithmic scales of the error of the landing, from 0.0001 to 0.1 s, against the step, from "
       "0.001 to 0.1 s. Seven dots lie on a straight line rising to the right, labelled slope 1. A dashed straight line "
       "parallel to it, labelled tolerance, lies above the dots everywhere.")


@figure("f5-01-convergence", size=(FULL, 2.4), aspect="auto", alt=ALT)
def convergence(c):
    f = ph.Frame(c, (-3, -0.8), (-4, -0.8), box=(0, 0, 3.6, 1.9))
    f.axes("\\Delta t", "e", "s", "s", xticks=[-3, -2, -1], xticklabels=["0.001", "0.01", "0.1"],
           yticks=[-4, -3, -2, -1], yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}"], grid=False)
    f.curve((LX, LY), color="ink", width=style.VECTOR)
    for x, y in zip(LX, LY):
        f.point(x, y, r=1.7)
    f.curve(lambda x: x, -2.95, -0.85, color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(-2.3, -1.85), "tolerance", pos="above left")
    c.text(f(-1.8, LY[3]), "slope 1", pos="below right")
