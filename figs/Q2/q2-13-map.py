"""Q2, Chapter 13, fig:tdp-map. The probability of state 2 against the detuning and the time, as a map.
"""

import math
import os
import sys

from phb.figlib import figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near, rabi  # noqa: E402

NX, NY, SHADES = 90, 50, 9
D, T = 6.0, 3.0  # the detuning in units of the strength; the time in units of pi over the strength
assert near(rabi(1, 0, math.pi), 1, 9) and near(rabi(1, 0, 2 * math.pi), 0, 9)
ALT = ("A map with the detuning from minus 6 to 6 to the right and the time from 0 to 3 upward. In the middle column dark and white spots "
       "follow each other: dark at the time 1, white at 2, dark at 3. To both sides narrow grey arcs lie closer and closer and fade. "
       "A dashed red line runs level at the time 1.")


@figure("q2-13-map", size=(4.4, 3.0), alt=ALT)
def shades(c):
    f = ph.Frame(c, (-D, D), (0, T), box=(0, 0, 9, 5.4))
    dx, dy = 2 * D / NX, T / NY
    for j in range(NY):
        row = [round(SHADES * rabi(1, -D + (i + 0.5) * dx, math.pi * (j + 0.5) * dy)) for i in range(NX)]
        i = 0
        while i < NX:
            k = i
            while k < NX and row[k] == row[i]:
                k += 1
            if row[i]:
                x0, x1, y0, y1 = -D + i * dx, -D + k * dx, j * dy, (j + 1) * dy
                c.region([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], color="ink", k=1 - 0.9 * row[i] / SHADES)
            i = k
    f.axes(r"\delta/\Omega", r"\Omega t/\pi", "", "", xticks=(-6, -3, 0, 3, 6), yticks=(0, 1, 2, 3), grid=False, over=(0.35, 0.3))
    c.path([f(-D, T), f(D, T), f(D, 0)], color="muted", width=style.AXIS)
    c.segment(f(-D, 1), f(D, 1), color="accent", width=style.VECTOR, dash="dashed")
