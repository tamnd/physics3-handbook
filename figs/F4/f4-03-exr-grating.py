"""F4, Chapter 3, fig:ftr-exr-grating. The pattern of a grating of five slits.

N = 5 slits of width d = 0.10 mm, s = 0.50 mm apart; lambda = 650 nm, L = 2.5 m, u = pi y/(lambda L). Against y in mm
from -20 to 20: sinc^2(u d) [sin(N u s)/(N sin(u s))]^2 (accent), I divided by N^2 times the peak of one slit, under
sinc^2(u d) (dashed). The bright peaks lie lambda L/s = 3.25 mm apart (asserted), the peak of order 5 falls on the
zero of the envelope at 16.25 mm, and between two bright peaks lie three weak ones (counted, asserted).
"""

import math

import numpy as np
from _f4_03 import sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, D, S, LAM, L = 5, 0.10e-3, 0.50e-3, 650e-9, 2.5
Y = np.linspace(-20, 20, 8001)
U = math.pi * Y * 1e-3 / (LAM * L)
ENV = sinc(U * D) ** 2
den = N * np.sin(U * S)
ARR = np.where(abs(den) < 1e-12, 1.0, np.sin(N * U * S) / np.where(abs(den) < 1e-12, 1.0, den)) ** 2
I = ENV * ARR
assert abs(1e3 * LAM * L / S - 3.25) < 1e-12
seg = (Y > 0.05) & (Y < 3.2)
ys = I[seg]
peaks = np.sum((ys[1:-1] > ys[:-2]) & (ys[1:-1] > ys[2:]))
assert peaks == 3

ALT = ("A graph of the light on the wall against the place from minus 20 to 20 millimetres. A dashed bell with "
       "zeros near minus and plus 16 millimetres covers a coloured curve of tall narrow peaks about 3 millimetres "
       "apart, whose tops touch the bell, with three small bumps between each two tall peaks.")


@figure("f4-03-exr-grating", size=(FULL, 1.8), alt=ALT)
def exr_grating(c):
    f = ph.Frame(c, (-20, 20), (0, 1.1), box=(0, 0, 4.4, 1.6))
    f.axes("y", "", "mm", "", xticks=[-16.25, -9.75, -3.25, 0, 3.25, 9.75, 16.25], yticks=[0, 0.5, 1],
           xticklabels=["-16.25", "-9.75", "-3.25", "0", "3.25", "9.75", "16.25"], grid=False)
    f.curve((Y, ENV), color="ink", width=style.CTRL, dash="dashed")
    f.curve((Y, I), color="accent", width=style.CURVE)
