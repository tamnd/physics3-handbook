"""F4, Chapter 5, fig:lpl-exr-charged. A charged capacitor rings down through the circuit of the opening.

R = 200 ohm, L = 100 mH, C = 1.0 uF, no source, C charged to 5.0 V and no current at t = 0. Then v_C = 5 e^(-alpha t)
(cos omega_d t + (1/3) sin omega_d t) (accent), with alpha = 1000 1/s and omega_d = 3000 rad/s, inside the envelope
+-5 sqrt(10/9) e^(-alpha t) (dashed). It crosses zero at 0.63085 ms and has its minimum -1.7546 V at pi/omega_d =
1.0472 ms (asserted).
"""

import math

import numpy as np
from _f4_05 import ALPHA, WD

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 6e-3, 1201)
V = 5 * np.exp(-ALPHA * T) * (np.cos(WD * T) + np.sin(WD * T) / 3)
ENV = 5 * math.sqrt(10 / 9) * np.exp(-ALPHA * T)
TZ = (math.pi - math.atan(3)) / WD
TM = math.pi / WD
VM = -5 * math.exp(-ALPHA * TM)
assert round(TZ * 1e3, 5) == 0.63085 and round(VM, 4) == -1.7546 and abs(float(V.min()) - VM) < 1e-4

ALT = ("A graph of the capacitor voltage against time from 0 to 6 milliseconds. A coloured curve starts at 5 volts, "
       "falls through zero near 0.63 milliseconds to a minimum near minus 1.75 volts at about 1.05 milliseconds, "
       "and rings with shrinking swings round zero. Two dashed curves, mirror images, bound it from above and "
       "below.")


@figure("f4-05-exr-charged", size=(WIDE, 1.9), alt=ALT)
def exr_charged(c):
    f = ph.Frame(c, (0, 6), (-5.8, 5.8), box=(0, 0, 3.2, 1.65))
    f.axes("t", "v_C", "ms", "V", xticks=[0, 2, 4, 6], yticks=[-5, 0, 5], grid=False, xat=-5.8)
    c.path([f(0, 0), f(6, 0)], color="light", width=style.GRID)
    f.curve((T * 1e3, ENV), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, -ENV), color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, V), color="accent", width=style.CURVE)
    f.point(TZ * 1e3, 0, r=1.8)
    f.point(TM * 1e3, VM, r=1.8)
    c.path([f(TZ * 1e3 + 0.05, 0.25), f(1.22, 2.15)], color="muted", width=style.CTRL)   # a leader, clear of the curve
    c.label(f(1.22, 2.3), "0.631\\,\\mathrm{ms}", pos="right", size="small", gap=2)
    c.label(f(TM * 1e3, VM), "-1.75\\,\\mathrm{V}", pos="below right", size="small", gap=3)
