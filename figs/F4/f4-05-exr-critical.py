"""F4, Chapter 5, fig:lpl-exr-critical. The step of the circuit of the opening for three resistances.

L = 100 mH, C = 1.0 uF, a step of 5.0 V. R = 200 ohm (ink, solid): vstep of _f4_05, which leaves the band within 2 %
of 5 V for the last time at 3.536 ms. R = 2 sqrt(L/C) = 632.46 ohm, critical (accent): 5 [1 - (1 + omega_0 t)
e^(-omega_0 t)], within 2 % from 1.8448 ms. R = 2000 ohm (ink, dashed): poles -513.17 and -19486.83 1/s, within 2 %
from 7.675 ms. All asserted; the critical curve is checked against the limit of the two-pole formula.
"""

import math

import numpy as np
from _f4_05 import C, L, V0, W0, vstep

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

RC = 2 * math.sqrt(L / C)
assert round(RC, 2) == 632.46
T = np.linspace(0, 8e-3, 1601)
VCRIT = V0 * (1 - (1 + W0 * T) * np.exp(-W0 * T))
R2 = 2000.0
D = math.sqrt((R2 / L) ** 2 - 4 / (L * C))
P1, P2 = (-R2 / L + D) / 2, (-R2 / L - D) / 2
assert round(P1, 2) == -513.17 and round(P2, 2) == -19486.83
VOVER = V0 * (1 + (P2 * np.exp(P1 * T) - P1 * np.exp(P2 * T)) / (P1 - P2))
VRING = vstep(T)


def last_out(v):
    out = np.where(np.abs(v - V0) > 0.02 * V0)[0]
    return T[out[-1]] * 1e3


assert abs(last_out(VCRIT) - 1.8448) < 0.006 and abs(last_out(VOVER) - 7.675) < 0.006
assert abs(last_out(VRING) - 3.536) < 0.006
EPS = 1e-3
DE = math.sqrt(W0 ** 2 * (1 + EPS) ** 2 - W0 ** 2)
Q1, Q2 = -W0 * (1 + EPS) + DE, -W0 * (1 + EPS) - DE
NEAR = V0 * (1 + (Q2 * np.exp(Q1 * T) - Q1 * np.exp(Q2 * T)) / (Q1 - Q2))
assert float(np.abs(NEAR - VCRIT).max()) < 0.01

ALT = ("A graph of the capacitor voltage against time from 0 to 8 milliseconds, with three curves that all end "
       "near 5 volts. A solid one overshoots to about 6.75 and rings. A coloured one rises fastest to 5 without "
       "passing it. A dashed one creeps up slowly and is still below 5 at 8 milliseconds.")


@figure("f4-05-exr-critical", size=(WIDE, 1.8), alt=ALT)
def exr_critical(c):
    f = ph.Frame(c, (0, 8), (0, 7.5), box=(0, 0, 3.4, 1.55))
    f.axes("t", "v_C", "ms", "V", xticks=[0, 2, 4, 6, 8], yticks=[0, 5], grid=False)
    c.path([f(0, 5), f(8, 5)], color="light", width=style.GRID)
    f.curve((T * 1e3, VRING), color="ink", width=style.VECTOR)
    f.curve((T * 1e3, VOVER), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((T * 1e3, VCRIT), color="accent", width=style.CURVE)
    c.label(f(1.3, 6.75), "200\\,\\Omega", pos="right", size="small")
    c.label(f(1.05, 3.8), "632\\,\\Omega", pos="right", size="small", color="accent")
    c.label(f(3.6, 2.9), "2000\\,\\Omega", pos="right", size="small")
