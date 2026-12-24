"""E3, Chapter 7, fig:ifr-lab-count. The simulated readings of the kitchen-table Michelson (tbl:ifr-lab-screw and
tbl:ifr-lab-rod), not a measurement.

(a) The count N against the move x of the screw, x = 20, 40, ..., 100 um, N = 61, 122, 185, 245, 307, with the least
squares line through the origin, slope sum(x N) / sum(x^2) = 3.068 per um, so lambda = 2 / slope = 651.9 nm
(asserted).
(b) The count N against the temperature T of the rod as it cools, T = 50, 47, ..., 32 C, N = 0, 21, 43, 63, 86, 106,
127, with the least squares line (slope and intercept), slope -7.07 per kelvin (asserted).
"""

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

XS = np.array([20.0, 40.0, 60.0, 80.0, 100.0])            # um
NX = np.array([61.0, 122.0, 185.0, 245.0, 307.0])
SLOPE_X = float((XS * NX).sum() / (XS * XS).sum())       # per um
LAM = 2 / SLOPE_X * 1000                                   # nm
assert round(SLOPE_X, 3) == 3.068 and round(LAM, 1) == 651.9

TS = np.array([50.0, 47.0, 44.0, 41.0, 38.0, 35.0, 32.0])  # C
NT = np.array([0.0, 21.0, 43.0, 63.0, 86.0, 106.0, 127.0])
FIT_T = ph.linear_fit(TS, NT)
assert round(FIT_T.slope, 2) == -7.07 and round(FIT_T.slope_err, 2) == 0.04

ALT = ("Two graphs of simulated counts of fringes. (a) The count N against the move x of the screw, from 20 to 100 "
       "micrometres. The five points lie on a straight line through the origin of slope 3.068 per micrometre, which "
       "gives a wavelength of 651.9 nanometres. (b) The count against the temperature of the rod as it cools from 50 "
       "to 32 degrees Celsius. The seven points lie on a straight line of slope minus 7.07 fringes per kelvin.")


@figure("e3-07-lab-count", size=(W(1.0), 2.2), panels=2, ratios=(1.0, 1.0), share=True, alt=ALT)
def lab_count(a, b):
    # ------------------------------------------------------------------------------------- (a) the screw
    f = ph.Frame(a, (0, 110), (0, 350), box=(0, 0, 3.0, 2.0))
    f.axes(r"x\;(\mu\mathrm{m})", "N", "", "", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 100, 200, 300])
    a.segment(f(0, 0), f(110, SLOPE_X * 110), color="accent", width=style.CURVE)
    f.errorbars(XS, NX, color="ink", r=1.9)
    a.label(f(70, SLOPE_X * 70), r"\lambda = 651.9\ \mathrm{nm}", pos="below right", gap=4)
    a.text(f(3, 350), "simulated", pos="below right", gap=2)
    a.caption = "the screw"
    # ------------------------------------------------------------------------------------- (b) the rod
    g = ph.Frame(b, (30, 52), (0, 140), box=(0, 0, 3.0, 2.0))
    g.axes(r"T\;(^\circ\mathrm{C})", "N", "", "", xticks=[32, 35, 38, 41, 44, 47, 50], yticks=[0, 40, 80, 120])
    b.segment(g(31, FIT_T(31)), g(50.4, FIT_T(50.4)), color="accent", width=style.CURVE)
    g.errorbars(TS, NT, color="ink", r=1.9)
    b.label(g(43, FIT_T(43)), r"\mathrm{d}N/\mathrm{d}T = -7.07\ \mathrm{K^{-1}}", pos="above right", gap=4)
    b.text(g(52, 140), "simulated", pos="below left", gap=2)
    b.caption = "the rod"
