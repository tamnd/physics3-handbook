"""F4, Chapter 6, fig:pde-profiles. A hot spot spreads along a copper rod (the still of interactive/pde-spreading).

(a) The temperature above the rest of the rod, T(x, t) = 40 K * sigma0 / sigma * exp(-x^2 / (2 sigma^2)), with
sigma^2 = sigma0^2 + 2 D t, D = 1.16e-4 m^2/s and sigma0 = 2.0 mm, on -40 mm <= x <= 40 mm: t = 0 (muted, dashed),
0.05 s and 0.8 s (ink), and 0.2 s (accent, the start value of the moving figure). Peaks 40, 20.3, 11.3 and 5.81 K, and
the area 40 K * sigma0 * sqrt(2 pi) = 200.5 K mm at every time (asserted on -80 mm <= x <= 80 mm). (b) sigma^2 in
mm^2 against t in s for 0 <= t <= 1 s: the line 4 + 232 t, with the four times as dots (15.6, 50.4 and 189.6 mm^2
asserted).
"""

import math

import numpy as np
from _f4_06 import D_CU, H_CU, P_CU, S0_CU, S_CU, T_CU, gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-40, 40, 641)
XW = np.linspace(-80, 80, 1281)
PROF = [gauss(X, s * 1e3, p) for s, p in zip(S_CU, P_CU)]
AREA = H_CU * S0_CU * 1e3 * math.sqrt(2 * math.pi)
assert round(AREA, 1) == 200.5
assert all(abs(np.trapezoid(gauss(XW, s * 1e3, p), XW) - AREA) < 1e-3 * AREA for s, p in zip(S_CU, P_CU))
SQ = [s * s * 1e6 for s in S_CU]
assert [round(v, 1) for v in SQ] == [4.0, 15.6, 50.4, 189.6]
SLOPE = 2 * D_CU * 1e6
assert round(SLOPE) == 232

ALT = ("(a) Temperature above the rest of the rod in kelvin against position in millimetres. A dashed narrow spike 40 K "
       "high marks time zero. Bell curves that are lower and wider follow: about 20 K high at 0.05 s and about 11 K "
       "at 0.2 s (highlighted). At 0.8 s the curve is about 6 K high and spreads over most of the plot, from minus 40 "
       "to 40 mm. (b) The square of the width in square millimetres against time in seconds. It is a straight rising "
       "line from 4 at time zero to about 236 at 1 s, with dots at the four times.")


@figure("f4-06-profiles", size=(FULL, 2.1), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def profiles(a, b):
    f = ph.Frame(a, (-40, 40), (0, 42), box=(0, 0, 2.6, 1.55))
    f.axes("x", "T", "mm", "K", xticks=[-40, -20, 0, 20, 40], yticks=[0, 10, 20, 30, 40], grid=False, yat=-40)
    f.curve((X, PROF[0]), color="muted", width=style.CTRL, dash="dashed")
    for k in (1, 3):
        f.curve((X, PROF[k]), color="ink", width=style.VECTOR)
    f.curve((X, PROF[2]), color="accent", width=style.CURVE)
    a.label(f(1.5, 40), "0", pos="right", size="small", gap=3)
    a.label(f(3.5, float(gauss(3.5, S_CU[1] * 1e3, P_CU[1]))), "0.05\\,\\mathrm{s}", pos="right", size="small", gap=3)
    a.label(f(7.5, float(gauss(7.5, S_CU[2] * 1e3, P_CU[2]))), "0.2\\,\\mathrm{s}", pos="above right", size="small",
            color="accent", gap=3)
    a.label(f(17, float(gauss(17, S_CU[3] * 1e3, P_CU[3]))), "0.8\\,\\mathrm{s}", pos="above right", size="small",
            gap=3)
    a.caption = "the bump spreads"

    g = ph.Frame(b, (0, 1), (0, 240), box=(0, 0, 1.6, 1.55))
    g.axes("t", "\\sigma^2", "s", "mm^2", xticks=[0, 0.5, 1], yticks=[0, 100, 200], grid=False)
    g.curve((np.array([0.0, 1.0]), SQ[0] + SLOPE * np.array([0.0, 1.0])), color="ink", width=style.VECTOR)
    for k, (t, v) in enumerate(zip(T_CU, SQ)):
        g.point(t, v, r=2.0, color="accent" if k == 2 else "ink")
    b.label(g(0.55, SQ[0] + SLOPE * 0.55), "\\sigma_0^2 + 2Dt", pos="above left", size="small", gap=4)
    b.caption = "the width squared"
