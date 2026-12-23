"""F4, Chapter 5, fig:lpl-initial. The free ring of the circuit of the opening from two kinds of start.

No source: v'' + 2 alpha v' + omega_0^2 v = 0 with alpha = 1000 1/s, omega_0^2 = 1e7 1/s^2 (_f4_05). Its transform
is V = (s v0 + 2 alpha v0 + v0')/(s^2 + 2 alpha s + omega_0^2), with v0' = i0/C. From v0 = 5 V and i0 = 0 (ink,
solid): 5 e^(-alpha t)(cos omega_d t + (alpha/omega_d) sin omega_d t). From v0 = 0 and i0 = 10 mA, so v0' = 1e4 V/s
(ink, dashed): (v0'/omega_d) e^(-alpha t) sin omega_d t, with the amplitude 3.3333 V (asserted). From both (accent):
their sum, checked against a direct integration of the equation (RK4 on a step of 0.1 us, to 1e-6 V).
"""

import numpy as np
from _f4_05 import ALPHA, C, W0, WD

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 6e-3, 1201)
E = np.exp(-ALPHA * T)
VA = 5 * E * (np.cos(WD * T) + ALPHA / WD * np.sin(WD * T))
DV0 = 10e-3 / C
assert abs(DV0 / WD - 10 / 3) < 1e-12
VB = DV0 / WD * E * np.sin(WD * T)
VS = VA + VB


def rk4(v, dv, h, n):
    def f(y):
        return np.array([y[1], -2 * ALPHA * y[1] - W0 * W0 * y[0]])
    y = np.array([v, dv])
    for _ in range(n):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return y[0]


assert abs(rk4(5.0, DV0, 1e-7, 10000) - VS[200]) < 1e-6

ALT = ("A graph of the capacitor voltage against time from 0 to 6 milliseconds. A solid curve starts at 5 volts "
       "with a flat start and swings down below zero, ringing and shrinking. A dashed curve starts at 0 with a steep "
       "rise to about 2 volts and rings the same way. A coloured curve, their sum, starts at 5 volts with the steep "
       "slope of the dashed one. All three ring at the same rate and fade out together.")


@figure("f4-05-initial", size=(WIDE, 1.9), alt=ALT)
def initial(c):
    f = ph.Frame(c, (0, 6), (-3, 6.5), box=(0, 0, 3.4, 1.65))
    f.axes("t", "v", "ms", "V", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-2, 0, 2, 4, 6], grid=False, xat=-3)
    c.path([f(0, 0), f(6, 0)], color="light", width=style.GRID)
    f.curve((T * 1e3, VA), color="ink", width=style.VECTOR)
    f.curve((T * 1e3, VB), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((T * 1e3, VS), color="accent", width=style.CURVE)
    c.text(f(3.3, 4.6), "from $v_0$ (solid), from $i_0$ (dashed)", size="small")
    c.text(f(3.3, 3.5), "from both", size="small", color="accent")
