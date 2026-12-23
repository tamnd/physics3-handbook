"""F2, Chapter 4, fig:dis-exr-steps (exr:dis-steps). The 10 000 simulated accelerometer readings of _f2_04 rounded
to the steps of a converter with 4096 steps to g = 9.80665 m/s^2, one step 0.0023942 m/s^2, as a histogram in bins
0.0010 m/s^2 wide from 9.76 m/s^2 to 9.85 m/s^2. Each step falls in one bin, and two or three bins lie between
neighbouring steps, so tall and empty bars alternate in an irregular comb whose tops follow a bell. The asserts check
the step and the comb.
"""

import numpy as np

from _f2_04 import ACC, hbar

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

STEP = 9.80665 / 4096
ROUNDED = np.round(ACC / STEP) * STEP
EDGES = np.round(np.arange(9.76, 9.85 + 1e-9, 0.001), 3)
COUNTS = np.histogram(ROUNDED, bins=EDGES)[0]
assert round(STEP, 4) == 0.0024 and round(STEP, 7) == 0.0023942
_mid = (EDGES[:-1] > 9.79) & (EDGES[:-1] < 9.82)
assert np.mean(COUNTS[_mid] == 0) > 0.5 and COUNTS.max() < 1000

ALT = ("Simulated data. A histogram of acceleration from 9.76 m/s^2 to 9.85 m/s^2 in narrow bins. Tall bars are "
       "separated by one or two empty bins, in an irregular comb across the whole range, and the tops of the tall "
       "bars rise and fall along a bell with its peak near 9.806 m/s^2.")


@figure("f2-04-exr-steps", size=(WIDE, 2.2), alt=ALT)
def exr_steps(c):
    f = ph.Frame(c, (9.76, 9.85), (0, 1000), box=(0, 0, 3.6, 1.9))
    f.axes("a", "n_j", "m/s^2", "", xticks=(9.76, 9.78, 9.80, 9.82, 9.84),
           xticklabels=("9.76", "9.78", "9.80", "9.82", "9.84"), yticks=(0, 500, 1000), grid=False, over=0.1)
    for j, n in enumerate(COUNTS):
        if n:
            hbar(c, f, EDGES[j], EDGES[j + 1], int(n), color="accent")
