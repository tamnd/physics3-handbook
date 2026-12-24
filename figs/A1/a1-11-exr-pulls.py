"""A1, Chapter 11, fig:hub-exr-pulls (exr:hub-pulls). The pulls of the 988 supernova galaxies of fig:hub-modern-law:
the residual of each from the weighted fit of hubblefit (residuals-cf4-snia.csv) over its sigma, with the spread of
300 km/s for the peculiar velocities. Histogram in bins of 0.5, with the curve that a normal distribution of mean 0 and
standard deviation 1 would give for 988 values.

The program checks the numbers of the exercise: 708 pulls within 1, 930 within 2 and 11 beyond 3, from -3.45 to
6.88, with a mean of 0.035 and a standard deviation of 1.058.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import sim_residuals

P = np.array([r["pull"] for r in sim_residuals("cf4-snia")])
assert len(P) == 988 and (abs(P) < 1).sum() == 708 and (abs(P) < 2).sum() == 930 and (abs(P) > 3).sum() == 11
assert (round(P.min(), 2), round(P.max(), 2), round(P.mean(), 3), round(P.std(ddof=1), 3)) == (-3.45, 6.88, 0.035, 1.058)
EDGES = np.arange(-4.0, 7.5, 0.5)
COUNTS = np.histogram(P, EDGES)[0]
assert COUNTS.sum() == 988 and COUNTS.max() == 219 and EDGES[COUNTS.argmax()] == -0.5

ALT = ("A histogram of 988 pulls in bins of 0.5, from minus 4 to plus 7, with a smooth bell curve over it. The bars "
       "rise to a peak of 219 just below zero and fall on both sides, close to the curve, which peaks near 197. "
       "Low bars go on to the right beyond 3, out to a last galaxy near 7, where the curve is already at zero.")


@figure("a1-11-exr-pulls", size=(4.25, 2.4), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, (-4.0, 7.0), (0.0, 250.0), box=(0.0, 0.0, 3.7, 2.0))
    f.axes("p", "N", "", "", xticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7], yticks=[0, 50, 100, 150, 200],
           grid=False, over=(0.12, 0.1))
    for lo, n in zip(EDGES[:-1], COUNTS):
        if n:
            c.path([f(lo, 0), f(lo, n), f(lo + 0.5, n), f(lo + 0.5, 0)], color="series1", width=style.CTRL)
    xs = np.linspace(-4.0, 7.0, 221)
    ys = 988 * 0.5 * np.exp(-xs ** 2 / 2) / math.sqrt(2 * math.pi)
    c.path(f.pts(xs, ys), color="ink", width=style.CURVE)
