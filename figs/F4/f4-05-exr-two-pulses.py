"""F4, Chapter 5, fig:lpl-exr-two-pulses. Two pulses on the RC circuit.

tau = RC = 1.0 ms; pulses of 5.0 V from 1 to 2 ms and from 3 to 4 ms. The capacitor voltage (accent) is the sum of
four shifted step responses. The first peak is 5(1 - 1/e) = 3.1606 V at 2 ms; at 3 ms it holds 3.1606/e = 1.1627 V;
the second peak is 3.1606 + 1.1627/e = 3.5883 V at 4 ms, where 1.1627/e = 0.4277 V (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 7, 701)


def step(t):
    return np.where(t > 0, 5.0 * (1 - np.exp(-np.clip(t, 0, None))), 0.0)


V = step(T - 1) - step(T - 2) + step(T - 3) - step(T - 4)
P1 = 5 * (1 - math.exp(-1))
P2 = P1 + P1 * math.exp(-2)
assert round(P1, 4) == 3.1606 and round(P2, 4) == 3.5883 and round(P1 * math.exp(-2), 4) == 0.4277
assert abs(float(V.max()) - P2) < 1e-9

ALT = ("A graph of voltage against time from 0 to 7 milliseconds. The input is two square pulses of 5 volts, from 1 "
       "to 2 and from 3 to 4 milliseconds. A coloured curve rises during each pulse and decays after it. Its first "
       "peak, 3.16 volts, is marked by a dashed level, and its second peak, 3.59 volts, stands above that level.")


@figure("f4-05-exr-two-pulses", size=(WIDE, 1.8), alt=ALT)
def exr_two_pulses(c):
    f = ph.Frame(c, (0, 7), (0, 6), box=(0, 0, 3.2, 1.55))
    f.axes("t", "v", "ms", "V", xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[0, 5], grid=False)
    f.curve(([0, 1, 1, 2, 2, 3, 3, 4, 4, 7], [0, 0, 5, 5, 0, 0, 5, 5, 0, 0]), color="ink", width=style.VECTOR)
    c.path([f(0, P1), f(7, P1)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T, V), color="accent", width=style.CURVE)
    f.point(2, P1, r=1.8)
    f.point(4, P2, r=1.8)
    c.label(f(4, P2), "3.59\\,\\mathrm{V}", pos="right", size="small", gap=4)
    c.label(f(2, P1), "3.16\\,\\mathrm{V}", pos="above left", size="small", gap=3)
