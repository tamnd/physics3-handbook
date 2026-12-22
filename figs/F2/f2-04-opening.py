"""F2, Chapter 4, fig:dis-opening. Two histograms of simulated readings (_f2_04, seed 20261223).

(a) The 10 000 accelerometer readings of a phone at rest, in bins 0.002 m/s^2 wide from 9.75 to 9.86 m/s^2: a bell
near 9.806 m/s^2. (b) The counts of a Geiger counter far from any source in 600 intervals of 1 s (mean 0.5): 357,
196, 42, 4 and 1 intervals with 0 to 4 counts, which is not a bell.
"""

import numpy as np

from _f2_04 import ACC, OPEN, hbar

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

EDGES = np.round(np.arange(9.75, 9.86 + 1e-9, 0.002), 3)
COUNT = np.histogram(ACC, bins=EDGES)[0]
OPEN_COUNT = np.bincount(OPEN)
assert COUNT.sum() == 10_000 and 600 < COUNT.max() < 700
assert OPEN_COUNT.tolist() == [357, 196, 42, 4, 1]

ALT = ("Simulated data, in two panels. (a) A histogram of 10 000 readings of acceleration, from 9.75 m/s^2 to 9.86 "
       "m/s^2, in narrow bars: a symmetric bell with its peak of about 630 readings near 9.806 m/s^2. (b) A histogram "
       "of the number of intervals of 1 s with 0, 1, 2, 3 and 4 counts: 357, 196, 42, 4 and 1. The tallest bar is at "
       "zero, and the bars fall away to the right.")


@figure("f2-04-opening", size=(FULL, 2.2), panels=2, share=False, ratios=(1.25, 1.0), alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (9.75, 9.86), (0, 700), box=(0, 0, 3.0, 2.0))
    f.axes("a", "", "m/s^2", "", xticks=(9.76, 9.78, 9.80, 9.82, 9.84), yticks=(0, 200, 400, 600), grid=False,
           over=0.12)
    for k, m in enumerate(COUNT):
        if m:
            hbar(a, f, EDGES[k], EDGES[k + 1], int(m), color="accent")
    a.caption = "accelerometer at rest"
    g = ph.Frame(b, (-0.5, 4.5), (0, 400), box=(0, 0, 2.4, 2.0))
    g.axes("k", "", "", "", xticks=range(5), yticks=(0, 100, 200, 300, 400), grid=False, over=0.12)
    for k, m in enumerate(OPEN_COUNT):
        hbar(b, g, k - 0.35, k + 0.35, int(m), color="accent")
        b.label(g(k, m), str(int(m)), pos="above", size="footnotesize", gap=2)
    b.caption = "counts in 1 s"
