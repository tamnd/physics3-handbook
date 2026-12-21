"""F3, Chapter 3, fig:itg-exr-braking. The speed of a braking bicycle (exr:itg-braking).

The readings every 0.5 s, joined by straight lines, and the dashed line of a steady deceleration from 8.0 m/s to rest
in the same 4.0 s. The trapezoid rule gives 17.55 m and Simpson's rule 17.567 m under the readings, and the line
holds 16.0 m (asserted).
"""

import numpy as np
from _f3_03 import trapezoid

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = np.arange(9) * 0.5
V = np.array([8.0, 7.3, 6.5, 5.6, 4.6, 3.5, 2.4, 1.2, 0.0])
SIMP = 0.5 / 3 * (V[0] + V[-1] + 4 * V[1:-1:2].sum() + 2 * V[2:-1:2].sum())
assert abs(trapezoid(T, V) - 17.55) < 1e-9 and round(SIMP, 2) == 17.57 and abs(V[0] * T[-1] / 2 - 16.0) < 1e-9

ALT = ("A graph of the speed v in metres per second, from 0 to 9, against the time t in seconds, from 0 to 4. Nine "
       "dots, one every half second, fall from 8.0 at t = 0 to 0 at t = 4, joined by straight lines; they fall "
       "slowly at first and faster near the end, so they lie above a dashed straight line from 8.0 at t = 0 to 0 "
       "at t = 4, the steady deceleration.")


@figure("f3-03-exr-braking", size=(3.6, 2.3), alt=ALT)
def braking(c):
    f = ph.Frame(c, (0, 4.4), (0, 9), box=(0, 0, 2.9, 1.9))
    f.axes("t", "v", "s", "m/s", xticks=[0, 1, 2, 3, 4], yticks=[0, 2, 4, 6, 8])
    c.path(f.pts(T, V), color="accent", width=style.CURVE)
    for t, v in zip(T, V, strict=True):
        f.point(t, v, r=2.0)
    c.segment(f(0, 8.0), f(4.0, 0), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(1.1, 4.2), "steady", pos="center", size="footnotesize")
    c.text(f(2.9, 5.4), "readings", pos="center", size="footnotesize")
