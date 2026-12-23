"""F4, Chapter 5, fig:lpl-damping. The poles of the circuit of the opening as R changes, and the step.

L = 100 mH, C = 1.0 uF. (a) The s plane in units of 1000 1/s. The poles -alpha +- sqrt(alpha^2 - omega_0^2) with
alpha = R/2L lie on the circle |s| = omega_0 = 3162.3 1/s (dashed) while R < R_c = 2 sqrt(L/C) = 632.46 ohm, meet at
-omega_0 (dot) and then split along the real axis (solid). The accent crosses mark R = 200 ohm: -1000 +- 3000i.
(b) The step of 5.0 V over 0 to 4 ms: at 200 ohm (accent, vstep of _f4_05), at R_c (ink, solid) 5[1 - (1 +
omega_0 t) e^(-omega_0 t)], and at 1500 ohm (ink, dotted) with the poles -699.26 and -14300.7 1/s (asserted). The
level of 5 V is dashed.
"""

import math

import numpy as np
from _f4_05 import ALPHA, C, L, V0, W0, WD, cross, splane, vstep

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RC = 2 * math.sqrt(L / C)
assert round(RC, 2) == 632.46 and round(W0, 1) == 3162.3
R2 = 1500.0
D = math.sqrt((R2 / L) ** 2 - 4 / (L * C))
P1, P2 = (-R2 / L + D) / 2, (-R2 / L - D) / 2
assert round(P1, 2) == -699.26 and round(P2, 1) == -14300.7
T = np.linspace(0, 4e-3, 801)
VRING = vstep(T)
VCRIT = V0 * (1 - (1 + W0 * T) * np.exp(-W0 * T))
VOVER = V0 * (1 + (P2 * np.exp(P1 * T) - P1 * np.exp(P2 * T)) / (P1 - P2))
K = W0 / 1000
TH = np.linspace(math.pi / 2, 3 * math.pi / 2, 181)

ALT = ("(a) A plane with the axes Re s and Im s, on a scale of thousands per second. A dashed half circle of radius "
       "3.16 runs left of the vertical axis from plus 3.16 i to minus 3.16 i. A dot sits where it meets the real "
       "axis at minus 3.16, and a thick line runs along the real axis from minus 7 to 0. Two coloured crosses sit "
       "on the circle at minus 1 plus and minus 3 i. (b) A graph of the capacitor voltage against time from 0 to 4 "
       "milliseconds, with a dashed level at 5 volts. A coloured curve overshoots to about 6.75 volts and rings. A "
       "solid curve rises to 5 volts without passing it. A dotted curve rises more slowly.")


@figure("f4-05-damping", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def damping(a, b):
    a.view(-8.4, 2.0, -4.6, 5.0)
    splane(a, -7.5, 1.0, -4.0, 4.0, xticks=[-6, -K], yticks=[-K, K], xticklabels=["-6", ""],
           yticklabels=["-\\omega_0", "\\omega_0"], zero="", yside="right")
    a.path([(-7.5, 0), (0, 0)], color="ink", width=style.CURVE)
    a.path(list(zip(K * np.cos(TH), K * np.sin(TH))), color="ink", width=style.VECTOR, dash="dashed")
    a.point((-K, 0), r=2.0)
    a.label((-K, 0), "-\\omega_0", pos="above left", size="small", gap=3)
    for y in (WD / 1000, -WD / 1000):
        cross(a, (-ALPHA / 1000, y), 0.22)
    a.caption = "the poles, in $\\mathrm{ms^{-1}}$"

    f = ph.Frame(b, (0, 4), (0, 7.5), box=(0, 0, 2.6, 1.6))
    f.axes("t", "v_C", "ms", "V", xticks=[0, 1, 2, 3, 4], yticks=[0, 5], grid=False)
    b.path([f(0, 5), f(4, 5)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, VOVER), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((T * 1e3, VCRIT), color="ink", width=style.VECTOR)
    f.curve((T * 1e3, VRING), color="accent", width=style.CURVE)
    b.label(f(1.2, 6.75), "200\\,\\Omega", pos="right", size="small", color="accent")
    b.label(f(1.75, 4.1), "R_\\mathrm{c}", pos="center", size="small", gap=0)
    b.label(f(2.3, 2.6), "1500\\,\\Omega", pos="right", size="small")
    b.caption = "the step"
