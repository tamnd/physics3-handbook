"""M2, Chapter 3, fig:rsn-width. The width of a resonance against 1/Q.

The full width at half power of the power curve is exactly gamma, so Delta omega/omega0 = 1/Q for every Q (the
straight line). The width of the amplitude curve between the two points where A is its peak over sqrt 2,
sqrt(s+) - sqrt(s-) with s-+ = 1 - 1/2Q^2 -+ (1/Q) sqrt(1 - 1/4Q^2), is 1/Q only for large Q; below Q = 1.31 the
lower point does not exist and the curve ends.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def amp_width(q: float) -> float:
    r = (1 / q) * math.sqrt(1 - 1 / (4 * q * q))
    sm, sp = 1 - 1 / (2 * q * q) - r, 1 - 1 / (2 * q * q) + r
    return math.sqrt(sp) - math.sqrt(sm) if sm > 0 else float("nan")


QMIN = 1.0
while math.isnan(amp_width(QMIN)):
    QMIN += 1e-4
assert round(QMIN, 2) == 1.31
assert abs(amp_width(30) - 1 / 30) < 2e-4

ALT = ("A graph of the width of the resonance over the natural frequency against one over Q, from 0 to 1. The width "
       "of the power curve is a straight line through the origin of slope 1. The width of the amplitude curve is "
       "measured at the peak amplitude over root two. It lies on the line for small one over Q and curves away above"
       " it as one over Q grows. It ends at one over Q equal to 0.77, at a width of 1.19, where the lower half-power"
       " point of the amplitude disappears.")


@figure("m2-03-width", size=(FULL, 2.4), alt=ALT)
def width(c):
    f = ph.Frame(c, (0, 1.0), (0, 1.3), box=(0, 0, 5.5, 3.0))
    f.axes(r"1/Q", r"\Delta\omega/\omega_0", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1], over=0.2)
    f.curve(lambda x: x, 0, 1.0, color="series1")
    xs = np.linspace(0.01, 1 / QMIN - 1e-6, 300)
    ys = [amp_width(1 / x) for x in xs]
    f.curve((xs, ys), color="series2", dash="dashed")
    c.label(f(0.75, 0.75), r"\text{power: } \gamma", pos="below right", color="series1")
    c.label(f(0.6, amp_width(1 / 0.6)), r"\text{amplitude}", pos="above left", color="series2")
