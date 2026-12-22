"""B1, Chapter 6, fig:cok-turkey, Section 2 (the turkey data). The roasting time of whole turkeys without stuffing at
325 °F (163 °C) against the mass, on logarithmic axes, from data/B1/usda-roasting (USDA FSIS, W 849). Each row is a
range of mass and a range of time: the dot is the middle, the bars the ranges. The solid line is the least squares
fit of ln t on ln m, slope 0.676 +- 0.045 and t = 1.037 h (m/kg)^0.676; the dashed line has the slope 2/3 of
eq:cok-mass-law through the mean of the points."""

import math
import os

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import DATA, table

LB = 0.45359237
ROWS = [r for r in table(os.path.join(DATA, "usda-roasting", "extract", "roasting.csv"))
        if r["kind"] == "whole" and r["stuffed"] == "0"]
assert len(ROWS) == 5
M = np.array([float(r["m_mid_kg"]) for r in ROWS])
T = np.array([float(r["t_mid_h"]) for r in ROWS])
X, Y = np.log(M), np.log(T)
B, A = np.polyfit(X, Y, 1)
RES = Y - (A + B * X)
SE = math.sqrt(RES @ RES / (len(X) - 2) / ((X - X.mean()) @ (X - X.mean())))
assert (round(B, 3), round(SE, 3), round(math.exp(A), 3)) == (0.676, 0.045, 1.037)
assert abs(B - 2 / 3) < SE
assert round(2 ** (2 / 3), 2) == 1.59

ALT = ("A graph of the roasting time in hours, from 2.5 to 5.5, against the mass in kilograms, from 3 to 12, both "
       "on logarithmic axes. Five dots with crosses of bars for the ranges of mass and time rise from about 4.5 "
       "kilograms and 2.9 hours to about 10 kilograms and 4.9 hours. A solid straight line passes through them, "
       "and a dashed line of slope two thirds lies almost on it.")


@figure("b1-06-turkey", size=(4.2, 2.6), aspect="auto", alt=ALT)
def turkey(c):
    lg = math.log10
    xt, yt = [3, 4, 5, 6, 8, 10, 12], [2.5, 3, 4, 5]
    ph.plot_frame(c, lg(3), lg(12), lg(2.4), lg(5.6), x="m", xunit="kg", y="t", yunit="h",
                  xticks=[lg(v) for v in xt], xticklabels=[str(v) for v in xt],
                  yticks=[lg(v) for v in yt], yticklabels=[f"{v:g}" for v in yt])
    for r in ROWS:
        m0, m1 = float(r["m_from_lb"]) * LB, float(r["m_to_lb"]) * LB
        t0, t1 = float(r["t_from_h"]), float(r["t_to_h"])
        mm, tm = float(r["m_mid_kg"]), float(r["t_mid_h"])
        c.segment((lg(m0), lg(tm)), (lg(m1), lg(tm)), color="muted", width=0.5)
        c.segment((lg(mm), lg(t0)), (lg(mm), lg(t1)), color="muted", width=0.5)
        c.point((lg(mm), lg(tm)), color="accent", r=2.0)
    xs = [3.2, 11.5]
    c.path([(lg(x), lg(math.exp(A) * x ** B)) for x in xs], color="accent", width=1.0)
    a23 = Y.mean() - 2 / 3 * X.mean()
    c.path([(lg(x), lg(math.exp(a23) * x ** (2 / 3))) for x in xs], color="ink", width=0.6, dash="dashed")
    c.label((lg(11.5), lg(math.exp(A) * 11.5 ** B)), r"\text{fit, slope 0.68}", pos="above left", color="accent")
    c.label((lg(6.5), lg(math.exp(a23) * 6.5 ** (2 / 3))), r"\text{slope } 2/3", pos="below right")
