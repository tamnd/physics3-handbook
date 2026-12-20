"""M2, Chapter 2, fig:dmp-swing-peaks. The amplitude of a swing that loses the same fraction each swing.

The swing halves its amplitude in 10 swings, so each swing keeps the fraction 2^(-1/10) = 0.933 of the one before
(ex:dmp-swing). (a) The amplitude A_n/A_0 against the number n of the swing: the points fall on an exponential.
(b) The same points on a log scale fall on a straight line of slope -ln 2/10 = -0.0693 per swing.
"""

import math

import numpy as np
from _m2_02 import SWING_LAMBDA

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

N = np.arange(0, 31)
A = np.exp(-SWING_LAMBDA * N)
assert round(math.exp(-SWING_LAMBDA), 3) == 0.933 and round(SWING_LAMBDA, 4) == 0.0693
assert abs(A[10] - 0.5) < 1e-12 and abs(A[20] - 0.25) < 1e-12

ALT = ("Two graphs of the amplitude of a swing against the number of the swing, from 0 to 30. In the first, the "
       "points fall along a curve, from 1 to one half at swing 10, one quarter at swing 20 and one eighth at swing "
       "30. In the second the vertical scale is logarithmic, and the same points lie on a straight line.")


@figure("m2-02-swing-peaks", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def swing_peaks(a, b):
    f = ph.Frame(a, (0, 30), (0, 1.05), box=(0, 0, 3.0, 2.0))
    f.axes("n", r"A_n/A_0", xticks=[0, 10, 20, 30], yticks=[0, 0.25, 0.5, 0.75, 1])
    f.curve(lambda n: math.exp(-SWING_LAMBDA * n), color="muted")
    for n, y in zip(N, A, strict=True):
        f.point(n, y, color="accent", r=1.6)
    a.label(f(10, 0.5), r"\tfrac12", pos="above right")
    a.label(f(20, 0.25), r"\tfrac14", pos="above right")
    a.caption = "the amplitude of each swing"
    g = ph.Frame(b, (0, 30), (math.log10(0.1), 0.02), box=(0, 0, 3.0, 2.0))
    g.axes("n", r"A_n/A_0", xticks=[0, 10, 20, 30], yticks=[-1, math.log10(0.2), math.log10(0.5), 0],
           yticklabels=["0.1", "0.2", "0.5", "1"])
    g.curve(lambda n: -SWING_LAMBDA * n / math.log(10), color="muted")
    for n, y in zip(N, A, strict=True):
        g.point(n, math.log10(y), color="accent", r=1.6)
    b.caption = "the same points on a log scale"
