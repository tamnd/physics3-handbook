"""F3, Chapter 12, fig:fod-euler-steps. Euler's method as a chain of tangent steps on the cooling law.

The coffee of ex:fod-coffee, dT/dt = -(T - 20 C)/TAU with TAU = 24.663 min (_f3_12) and T = 80 C at t = 0. The exact
solution (accent) from 0 to 30 min, and five steps of eq:fod-euler with h = 6 min (ink): each step follows the
slope at its start, so it ends below the curve, and the error grows step by step to 2.890 C at 30 min, where the
chain gives 34.888 C and the law 37.778 C (asserted). The error at 30 min is drawn as a vertical bar.
"""

import numpy as np
from _f3_12 import TA, TAU, cooling, euler

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

H, N = 6.0, 5
YS = euler(lambda t, T: -(T - TA) / TAU, 80.0, H, N)
EXACT = float(cooling(30.0))
assert round(YS[-1], 3) == 34.888 and round(EXACT, 3) == 37.778 and round(EXACT - YS[-1], 3) == 2.890

ALT = ("A graph of the temperature against the time from 0 to 30 minutes. A smooth curve falls from 80 degrees to "
       "about 38 degrees. A chain of five straight steps, each 6 minutes long, starts at the same point; each step "
       "follows the slope at its start, so the chain falls a little too fast and ends at about 35 degrees, below the "
       "curve. A short vertical bar at 30 minutes marks the gap between them.")


@figure("f3-12-euler-steps", size=(WIDE, 2.1), alt=ALT)
def euler_steps(c):
    f = ph.Frame(c, (0, 30), (30, 85), box=(0, 0, 3.0, 1.7))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 6, 12, 18, 24, 30], yticks=[30, 40, 50, 60, 70, 80],
           grid=False)
    f.curve(lambda t: float(cooling(t)), 0, 30, color="accent")
    ts = H * np.arange(N + 1)
    c.path(f.pts(ts, YS), color="ink", width=style.VECTOR)
    for t, y in zip(ts, YS):
        f.point(t, y, r=1.8)
    c.segment(f(30, YS[-1]), f(30, EXACT), color="ink", width=style.CURVE)
    c.text(f(30, (YS[-1] + EXACT) / 2), "error", pos="right")
    c.label(f(3, (80 + YS[1]) / 2), "h", pos="below left", gap=3)
