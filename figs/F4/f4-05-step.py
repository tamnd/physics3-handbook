"""F4, Chapter 5, fig:lpl-step. Two step responses of the circuit of the opening and their final values.

The 5.0 V step. (a) The capacitor: H_C(s) = 1/(LC s^2 + RC s + 1), H_C(0) = 1, so the final value is 5 V (dashed);
vstep(t) of _f4_05 (accent). (b) The resistor: H_R(s) = RC s/(LC s^2 + RC s + 1), with a zero at s = 0 and H_R(0) = 0,
so the final value is 0; v_R = 5 (2 alpha/omega_d) e^(-alpha t) sin omega_d t (accent), with the peak 2.0854 V at
t = atan(omega_d/alpha)/omega_d = 0.4163 ms (asserted, dot), equal to R C dv_C/dt (asserted to 1e-6 by a
difference quotient).
"""

import math

import numpy as np
from _f4_05 import ALPHA, C, R, WD, vstep

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-0.3e-3, 6e-3, 1261)
TP = np.clip(T, 0, None)
VR = np.where(T > 0, 5 * (2 * ALPHA / WD) * np.exp(-ALPHA * TP) * np.sin(WD * TP), 0.0)
T1 = math.atan(WD / ALPHA) / WD
V1 = 5 * (2 * ALPHA / WD) * math.exp(-ALPHA * T1) * math.sin(WD * T1)
assert round(T1 * 1e3, 4) == 0.4163 and round(V1, 4) == 2.0854
h = 1e-9
assert abs(R * C * float(vstep(np.array([T1 + h]))[0] - vstep(np.array([T1 - h]))[0]) / (2 * h) - V1) < 1e-6

ALT = ("Two graphs against time from 0 to 6 milliseconds. (a) The capacitor voltage rises, overshoots to about "
       "6.75 volts and settles on a dashed level at 5 volts. (b) The resistor voltage jumps up from 0 to a peak dot "
       "near 2.1 volts at 0.4 milliseconds, swings below zero and dies away to 0.")


@figure("f4-05-step", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def step(a, b):
    f = ph.Frame(a, (-0.3, 6), (0, 7.5), box=(0, 0, 2.2, 1.5))
    f.axes("t", "v_C", "ms", "V", xticks=[0, 2, 4, 6], yticks=[0, 5], grid=False)
    a.path([f(-0.3, 5), f(6, 5)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, vstep(T)), color="accent", width=style.CURVE)
    a.caption = "the capacitor, $H_C(0) = 1$"

    g = ph.Frame(b, (-0.3, 6), (-1, 2.5), box=(0, 0, 2.2, 1.5))
    g.axes("t", "v_R", "ms", "V", xticks=[0, 2, 4, 6], yticks=[-1, 0, 1, 2], grid=False, xat=-1)
    b.path([g(-0.3, 0), g(6, 0)], color="ink", width=style.CTRL, dash="dashed")
    g.curve((T * 1e3, VR), color="accent", width=style.CURVE)
    g.point(T1 * 1e3, V1, r=1.8)
    b.label(g(T1 * 1e3, V1), "2.09\\,\\mathrm{V}", pos="right", size="small", gap=4)
    b.caption = "the resistor, $H_R(0) = 0$"
