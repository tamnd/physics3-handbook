"""M3, Chapter 5, fig:orb-gm-fit. The counts of Table II of Geiger and Marsden (1913), first series, from the data
set data/Q1/geiger-marsden1913. (a) The counts per minute against the angle, on a logarithmic scale, for gold (dots)
and silver (circles), with the curves A / sin^4(Theta/2) fitted in the logarithm to the seven points from 45 to 150
degrees (shaded): A = 29.5 for gold and 19.5 for silver. (b) The residuals in percent, 100 (e^r - 1), with the band
+-s of the gold points, s = 0.043."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH, AU, AG = k.gm_series1()
A_AU, _, S_AU, R_AU = k.gm_fit(TH, AU)
A_AG, _, _, R_AG = k.gm_fit(TH, AG)
assert round(A_AU, 1) == 29.5 and round(A_AG, 1) == 19.5 and round(S_AU, 3) == 0.043
P_AU, P_AG = 100 * (np.exp(R_AU) - 1), 100 * (np.exp(R_AG) - 1)
assert max(P_AU.max(), P_AG.max()) < 60 and min(P_AU.min(), P_AG.min()) > -10

ALT = ("Two graphs against the angle from 0 to 150 degrees. (a) The counts per minute on a logarithmic scale, from 10 "
       "to a million. Dots for gold and open circles for silver fall steeply from about a hundred thousand at 15 "
       "degrees to a few tens at 150 degrees, along two curves; the region from 45 to 150 degrees is shaded. (b) The "
       "residuals in percent. From 45 to 150 degrees the points lie within a few percent of zero, inside a shaded "
       "band of plus or minus 4.3 percent; below 45 degrees most lie 19 to 57 percent above it.")


@figure("m3-05-gm-fit", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def gm_fit(a, b):
    f = ph.Frame(a, (0, 160), (1, 6), box=(0, 0, 3.0, 2.2))
    f.axes(r"\Theta", "N", r"^\circ", "min^{-1}", xticks=[0, 30, 60, 90, 120, 150], yticks=[1, 2, 3, 4, 5, 6],
           yticklabels=["10", "100", "10^{3}", "10^{4}", "10^{5}", "10^{6}"])
    a.region([f(45, 1), f(150, 1), f(150, 6), f(45, 6)], color="series1", k=0.92)
    for A, col in ((A_AU, "series1"), (A_AG, "series2")):
        xs = np.linspace(12, 155, 200)
        a.path(f.pts(xs, np.log10(A / np.sin(np.radians(xs) / 2) ** 4)), color=col, width=style.VECTOR)
    for th, n in zip(TH, AU, strict=True):
        f.point(th, math.log10(n), color="series1", r=1.8)
    for th, n in zip(TH, AG, strict=True):
        f.point(th, math.log10(n), color="series2", r=1.8, hollow=True)
    a.text(f(100, math.log10(A_AU / math.sin(math.radians(50)) ** 4)), "gold", pos="above right", gap=3,
           color="series1")
    a.text(f(90, math.log10(A_AG / math.sin(math.radians(45)) ** 4)), "silver", pos="below left", gap=3,
           color="series2")
    a.caption = "the counts"
    g = ph.Frame(b, (0, 160), (-10, 60), box=(0, 0, 3.0, 2.2))
    g.axes(r"\Theta", r"\mathrm{residual}", r"^\circ", r"\%", xticks=[0, 30, 60, 90, 120, 150],
           yticks=[-10, 0, 10, 20, 30, 40, 50, 60])
    s = 100 * S_AU
    b.region([g(0, -s), g(160, -s), g(160, s), g(0, s)], color="series1", k=0.92)
    b.path([g(0, 0), g(160, 0)], color="muted", width=style.CTRL, dash="dashed")
    for th, p in zip(TH, P_AU, strict=True):
        g.point(th, p, color="series1", r=1.8)
    for th, p in zip(TH, P_AG, strict=True):
        g.point(th, p, color="series2", r=1.8, hollow=True)
    b.caption = "the residuals"
