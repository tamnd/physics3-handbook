"""F4, Chapter 5, fig:lpl-exr-rl. The current of exr:lpl-rl-switch after a switch closes on a coil.

R = 50 ohm, L = 0.10 H and 5.0 V: L i' + R i = 5 V, so i = 0.10 (1 - e^(-t/tau)) A with tau = L/R = 2.0 ms (accent),
over 12 ms in mA, with the final 100 mA (dashed) and the dot at 90 mA at t = tau ln 10 = 4.605 ms (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

R, L, V = 50.0, 0.10, 5.0
TAU = L / R
T = np.linspace(0, 12e-3, 601)
I = V / R * (1 - np.exp(-T / TAU))
T90 = TAU * math.log(10)
assert round(TAU * 1e3, 3) == 2.0 and round(T90 * 1e3, 3) == 4.605

ALT = ("A graph of the current in milliamperes against time from 0 to 12 milliseconds. A coloured curve rises "
       "from 0, steeply at first, and bends over towards a dashed level at 100, passing a dot at 90 near 4.6 "
       "milliseconds.")


@figure("f4-05-exr-rl", size=(WIDE, 1.7), alt=ALT)
def exr_rl(c):
    f = ph.Frame(c, (0, 12), (0, 115), box=(0, 0, 3.4, 1.45))
    f.axes("t", "i", "ms", "mA", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 50, 100], grid=False)
    c.path([f(0, 100), f(12, 100)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, I * 1e3), color="accent", width=style.CURVE)
    f.point(T90 * 1e3, 90, r=1.8)
    c.label(f(T90 * 1e3, 90), "4.61\\,\\mathrm{ms}", pos="below right", size="small", gap=3)
