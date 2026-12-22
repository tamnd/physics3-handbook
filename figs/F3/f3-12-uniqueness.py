"""F3, Chapter 12, fig:fod-uniqueness. A tank that drains through a hole in its floor: many pasts, one present.

Torricelli's law dh/dt = -k sqrt(h), eq:fod-torricelli, with k = 0.010 m^(1/2)/s. The solutions
h = (sqrt(h0) - k t/2)^2 up to the time of emptying and h = 0 after it, for tanks of 0.40 m at -126.5 s, 0.40 m at
-60 s and 0.20 m at -40 s (ink, the first accent); the first empties at t = 0, the others later. All the curves
that reach h = 0 stay there, so at a later time on the axis (dot at 150 s) one cannot tell which of them it was on:
the slope -k sqrt(h) has no bounded derivative at h = 0. The time of emptying of a tank of 0.40 m is 126.5 s
(asserted).
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

K = 0.010
T_EMPTY = 2 * math.sqrt(0.40) / K
assert round(T_EMPTY, 1) == 126.5


def level(h0, t0):
    def h(t):
        s = math.sqrt(h0) - K * (t - t0) / 2
        return s * s if t < t0 + 2 * math.sqrt(h0) / K else 0.0
    return h


ALT = ("A graph of the depth of water in a tank against the time, from minus 150 to 200 seconds. Three curves fall "
       "along parts of parabolas, each more and more slowly, and each one meets the time axis at a different time and "
       "then runs along the axis, at zero depth. A dot on the axis at 150 seconds lies on all three.")


@figure("f3-12-uniqueness", size=(HALF, 1.9), alt=ALT)
def uniqueness(c):
    f = ph.Frame(c, (-150, 200), (0, 0.45), box=(0, 0, 1.85, 1.35))
    f.axes("t", "h", "s", "m", xticks=[-100, 0, 100, 200], yticks=[0, 0.2, 0.4], grid=False, over=0.18)
    for (h0, t0), col in (((0.40, -T_EMPTY), "accent"), ((0.40, -60.0), "ink"), ((0.20, -40.0), "ink")):
        f.curve(level(h0, t0), t0, 200, color=col, width=style.CURVE if col == "accent" else style.VECTOR, n=400)
        f.point(t0, h0, r=1.8, color=col)
    f.point(150, 0, r=2.2)
