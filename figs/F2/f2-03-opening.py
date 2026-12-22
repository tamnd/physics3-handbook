"""F2, Chapter 3, fig:rep-opening. Twenty simulated hand timings of one swing, and twenty means of ten timings each.

(a) The twenty timings of the text (_f2_03.ONE), from 1.59 s to 1.91 s, as a dot plot. (b) Twenty means, each of ten
new simulated timings from the same model (seed 20261256), on the same scale. The experimental standard deviation of
the means is asserted to be between 2.5 and 4 times smaller than that of the single timings, and the range of the
means about three times narrower. The dashed line is the period from the phone, 1.7952 s.
"""

import numpy as np

from _f2_03 import ONE, T_PHONE, dotplot, stats, timings

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RNG = np.random.default_rng(20261256)
MEANS = [float(timings(RNG, 10).mean()) for _ in range(20)]
X0, X1 = 1.55, 1.95
assert min(ONE) == 1.59 and max(ONE) == 1.91
assert X0 < min(MEANS) and max(MEANS) < X1
_r = (max(ONE) - min(ONE)) / (max(MEANS) - min(MEANS))
assert 2.4 < _r < 3.6, _r
assert 2.5 < stats(ONE)[1] / stats(MEANS)[1] < 4

ALT = ("Simulated data, in two panels on one horizontal scale of time from 1.55 s to 1.95 s. (a) Twenty dots, one for "
       "each timing of one swing, stacked where they are close, spread from 1.59 s to 1.91 s. (b) Twenty dots, one "
       "for each mean of ten timings, spread over a range about three times narrower near 1.80 s. A dashed vertical "
       "line at 1.795 s crosses both panels.")


@figure("f2-03-opening", size=(FULL, 2.4), panels=2, cols=1, alt=ALT)
def opening(a, b):
    for c, xs, name, d in ((a, ONE, "single timings", 0.005), (b, MEANS, "means of ten", 0.0055)):
        f = ph.Frame(c, (X0, X1), (0, 6), box=(0, 0, 4.4, 0.55))
        f.axes("t", "", "s", "", xticks=(1.6, 1.7, 1.8, 1.9), yticks=[], grid=False, over=0.1)
        dotplot(c, f, xs, 0.55, 0.95, d, r=2.0)
        c.segment(f(T_PHONE, 0), f(T_PHONE, 6), color="muted", width=style.CONSTR, dash="dashed")
        c.caption = name
