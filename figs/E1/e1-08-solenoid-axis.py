"""E1, Chapter 8, fig:bsv-solenoid-axis. The field on the axis of a solenoid of radius R and length L, in units of
mu0 n I, against z/L, for L = R, 4R and 20R: B = (cos beta_1 + cos beta_2)/2 (solenoid_axis). The curve for L = 4R
agrees to 0.5 percent with the sum of @eq:bsv-loop-axis over 400 separate turns (assert). At an end the value is
L/(2 sqrt(L^2 + R^2)), close to one half for a long solenoid (assert)."""

import numpy as np
from _e1_08 import loop_axis, solenoid_axis

from _e1_02 import Frame
from phb.figlib import WIDE, figure, style

U = np.linspace(-1.0, 1.0, 401)
LS = (1.0, 4.0, 20.0)
NT = 400
for u in (0.0, 0.3, 0.5, 0.8):
    zk = 4.0 * ((np.arange(NT) + 0.5) / NT - 0.5)
    s = float(loop_axis(4.0 * u - zk).sum()) / (2 * NT / 4.0)
    assert abs(s / float(solenoid_axis(4.0 * u, 4.0)) - 1) < 0.005, (u, s)
for L in LS:
    assert abs(float(solenoid_axis(L / 2, L)) - L / (2 * np.hypot(L, 1.0))) < 1e-12
assert float(solenoid_axis(0.0, 20.0)) > 0.994

ALT = ("A graph of the field on the axis of a solenoid, in units of mu0 n I, against z over L from minus 1 to 1. "
       "Three curves: for L = R a low peak of 0.45; for L = 4R a wide hump with a top near 0.89; for L = 20R "
       "a nearly flat top at 1 that falls steeply at the ends. All three are near one half at the ends, z = plus or "
       "minus L/2.")


@figure("e1-08-solenoid-axis", size=(WIDE, 2.3), alt=ALT)
def solaxis(c):
    f = Frame(c, (-1, 1), (0, 1.1), (0, 0, 3.4, 2.0))
    f.axes(r"z/L", r"B\,/\,\mu_0 n I", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1))
    f.hline(1.0, color="muted", width=style.CTRL, dash="dashed")
    f.hline(0.5, color="muted", width=style.CTRL, dash="dashed")
    cols = {1.0: "ink", 4.0: "accent", 20.0: "accent"}
    dash = {1.0: "solid", 4.0: "dashed", 20.0: "solid"}
    for L in LS:
        f.curve(U, solenoid_axis(U * L, L), color=cols[L], dash=dash[L])
    c.label(f(0.0, float(solenoid_axis(0, 1.0))), r"L = R", pos="above", gap=3)
    c.label(f(0.62, float(solenoid_axis(0.62 * 4, 4.0))), r"L = 4R", pos="right", color="accent", gap=4)
    c.label(f(0.0, 1.0), r"L = 20R", pos="above", color="accent", gap=3)
    f.vline(-0.5, color="muted", width=style.CTRL, dash="dotted")
    f.vline(0.5, color="muted", width=style.CTRL, dash="dotted")
    c.text(f(0.5, 0.0), "end", pos="above right", size="small", gap=3)
