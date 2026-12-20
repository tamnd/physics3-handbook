"""M2, Chapter 2, fig:dmp-friction-tests. Three plots of the turning points that name the friction.

The turning points of fig:dmp-friction-kinds (dry friction x_f = 0.024 x0, linear drag gamma = 0.2 1/s, quadratic
drag kappa = 0.1 1/(x0 s); T = 1 s, from rest at x0), one per half swing, over the first 8 s, plotted three ways.
(a) A/x0 against t: straight (slope -0.096 1/s) for dry friction. (b) ln(A/x0): straight (slope -0.1 1/s) for linear
drag. (c) x0/A: straight (slope 0.1 1/s) for quadratic drag. The dashed line in each panel is the law that the plot
makes straight.
"""

import math

import numpy as np
from _m2_02 import from_rest
from _m2_02_friction import coulomb_turns, drag_motion, turning_points

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi
XF, GAM, KAPPA = 0.024, 0.2, 0.1
B_M = 3 * math.pi * KAPPA / (4 * W0)
T1 = 8.0

TD = np.arange(0, 17) * 0.5
AD = np.abs(np.array(coulomb_turns(1.0, XF))[:17])
t = np.linspace(0, T1 + 0.3, 16601)
TL, AL = turning_points(t, from_rest(t, W0, GAM))
tq, xq, _ = drag_motion(W0, 1.0, T1 + 0.3, 16600, b_m=B_M)
TQ, AQ = turning_points(tq, xq)
TL, AL = TL[TL <= T1 + 0.05], AL[TL <= T1 + 0.05]
TQ, AQ = TQ[TQ <= T1 + 0.05], AQ[TQ <= T1 + 0.05]
assert len(TL) == len(TQ) == len(TD) == 17
assert np.allclose(AD, 1 - 0.096 * TD) and np.allclose(1 / AQ, 1 + KAPPA * TQ, rtol=0.01)

SERIES = (("dry", TD, AD, "series1"), ("linear", TL, AL, "series2"), ("quadratic", TQ, AQ, "series3"))

ALT = ("Three graphs of the turning points of the three decays against time, from 0 to 8 seconds, as dots in three "
       "colours. (a) The amplitude over x 0: the dots of dry friction lie on a straight dashed line, while those of "
       "linear and quadratic drag curve upward above it. (b) The logarithm of the amplitude: the dots of linear drag "
       "lie on the straight line, those of dry friction bend down below it and those of quadratic drag bend up "
       "above it. (c) x 0 over the amplitude: the dots of quadratic drag lie on the straight line, those of linear "
       "drag curve up a little above it and those of dry friction curve up steeply.")


def panel(c, yr, yticks, yname, fn, line, caption, names=False):
    f = ph.Frame(c, (0, T1), yr, box=(0, 0, 2.3, 1.7))
    f.axes("t", yname, "s", "", xticks=[0, 2, 4, 6, 8], yticks=yticks, over=0.12)
    f.curve(line, 0, T1, color="muted", width=style.CONSTR, dash="dashed")
    for name, ts, As, col in SERIES:
        for tk, ak in zip(ts, As, strict=True):
            f.point(tk, fn(ak), color=col, r=1.4)
    if names:
        for name, _, _, col in SERIES:
            y = {"quadratic": 0.46, "linear": 0.285, "dry": 0.11}[name]
            c.label(f(0.4, y), "\\text{" + name + "}", pos="right", color=col, gap=0)
    c.caption = caption


@figure("m2-02-friction-tests", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def friction_tests(a, b, c):
    panel(a, (0, 1.05), [0, 0.5, 1], r"A/x_0", lambda A: A, lambda u: 1 - 4 * XF * u, r"$A$ is straight: dry",
          names=True)
    panel(b, (-1.6, 0.05), [-1.5, -1, -0.5, 0], r"\ln(A/x_0)", math.log, lambda u: -GAM * u / 2,
          r"$\ln A$ is straight: linear")
    panel(c, (0, 4.5), [0, 1, 2, 3, 4], r"x_0/A", lambda A: 1 / A, lambda u: 1 + KAPPA * u,
          r"$1/A$ is straight: quadratic")
