"""F4, Chapter 5, fig:lpl-rc-charge. The capacitor of ex:lpl-rc-charge, charged from 1.0 V towards 5.0 V.

R = 10 kohm and C = 1.0 uF, so tau = RC = 10 ms. The answer v = 5 - 4 e^(-t/tau) volts (accent) over 50 ms, with the
dot at 4.0 V at t = tau ln 4 = 13.863 ms and the value 3.5285 V at t = tau (asserted). For comparison the charge from
0 V, 5 (1 - e^(-t/tau)) (ink, dashed), and the level 5 V (ink, dotted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAU = 1.0e4 * 1.0e-6
T = np.linspace(0, 0.05, 501)
V = 5 - 4 * np.exp(-T / TAU)
V0 = 5 * (1 - np.exp(-T / TAU))
T4 = TAU * math.log(4)
assert round(T4 * 1e3, 3) == 13.863 and round(5 - 4 / math.e, 4) == 3.5285

ALT = ("A graph of the capacitor voltage against time from 0 to 50 milliseconds. A coloured curve starts at 1 volt "
       "and bends up towards a dotted level at 5 volts, passing a dot at 4 volts near 14 milliseconds. A dashed "
       "curve starts at 0 and rises the same way, always below the coloured one, towards the same level.")


@figure("f4-05-rc-charge", size=(WIDE, 1.8), alt=ALT)
def rc_charge(c):
    f = ph.Frame(c, (0, 50), (0, 5.6), box=(0, 0, 3.4, 1.55))
    f.axes("t", "v", "ms", "V", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 1, 2, 3, 4, 5], grid=False)
    c.path([f(0, 5), f(50, 5)], color="ink", width=style.CTRL, dash="dotted")
    f.curve((T * 1e3, V0), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((T * 1e3, V), color="accent", width=style.CURVE)
    f.point(T4 * 1e3, 4.0, r=1.8)
    c.label(f(T4 * 1e3, 4.0), "13.86\\,\\mathrm{ms}", pos="below right", size="small", gap=3)
    c.text(f(32, 2.7), "from 1 V", size="small", color="accent")
    c.text(f(32, 1.6), "from 0 V", size="small")
