"""M1, Chapter 2, fig:galileo-fit.

Galileo's distances d against sqrt(h), with the least-squares line d = A sqrt(h) through the origin (A = 47.1
punti^(1/2)) and, dashed, the line of a sphere that rolls without slipping, d = 2 sqrt((5/7) h H). The error bars are
the standard deviation of the residuals about the fit, 15 punti; Galileo recorded no uncertainty. Panel (b) shows the
residuals.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import GALILEO_D, GALILEO_H, errbar, galileo_fit, galileo_rolling  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402

A, RES, SD = galileo_fit()
assert abs(A - 47.09) < 0.01 and abs(SD - 15.4) < 0.05 and float(np.max(np.abs(RES))) < 19
assert math.isclose(galileo_rolling(1000), 1538.1, abs_tol=0.1)
S = [math.sqrt(h) for h in GALILEO_H]

ALT = ("Five points of d against the square root of h lie close to a straight line through the origin, each with "
       "an error bar of 15 punti. A dashed line for a rolling sphere lies about 3 percent above them. In a second "
       "panel, the residuals scatter about zero by less than 19 punti.")


@figure("m1-02-galileo-fit", size=(FULL, 2.4), panels=2, ratios=(1.5, 1), share=False, aspect="auto", alt=ALT)
def fit(a, b):
    a.axes(0, 34, 0, 1700, xlabel=r"\sqrt{h}\ (\text{punti}^{1/2})", ylabel=r"d\ (\text{punti})",
           xticks=(0, 10, 20, 30), yticks=(0, 500, 1000, 1500))
    a.curve([(0, 0), (34, 34 * A)], color="accent")
    a.curve([(x, galileo_rolling(x * x)) for x in np.linspace(0, 34, 60)], color="muted", dash="dashed")
    for x, d in zip(S, GALILEO_D):
        errbar(a, x, d, SD, 0.5)
        a.point((x, d), r=1.6)
    a.label((30, A * 30), r"\text{fit}", pos="below right", color="accent")
    a.label((22.5, 1250), r"\text{rolling sphere}", pos="left", color="muted")
    a.caption = "data and fit"
    b.axes(14, 34, -40, 40, xlabel=r"\sqrt{h}", ylabel=r"\text{residual}", xticks=(15, 20, 25, 30),
           yticks=(-40, -20, 0, 20, 40), origin=(14, -40))
    b.segment((14, 0), (34, 0), color="accent")
    for x, r in zip(S, RES):
        errbar(b, x, float(r), SD, 0.5)
        b.point((x, float(r)), r=1.6)
    b.caption = "residuals (punti)"
