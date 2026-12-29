"""Q2, Chapter 13, fig:tdp-band-decay. The decay into a band of 200 levels, the exponential, and the return.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import HBAR, ONE, near, rate, stay  # noqa: E402

RATE = rate(0.050, 0.10)
assert near(2 * math.pi * HBAR / 0.10, 41.4, 1)
SHORT = [(0.1 * k, stay(ONE, 0.1 * k)) for k in range(161)]
LONG = [(0.25 * k, stay(ONE, 0.25 * k)) for k in range(241)]
assert all(abs(p - math.exp(-RATE * t)) < 0.013 for t, p in SHORT) and 0.45 < max(p for t, p in LONG if t > 30) < 0.6
ALT = ("Two graphs of the probability that the start state is still there. Picture a, 0 to 16 nanoseconds: the black curve falls from 1 to 0.38 at 4 and 0.02 at 16. "
       "A red curve lies on it. A dashed straight line falls to zero at 4.2. Picture b, 0 to 60 nanoseconds: the curve falls to zero and stays there from 20 to 41. Then it "
       "rises to 0.55 at 50 and falls again.")


@figure("q2-13-band-decay", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def decay(a, b):
    for c, data, end, ticks in ((a, SHORT, 16, (0, 4, 8, 12, 16)), (b, LONG, 60, (0, 20, 40, 60))):
        f = ph.Frame(c, (0, end), (0, 1.1), box=(0, 0, 4.4, 3.2))
        f.axes("t", "P", "ns", "", xticks=ticks, yticks=(0, 0.5, 1), over=(0.2, 0.15))
        c.path([f(t, p) for t, p in data], color="ink", width=2.2 * style.VECTOR)
        f.curve(lambda t: math.exp(-RATE * t), color="accent", width=style.AXIS, n=120)
        if c is a:
            c.segment(f(0, 1), f(1 / RATE, 0), color="ink", width=style.VECTOR, dash="dashed")
    a.caption, b.caption = "the first 16 nanoseconds", "a longer time"
