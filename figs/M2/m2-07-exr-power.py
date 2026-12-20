"""M2, Chapter 7, fig:trw-exr-power, for exr:trw-power-history.

The power P(t) = Z w^2 = Z omega^2 A^2 sin^2(omega t) that a harmonic wave carries past one point (eq:trw-power), on a
rope of 0.10 kg/m at 40 N (Z = 2.0 kg/s, v = 20 m/s), at f = 4.0 Hz and A = 2.0 cm, over 0.50 s. The power has the
period 0.125 s, half the period of the wave, and the largest value Z omega^2 A^2 = 0.505 W, which the reader reads as
about 0.50 W on the grid; the mean is 0.25 W.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

MU, FT, F, A = 0.10, 40.0, 4.0, 0.020
Z = math.sqrt(MU * FT)
W = 2 * math.pi * F
PMAX = Z * W ** 2 * A ** 2
assert abs(Z - 2.0) < 1e-12 and abs(PMAX - 0.505) < 1e-3

ALT = ("A graph of the power, from 0 to 0.6 watts, against the time, from 0 to 0.5 seconds, on a grid. The curve "
       "rises and falls smoothly between 0 and about 0.5 watts. It has four equal peaks, at 0.0625, 0.1875, 0.3125 "
       "and 0.4375 seconds, and it touches zero at 0, 0.125, 0.25, 0.375 and 0.5 seconds.")


@figure("m2-07-exr-power", size=(WIDE, 2.2), alt=ALT)
def power(c):
    f = ph.Frame(c, (0, 0.5), (0, 0.6), box=(0, 0, 3.6, 1.8))
    f.axes("t", "P", "s", "W", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    f.curve(lambda t: PMAX * math.sin(W * t) ** 2, 0, 0.5, n=400)
