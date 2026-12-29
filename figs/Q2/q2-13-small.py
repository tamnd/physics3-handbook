"""Q2, Chapter 13, fig:tdp-small. The probability at resonance in first order and exactly.
"""

import math
import os
import sys

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near  # noqa: E402

EDGE = 0.6  # up to here the first order is right to 3 percent
assert near((EDGE / 2) ** 2 / math.sin(EDGE / 2) ** 2 - 1, 0.03, 2)
assert all(near((x / 2) ** 2, a, 3) and near(math.sin(x / 2) ** 2, b, 3) for x, a, b in ((0.5, 0.0625, 0.0612), (1, 0.25, 0.230), (2, 1, 0.708)))
ALT = ("The probability against the strength times the length of the push, from 0 to pi. The black curve rises to 1 at pi. The dashed red curve lies on it at first, "
       "then rises faster and leaves the picture above 1 a little after 2. A grey strip reaches from 0 to 0.6.")


@figure("q2-13-small", size=(4.4, 2.7), alt=ALT)
def small(c):
    f = ph.Frame(c, (0, 3.3), (0, 1.2), box=(0, 0, 7.6, 4.2))
    c.region([f(0, 0), f(EDGE, 0), f(EDGE, 1.2), f(0, 1.2)], color="muted", k=0.8)
    f.axes(r"\Omega t", "P_2", "", "", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1), over=(0.3, 0.25))
    f.curve(lambda x: math.sin(x / 2) ** 2, color="ink", n=160)
    f.curve(lambda x: x * x / 4, 0, 2.19, color="accent", dash="dashed", n=100)
    c.text(f(1.95, 1.0), "first order", pos="left", color="accent", gap=6)
    c.text(f(2.35, 0.82), "exact", pos="right", gap=8)
