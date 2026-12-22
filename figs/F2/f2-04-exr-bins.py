"""F2, Chapter 4, fig:dis-exr-bins (exr:dis-bins). 100 simulated timings of one swing of a pendulum (seed 20261224:
Gaussian, mean 1.797 s, standard deviation 0.07 s), as a histogram in ten bins of 0.04 s from 1.60 s to 2.00 s with
the counts written above the bars. The asserts check the counts, the mean of the readings 1.7983 s and the mean of
the histogram from the bin centres 1.8004 s that the exercise and its solution use.
"""

import numpy as np

from _f2_04 import hbar

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

_RNG = np.random.default_rng(20261224)
TIMES = _RNG.normal(1.797, 0.07, 100)
EDGES = np.round(np.arange(1.60, 2.00 + 1e-9, 0.04), 2)
COUNTS = np.histogram(TIMES, bins=EDGES)[0]
assert COUNTS.tolist() == [1, 0, 8, 22, 25, 14, 16, 10, 3, 1]
assert round(float(TIMES.mean()), 4) == 1.7983
assert round(float((COUNTS * (EDGES[:-1] + 0.02)).sum() / 100), 4) == 1.8004

ALT = ("Simulated data. A histogram of time from 1.60 s to 2.00 s in ten bars, each 0.04 s wide, with the counts 1, 0, "
       "8, 22, 25, 14, 16, 10, 3 and 1 written above them. The tallest bar, 25, is from 1.76 s to 1.80 s.")


@figure("f2-04-exr-bins", size=(WIDE, 2.2), alt=ALT)
def exr_bins(c):
    f = ph.Frame(c, (1.58, 2.02), (0, 30), box=(0, 0, 3.6, 1.9))
    f.axes("t", "n_j", "s", "", xticks=(1.60, 1.68, 1.76, 1.84, 1.92, 2.00),
           xticklabels=("1.60", "1.68", "1.76", "1.84", "1.92", "2.00"), yticks=(0, 10, 20, 30), grid=False, over=0.1)
    for j, n in enumerate(COUNTS):
        if n:
            hbar(c, f, EDGES[j], EDGES[j + 1], int(n), color="accent")
        c.label(f(EDGES[j] + 0.02, int(n)), str(int(n)), pos="above", size="footnotesize", gap=2)
