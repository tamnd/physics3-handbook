"""Q2, Chapter 13, fig:tdp-ex-band. The decay into another band of 200 levels, for the exercise.
"""

import math
import os
import sys

from phb.figlib import figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import HBAR, band, near, rate, stay  # noqa: E402

W, EPS = 0.10, 0.20  # µeV
BAND = band(W, EPS)
assert near(1 / rate(W, EPS), 2.1, 1) and near(2 * math.pi * HBAR / EPS, 20.7, 1)
DATA = [(0.1 * k, stay(BAND, 0.1 * k)) for k in range(281)]
ALT = ("The probability that the start state is still there against the time from 0 to 28 nanoseconds. The curve falls from 1 to 0.37 at 2.1 and is close to zero from 10 to 20.7. "
       "Then it rises to about 0.55 at 25.")


@figure("q2-13-ex-band", size=(4.6, 2.7), alt=ALT)
def ex_band(c):
    f = ph.Frame(c, (0, 28), (0, 1.1), box=(0, 0, 8, 4.4))
    f.axes("t", "P", "ns", "", xticks=range(0, 29, 4), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=(0.3, 0.25))
    c.path([f(t, p) for t, p in DATA], color="ink", width=style.CURVE)
