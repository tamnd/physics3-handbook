"""F2, Chapter 12, fig:sys-offset. The running mean of readings with a systematic offset (sec:sys-what).

The running mean of OFF_N simulated readings with sigma = OFF_SIGMA and b = OFF_B, in mm from the true length, against
n on a logarithmic axis. A band of b +- 2 sigma/sqrt(n) and a dashed line at the true length. The moving figure
interactive/sys-offset draws the same stream; at its start values its curve is this one. The asserts check the
numbers of the caption.
"""

import math

import numpy as np

from _f2_12 import OFF_B, OFF_N, OFF_RUN, OFF_SIGMA, band_reaches_zero

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = np.arange(1, OFF_N + 1)
LN = np.log10(N)
assert OFF_N == 1000 and f"{OFF_SIGMA:.1f}" == "1.5" and f"{OFF_B:.2f}" == "-4.91" and not band_reaches_zero()
assert abs(OFF_RUN[-1] - OFF_B) < 2 * OFF_SIGMA / math.sqrt(OFF_N)
assert -9 < OFF_RUN.min() and OFF_RUN.max() < 0

ALT = ("A plot of the mean of the readings minus the true length, in mm from -9 to 1, against the number of readings "
       "n from 1 to 1000 on a logarithmic axis. A red curve starts near -4.5, wanders over the first ten readings and "
       "settles near -4.96. A shaded band around -4.91 is about 6 mm wide at n = 1 and narrows to a thin strip at 1000."
       " A dashed horizontal line at 0 is labelled true length; the band stays below it everywhere.")


@figure("f2-12-offset", size=(FULL, 2.4), aspect="auto", alt=ALT)
def offset(c):
    f = ph.Frame(c, (0, 3), (-9, 1), box=(0, 0, 3.8, 1.9))
    f.axes("n", r"\bar{x} - L", "", "mm", xticks=(0, 1, 2, 3), xticklabels=("1", "10", "100", "1000"),
           yticks=(-8, -6, -4, -2, 0), grid=False, over=0.1)
    w = 2 * OFF_SIGMA / np.sqrt(N)
    top = f.pts(LN, OFF_B + w)
    bot = f.pts(LN, OFF_B - w)
    c.region(list(top) + list(bot[::-1]), color="accent", k=0.85)
    f.curve((LN, OFF_RUN), color="accent")
    c.segment(f(0, 0), f(3, 0), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(3, 0), r"\text{true length}", pos="right", color="muted")
    c.label(f(3, OFF_B), r"b", pos="right")
