"""F4, Chapter 7, fig:sep-lab-steady. The steady profile of the lab of the heated rod (_f4_07b).

The fitted steady excess S_i - Ta of the four sensors (dots) against the height x from 0 to 30 cm, the cosh fit
U cosh(m (L - x))/cosh(m L) of step 6 with U = 49.984 K and m = 3.0303 1/m (accent), and the 50 K of perfect foam
(dashed). At the top the fit is U/cosh(m L) = 0.693 U (asserted in _f4_07b); every dot lies within 0.01 K of the
fit (asserted).
"""

import math

import numpy as np
from _f4_07 import L_AL, X_SENS
from _f4_07b import M_FIT, S_FIT, TA_FIT, U_FIT

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 301)
FIT = U_FIT * np.cosh(M_FIT * (L_AL - X)) / math.cosh(M_FIT * L_AL)
EX = S_FIT - TA_FIT
for _x, _e in zip(X_SENS, EX):
    assert abs(U_FIT * math.cosh(M_FIT * (L_AL - _x)) / math.cosh(M_FIT * L_AL) - _e) < 0.01

ALT = ("The steady excess over the room against the height on the rod, from 0 at the water to 30 centimetres at the "
       "top. A dashed level line at 50 kelvin stands for perfect foam. The fitted curve (highlighted) starts at 50 "
       "kelvin at the water and bends down, falling steeply at first and levelling off near 35 kelvin at the top. "
       "Four dots for the sensors at 7.5, 15, 22.5 and 30 centimetres lie on it.")


@figure("f4-07-lab-steady", size=(WIDE, 1.7), alt=ALT)
def steady(c):
    f = ph.Frame(c, (0, 30), (25, 55), box=(0, 0, 2.6, 1.4))
    f.axes("x", "S_i - T_\\mathrm{a}", "cm", "K", xticks=[0, 7.5, 15, 22.5, 30], yticks=[30, 40, 50], grid=False)
    c.path([f(0, 50), f(30, 50)], color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(15, 50), "perfect foam", pos="above", size="small", gap=2)
    f.curve((100 * X, FIT), color="accent", width=style.CURVE)
    for x, e in zip(X_SENS, EX):
        f.point(100 * x, float(e), r=1.8)
    c.label(f(30, float(EX[3])), f"{EX[3]:.2f}\\,\\mathrm{{K}}", pos="below left", size="small", gap=3)
