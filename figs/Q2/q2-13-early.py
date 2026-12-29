"""Q2, Chapter 13, fig:tdp-early. The first moments of the decay into the band.
"""

import math
import os
import sys

from phb.figlib import figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import HBAR, ONE, near, rate, stay  # noqa: E402

RATE = rate(0.050, 0.10)
DATA = [(0.01 * k, stay(ONE, 0.01 * k)) for k in range(101)]
assert near(DATA[1][1], 1 - 200 * (0.050 * 0.01 / HBAR) ** 2, 4)
ALT = ("The probability that the start state is still there against the time from 0 to 1 nanosecond, on a scale from 0.75 to 1. The red exponential falls at once with a steady slope. "
       "The black curve starts level, bends down within 0.1 nanoseconds and then runs a little above the red one, with small ripples.")


@figure("q2-13-early", size=(4.4, 2.6), alt=ALT)
def early(c):
    f = ph.Frame(c, (0, 1), (0.75, 1.02), box=(0, 0, 7.6, 4.2))
    f.axes("t", "P", "ns", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0.8, 0.9, 1), over=(0.3, 0.25))
    f.curve(lambda t: math.exp(-RATE * t), color="accent", n=60)
    c.path([f(t, p) for t, p in DATA], color="ink", width=style.CURVE)
