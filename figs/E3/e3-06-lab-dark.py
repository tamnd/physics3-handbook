"""E3, Chapter 6, fig:frs-lab-dark. The simulated readings of tbl:frs-lab-readings, not a measurement.

(a) R_p = r_p^2 against theta_1 from 40 to 70 degrees for glass with n = 1.52 from air (reflectance in _e3_06), on a
scale from 0 to 0.02 that shows the broad dark valley: R_p is zero at Brewster's angle arctan 1.52 = 56.7 degrees
(the dotted mark) and stays below 0.0008 from 54 to 59 degrees (the shaded band, asserted). The curve leaves the top
of the frame at about 67 degrees.

(b) The eight dark angles arctan(x/h) with x = 40.0 cm and h = 26.0, 29.0, 28.0, 26.0, 24.0, 26.0, 29.0, 26.0 cm,
against the number of the reading. The text finds the angle from the mean height, 26.75 cm: arctan(40.0/26.75) =
56.2 degrees, the line. The band is the error of the mean, 0.62 cm in the height, or +-0.6 degrees in the angle
(asserted: the error of the mean of the eight angles is 0.61 degrees as well).
"""

import math

import numpy as np

from _e3_06 import W, reflectance
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

N = 1.52
TB = math.degrees(math.atan(N))
assert round(TB, 1) == 56.7
assert all(reflectance(t, 1.0, N)[1] < 0.0008 for t in np.linspace(54, 59, 51))
assert reflectance(53.5, 1.0, N)[1] > 0.0008 and reflectance(59.5, 1.0, N)[1] > 0.0008
X = 40.0
H = [26.0, 29.0, 28.0, 26.0, 24.0, 26.0, 29.0, 26.0]
ANG = [math.degrees(math.atan(X / h)) for h in H]
HBAR = sum(H) / 8
SD = math.sqrt(sum((h - HBAR) ** 2 for h in H) / 7)
assert HBAR == 26.75 and round(SD, 2) == 1.75 and round(SD / math.sqrt(8), 2) == 0.62
MEAN = math.degrees(math.atan(X / HBAR))
assert round(MEAN, 1) == 56.2 and round(X / HBAR, 3) == 1.495
# the error of the mean height in the angle: d(theta)/dh = -x/(x^2 + h^2) per radian
ERR = math.degrees(X / (X * X + HBAR * HBAR) * SD / math.sqrt(8))
assert round(ERR, 1) == 0.6
_am = sum(ANG) / 8
assert round(math.sqrt(sum((v - _am) ** 2 for v in ANG) / 7) / math.sqrt(8), 1) == 0.6
T_TOP = 67.0 + 0.01 * np.argmax([reflectance(67.0 + 0.01 * k, 1.0, N)[1] > 0.02 for k in range(300)])

ALT = ("Two graphs of simulated readings, not a measurement. (a) R p for glass with n = 1.52 against the angle theta "
       "1, from 40 to 70 degrees, on a scale from 0 to 0.02. The curve falls to zero at 56.7 degrees and rises "
       "again; a shaded band from 54 to 59 degrees marks where it stays below 0.0008. (b) Eight dots, the dark "
       "angles arctan of x over h, against the number of the reading, from 1 to 8; they lie between 54 and 59 "
       "degrees. A line marks their mean, 56.2 degrees, in a shaded band of plus or minus 0.6 degrees, the error of "
       "the mean.")


@figure("e3-06-lab-dark", size=(W(1.0), 2.5), panels=2, share=False, alt=ALT)
def lab_dark(a, b):
    # ------------------------------------------------------------------------------------- (a) R_p near the valley
    f = ph.Frame(a, (40, 70), (0, 0.02), box=(0, 0, 3.0, 2.3))
    f.axes(r"\theta_1", r"R_\mathrm{p}", r"^\circ", "", xticks=[40, 50, 60, 70],
           yticks=[0, 0.005, 0.01, 0.015, 0.02])
    a.path([f(54, 0), f(59, 0), f(59, 0.0008), f(54, 0.0008)], color="accent", width=style.CONSTR, closed=True, fill="accent!45")
    ts = np.linspace(40, T_TOP, 300)
    f.curve((ts, [reflectance(t, 1.0, N)[1] for t in ts]), color="ink", width=style.CURVE)
    a.segment(f(TB, 0.0), f(TB, 0.006), color="muted", width=style.CONSTR, dash="dotted")
    a.label(f(TB, 0.006), f"{TB:.1f}^\\circ", pos="above", gap=2.5)
    a.segment(f(59.0, 0.0004), f(64.0, 0.0012), color="muted", width=style.CONSTR)
    a.label(f(64.0, 0.0012), "0.0008", pos="right", gap=2)
    a.label(f(42, 0.017), r"n = 1.52", pos="right", gap=0)
    a.caption = "the dark valley"
    # ------------------------------------------------------------------------------------- (b) the dark angles
    g = ph.Frame(b, (0, 9), (53, 60), box=(0, 0, 3.0, 2.3))
    g.axes("", r"\arctan(x/h)", "", r"^\circ", xticks=list(range(1, 9)), yticks=[53, 54, 55, 56, 57, 58, 59, 60])
    b.region([g(0, MEAN - ERR), g(9, MEAN - ERR), g(9, MEAN + ERR), g(0, MEAN + ERR)], color="accent", k=0.8)
    b.segment(g(0, MEAN), g(9, MEAN), color="accent", width=style.VECTOR)
    for i, v in enumerate(ANG):
        g.point(i + 1, v, r=2.2)
    b.label(g(9, MEAN), f"{MEAN:.1f}^\\circ", pos="right", gap=3, color="accent")
    b.text(g(4.5, 53), "reading", pos="below", gap=14)
    b.text(g(0.2, 60), "simulated", pos="below right", gap=3)
    b.caption = "the eight readings"
