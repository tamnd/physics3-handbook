"""F2, Chapter 4, fig:dis-normal-plot. Normal probability plots of three sets of 50 simulated readings (seed 20261231).

Each set is centred on 9.806 m/s^2 with the standard deviation 0.0127 m/s^2 of the phone of _f2_04: (a) Gaussian
errors; (b) rectangular errors of the same standard deviation; (c) errors from a Student t distribution with three
degrees of freedom, scaled to the same standard deviation. The k-th smallest reading is plotted against the Gaussian
quantile z_k of (k - 1/2)/50, with the line mu + sigma z. The asserts check what the caption says of each panel.
"""

import math

import numpy as np

from _f2_04 import CENTRE, SIG, zq

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 50
_RNG = np.random.default_rng(20261231)
GAUSS = np.sort(CENTRE + SIG * _RNG.normal(0, 1, N))
RECT = np.sort(CENTRE + SIG * math.sqrt(3) * _RNG.uniform(-1, 1, N))
HEAVY = np.sort(CENTRE + SIG * _RNG.standard_t(3, N) / math.sqrt(3))
Z = np.array([zq((k + 0.5) / N) for k in range(N)])
LINE = CENTRE + SIG * Z

assert np.corrcoef(Z, GAUSS)[0, 1] > 0.98 and float(np.max(np.abs(GAUSS - LINE))) < 2 * SIG
assert RECT[0] > LINE[0] and RECT[-1] < LINE[-1] and RECT[1] > LINE[1] and RECT[-2] < LINE[-2]
assert HEAVY[0] < LINE[0] and HEAVY[-1] > LINE[-1] and HEAVY[1] < LINE[1] and HEAVY[-2] > LINE[-2]
Y0, Y1 = 9.73, 9.88
assert Y0 < min(GAUSS[0], RECT[0], HEAVY[0]) and max(GAUSS[-1], RECT[-1], HEAVY[-1]) < Y1

ALT = ("Simulated data, in three panels. Each plots 50 readings of acceleration, from 9.74 m/s^2 to 9.87 m/s^2, "
       "against a quantile z from -2.5 to 2.5, with a straight rising line. (a) The points lie along the line. (b) "
       "The points at both ends lie closer to the middle than the line. (c) The points at both ends lie farther "
       "from the middle than the line: the lowest below it and the highest above it.")


@figure("f2-04-normal-plot", size=(FULL, 2.1), panels=3, share=False, alt=ALT)
def normal_plot(a, b, c):
    for cv, data, name in ((a, GAUSS, "Gaussian"), (b, RECT, "rectangular"), (c, HEAVY, "heavy tails")):
        f = ph.Frame(cv, (-2.6, 2.6), (Y0, Y1), box=(0, 0, 1.55, 1.8))
        f.axes("z_k", "a", "", "m/s^2", xticks=(-2, 0, 2), yticks=(9.76, 9.80, 9.84), grid=False, over=0.1,
               yticklabels=("9.76", "9.80", "9.84"))
        f.curve(lambda z: CENTRE + SIG * z, -2.5, 2.5, color="muted", width=style.CTRL)
        for z, x in zip(Z, data):
            cv.point(f(z, x), r=1.3, color="accent")
        cv.caption = name
