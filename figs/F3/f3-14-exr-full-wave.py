"""F3, Chapter 14, fig:fsr-exr-full-wave. The output of a full-wave rectifier on the mains.

The mains sine V0 sin(2 pi 50 t) (dashed) and its full-wave rectified form V0 |sin(2 pi 50 t)| (accent), over 40 ms.
The rectified wave repeats every 10 ms. Its mean, 2 V0/pi = 0.637 V0, is the grey line (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

TMS = np.linspace(0, 40, 1601)
MAINS = np.sin(2 * math.pi * 50 * TMS / 1000)
RECT = np.abs(MAINS)
assert abs(np.mean(RECT[:-1]) - 2 / math.pi) < 1e-4

ALT = ("A graph of voltage, as a fraction of the peak, against time from 0 to 40 milliseconds. A dashed sine of "
       "period 20 milliseconds swings between minus 1 and 1. The rectified wave in the accent colour is the same "
       "sine with its negative halves turned up: a row of arches of height 1, one every 10 milliseconds. A grey "
       "horizontal line at 0.64 marks its mean.")


@figure("f3-14-exr-full-wave", size=(3.6, 1.9), alt=ALT)
def full_wave(c):
    f = ph.Frame(c, (0, 40), (-1.2, 1.2), box=(0, 0, 3.0, 1.5))
    f.axes("", "", xticks=(0, 10, 20, 30, 40), yticks=(-1, 0, 1), xat=-1.2)
    c.path([f(0, 0), f(40, 0)], color="light", width=style.GRID)
    c.label(f(0, 1.2) + (0, 0.15), r"V/V_0", pos="right", gap=2)
    c.label(f(40, -1.2) + (0.2, 0), r"t\;(\mathrm{ms})", pos="right", gap=2)
    c.path([f(0, 2 / math.pi), f(40, 2 / math.pi)], color="muted", width=style.CTRL)
    f.curve((TMS, MAINS), color="ink", width=style.CTRL, dash="dashed")
    f.curve((TMS, RECT), color="accent", width=style.VECTOR)
