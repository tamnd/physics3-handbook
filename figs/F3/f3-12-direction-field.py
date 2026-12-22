"""F3, Chapter 12, fig:fod-direction-field. The direction field of the cooling law and four solutions.

The law dT/dt = -(T - TA)/TAU of eq:fod-cooling with TA = 20 C and TAU = 24.663 min (_f3_12). At each point of a grid,
every 4 min from 2 to 58 min and every 7.5 C from 3.75 to 86.25 C, a short segment (muted) has the slope of the law
there. Four solutions of eq:fod-cooling-solution start at the dots: 80 C at 0 min (accent), 45 C and 5 C at 0 min
and 85 C at 20 min (ink). The room, T = 20 C, is a solution too (dashed). The slope is -2.43 C/min at (0, 80) and
+0.61 C/min at (0, 5) (asserted).
"""

import math

import numpy as np
from _f3_12 import TA, TAU, cooling

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

rate = lambda T: -(T - TA) / TAU
assert round(rate(80), 2) == -2.43 and round(rate(5), 2) == 0.61

ALT = ("A graph of the temperature against the time from 0 to 60 minutes, filled with short grey line segments on a "
       "grid. High above 20 degrees the segments slope steeply down, near 20 degrees they are almost level, and below "
       "20 degrees they slope up. Four smooth curves follow the segments: one from 80 degrees at the start, one from "
       "45 degrees, one from 5 degrees that rises, and one that starts at 85 degrees at 20 minutes. All of them "
       "approach a dashed level line at 20 degrees, and none of them cross.")


@figure("f3-12-direction-field", size=(FULL, 2.3), alt=ALT)
def direction_field(c):
    f = ph.Frame(c, (0, 60), (0, 90), box=(0, 0, 4.3, 1.85))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 20, 40, 60, 80],
           grid=False)
    L = 0.075
    for t in np.arange(2, 60, 4.0):
        for T in np.arange(3.75, 90, 7.5):
            d = np.array([f.kx, rate(T) * f.ky])
            d = L * d / math.hypot(*d)
            p = f(t, T)
            c.segment(p - d, p + d, color="muted", width=style.CTRL)
    c.segment(f(0, TA), f(60, TA), color="ink", width=style.VECTOR, dash="dashed")
    for t0, T0, col in ((0, 45, "ink"), (0, 5, "ink"), (20, 85, "ink"), (0, 80, "accent")):
        f.curve(lambda t: float(cooling(t - t0, T0)), t0, 60, color=col,
                width=style.CURVE if col == "accent" else style.VECTOR)
        f.point(t0, T0, r=2.0, color=col)
