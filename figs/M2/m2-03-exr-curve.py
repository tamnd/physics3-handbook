"""M2, Chapter 3, fig:rsn-exr-curve. A measured power curve to read (exr:rsn-read-curve).

An oscillator with f0 = 3.00 Hz and Q = 12 is driven at a set of frequencies from 2.5 to 3.5 Hz, and the mean power
that the drive gives is measured at each one. The points are the exact power of @eq:rsn-power with P_max = 40 mW,
times a random factor within 3 percent (a fixed seed), so that the reader must draw the curve by eye. The exact
half-power points are 2.878 and 3.128 Hz, a width of 0.250 Hz.
"""

import math

import numpy as np
from _m2_03 import half_power, power

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F0, Q, PMAX = 3.00, 12.0, 40.0
FS = np.round(np.arange(2.50, 3.501, 0.05), 2)
RNG = np.random.default_rng(31)
PS = PMAX * power(FS / F0, Q) * (1 + RNG.uniform(-0.03, 0.03, FS.size))
LO, HI = (F0 * h for h in half_power(Q))
assert round(LO, 3) == 2.878 and round(HI, 3) == 3.128 and abs(HI - LO - F0 / Q) < 1e-12

ALT = ("A graph of the mean power in milliwatts, from 0 to 45, against the drive frequency in hertz, from 2.5 to "
       "3.5, on a fine grid. Twenty-one measured points rise from about 2 milliwatts at the ends to a peak of "
       "about 40 milliwatts at 3.0 hertz, and lie on a smooth, narrow peak.")


@figure("m2-03-exr-curve", size=(FULL, 2.5), alt=ALT)
def exr_curve(c):
    f = ph.Frame(c, (2.5, 3.5), (0, 45), box=(0, 0, 8.0, 3.0))
    f.axes("f", r"\langle P\rangle", "Hz", "mW", xticks=[2.5 + 0.1 * i for i in range(11)],
           yticks=[0, 10, 20, 30, 40], over=0.2)
    for x in np.arange(2.5, 3.501, 0.02):
        c.segment(f(x, 0), f(x, 45), color="light", width=0.2)
    for y in range(0, 46, 2):
        c.segment(f(2.5, y), f(3.5, y), color="light", width=0.2)
    u = np.linspace(2.5, 3.5, 600)
    f.curve((u, PMAX * power(u / F0, Q)), color="muted", width=style.CTRL, dash="dashed")
    for x, y in zip(FS, PS, strict=True):
        f.point(float(x), float(y), color="accent", r=1.8)
