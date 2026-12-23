"""A1, Chapter 11, fig:hub-exr-leavitt (exr:hub-leavitt-read). Leavitt's 25 Cepheids of the Small Magellanic Cloud
(leavitt1912, data/A1/leavitt1912) at mean light, the mean of the magnitudes at maximum and minimum, against
log10 P, on a fine grid for reading off: the grid lines are 0.1 apart in log10 P and 0.2 apart in magnitude. The
line is the least-squares fit m = 16.16 - 2.03 log10 P (leavitt_fit("mid") of _a1_11, rms 0.22 mag).

The program checks the numbers of the answer: m = 14.13 at P = 10 days, and log10 P = 1.56, P = 36 days, at
m = 13.0.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import leavitt, leavitt_fit

D = leavitt()
X = np.array([math.log10(r["period_d"]) for r in D])
Y = np.array([(r["mag_max"] + r["mag_min"]) / 2 for r in D])
A, B, RMS = leavitt_fit("mid")
assert round(A, 2) == 16.16 and round(B, 2) == -2.03 and round(RMS, 2) == 0.22
assert round(A + B, 2) == 14.13
LP = (13.0 - A) / B
assert round(LP, 2) == 1.56 and round(10 ** LP) == 36

ALT = ("A graph of the mean photographic magnitude of 25 Cepheids, 17 at the bottom and 11 at the top, against the "
       "logarithm of the period from 0 to 2.2, on a fine grid. The dots follow a straight line that rises from "
       "magnitude 16.2 at log P = 0 to about 11.7 at log P = 2.2.")


@figure("a1-11-exr-leavitt", size=(4.25, 2.8), aspect="auto", alt=ALT)
def read(c):
    f = ph.Frame(c, (0.0, 2.2), (17.0, 11.0), box=(0.0, 0.0, 3.5, 2.3))
    for x in np.arange(0.1, 2.21, 0.1):
        c.path([f(x, 17.0), f(x, 11.0)], color="light", width=style.GRID)
    for y in np.arange(16.8, 10.99, -0.2):
        c.path([f(0.0, y), f(2.2, y)], color="light", width=style.GRID)
    f.axes(r"\log_{10} P", "m", "", "", xticks=[0, 0.5, 1, 1.5, 2], xticklabels=["0", "0.5", "1", "1.5", "2"],
           yticks=[17, 16, 15, 14, 13, 12, 11], grid=False, over=(0.12, 0.1))
    f.curve(lambda x: A + B * x, 0.0, 2.2, color="ink", width=style.VECTOR)
    for x, y in zip(X, Y):
        f.point(x, y, color="series1", r=1.4)
