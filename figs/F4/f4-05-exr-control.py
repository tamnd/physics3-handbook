"""F4, Chapter 5, fig:lpl-exr-control. Feedback moves the poles of the balanced stick of fig:lpl-unstable.

theta'' = 4 theta - K theta - D theta' with K = 12 1/s^2 and D = 4 1/s: s^2 + D s + (K - 4) = 0 has the roots
-2 +- 2i (asserted). (a) The s plane: the poles +-2 of the free stick (ink crosses) and -2 +- 2i with the feedback
(accent crosses). (b) The tilt from theta_0 = 1 mrad at rest: theta_0 e^(-2t)(cos 2t + sin 2t) with the feedback
(accent), against theta_0 cosh 2t without it (ink, dashed, cut at 3 mrad, which it reaches at t = 0.8814 s,
asserted). The controlled tilt dips to its lowest, -0.0432 mrad, at t = pi/2 s (asserted).
"""

import cmath
import math

import numpy as np
from _f4_05 import cross, splane

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K, D = 12.0, 4.0
r = cmath.sqrt(D * D - 4 * (K - 4))
assert abs((-D + r) / 2 - complex(-2, 2)) < 1e-12
T = np.linspace(0, 4, 801)
TH = np.exp(-2 * T) * (np.cos(2 * T) + np.sin(2 * T))
TF = T[np.cosh(2 * T) <= 3]
assert round(math.acosh(3) / 2, 4) == 0.8814
assert round(float(TH.min()), 4) == -0.0432 and abs(float(T[TH.argmin()]) - math.pi / 2) < 0.006

ALT = ("(a) A plane with the axes Re s and Im s: two dark crosses on the real axis at minus 2 and plus 2, and two "
       "coloured crosses at minus 2 plus and minus 2i. (b) A graph of the tilt in milliradians against time from 0 "
       "to 4 seconds. A coloured curve starts at 1, falls to 0 within about a second with a small dip below zero, "
       "and stays there. A dashed curve starts at 1 and climbs off the top of the graph before 1 second.")


@figure("f4-05-exr-control", size=(FULL, 1.9), panels=2, ratios=(0.9, 1.4), share=False, alt=ALT)
def exr_control(a, b):
    a.view(-3.0, 4.0, -2.75, 3.4)
    splane(a, -2.7, 2.6, -2.5, 2.5, xticks=[-2, 2], yticks=[-2, 2], zero="")
    for x in (-2.0, 2.0):
        cross(a, (x, 0.0), 0.15, color="ink")
    for y in (-2.0, 2.0):
        cross(a, (-2.0, y), 0.15)
    a.caption = "the poles"

    f = ph.Frame(b, (0, 4), (-0.5, 3.2), box=(0, 0, 2.7, 1.55))
    f.axes("t", "\\theta", "s", "mrad", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3], grid=False, xat=-0.5)
    b.path([f(0, 0), f(4, 0)], color="light", width=style.GRID)
    f.curve((TF, np.cosh(2 * TF)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((T, TH), color="accent", width=style.CURVE)
    b.text(f(1.35, 2.6), "free", size="small")
    b.text(f(1.9, 0.6), "with feedback", size="small", color="accent")
    b.caption = "the tilt"
