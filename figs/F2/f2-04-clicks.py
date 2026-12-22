"""F2, Chapter 4, fig:dis-clicks. Simulated clicks of a counter at a steady rate of 0.5 per second (seed 20261235).

The number of clicks in 120 s is drawn from a Poisson distribution of mean 60, and their times are then spread
uniformly over the 120 s, which gives a Poisson process. (a) The clicks as ticks on a time line, in twelve intervals
of 10 s, with the count of each above it; (b) the histogram of the twelve counts. The asserts check the counts that
the text quotes: 5 on average, 2 in one interval and 9 in another.
"""

import numpy as np

from _f2_04 import hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

_RNG = np.random.default_rng(20261235)
TIMES = np.sort(_RNG.uniform(0, 120, _RNG.poisson(60)))
COUNTS = np.histogram(TIMES, bins=np.arange(0, 121, 10))[0]
HIST = np.bincount(COUNTS, minlength=11)
assert COUNTS.tolist() == [5, 9, 6, 2, 3, 5, 4, 9, 5, 4, 4, 4]
assert COUNTS.mean() == 5 and COUNTS.min() == 2 and COUNTS.max() == 9

ALT = ("Simulated data, in two panels. (a) A time line from 0 s to 120 s with 60 short vertical ticks at uneven "
       "places, divided by longer marks into twelve intervals of 10 s. Above the intervals are the counts 5, 9, 6, 2, "
       "3, 5, 4, 9, 5, 4, 4, 4. (b) A histogram of these twelve counts against the count from 0 to 10: one interval "
       "each with 2 and 3, four with 4, three with 5, one with 6 and two with 9.")


@figure("f2-04-clicks", size=(FULL, 2.0), panels=2, share=False, ratios=(1.6, 1.0), alt=ALT)
def clicks(a, b):
    f = ph.Frame(a, (0, 120), (0, 1), box=(0, 0, 3.1, 1.0))
    a.segment(f(0, 0), f(120, 0), color="ink", width=style.AXIS)
    for t in TIMES:
        a.segment(f(t, 0), f(t, 0.32), color="accent", width=style.CTRL)
    for j in range(13):
        a.segment(f(10 * j, -0.12), f(10 * j, 0.5), color="muted", width=style.AXIS)
    for j, n in enumerate(COUNTS):
        a.label(f(10 * j + 5, 0.5), str(int(n)), pos="above", gap=2)
    for t in (0, 60, 120):
        a.label(f(t, -0.12), str(t), pos="below", size="footnotesize", gap=2)
    a.label(f(120, 0), r"t\ (\mathrm{s})", pos="right", gap=4)
    a.caption = "clicks in 120 s"
    g = ph.Frame(b, (-0.5, 10.5), (0, 4.5), box=(0, 0, 2.0, 1.6))
    g.axes("k", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 1, 2, 3, 4), grid=False, over=0.1)
    for k, m in enumerate(HIST):
        if m:
            hbar(b, g, k - 0.38, k + 0.38, int(m), color="accent")
    b.caption = "counts in 10 s"
