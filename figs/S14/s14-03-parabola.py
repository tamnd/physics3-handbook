"""S14, Chapter 3, fig:acc-parabola. A straight velocity-time line and the parabola of the position-time graph that
matches it: from rest with a = 2 m/s^2, v = 2 t and x = t^2 (x = 0 at t = 0). At 2, 4 and 6 s the slope of the
tangent to the parabola (dashed) is 4, 8 and 12 m/s, the height of the straight line at the same time. The car
of ex:acc-quadratic reaches x = 50 m at t = sqrt(50) s = 7.07 s.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = 2.0
MARKS = [2.0, 4.0, 6.0]
T50 = math.sqrt(50.0)
assert f"{T50:.2f}" == "7.07"

ALT = ("Two graphs side by side, both with time t from 0 to 8 s. Left: velocity v from 0 to 16 m/s, a straight "
       "line from 0 at 0 s to 16 m/s at 8 s, with dots at 2, 4 and 6 s. Right: position x from 0 to 64 m, a curve "
       "that bends upward from 0 at 0 s to 64 m at 8 s, with short dashed tangent lines at 2, 4 and 6 s that get "
       "steeper. A dashed line at 50 m meets the curve, and a dashed line goes down from there to the time axis at "
       "7.07 s.")


@figure("s14-03-parabola", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def parabola(ca, cb):
    f = ph.Frame(ca, (0, 8), (0, 16), box=(0.0, 0.0, 2.0, 1.6))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 9, 2), yticks=range(0, 17, 4))
    f.curve(lambda t: A * t, 0, 8)
    for t in MARKS:
        f.point(t, A * t, r=2.2)
    g = ph.Frame(cb, (0, 8), (0, 64), box=(0.0, 0.0, 2.0, 1.6))
    g.axes("t", "x", "s", "m", xticks=range(0, 9, 2), yticks=range(0, 61, 20))
    g.curve(lambda t: 0.5 * A * t * t, 0, 8)
    for t in MARKS:
        x, k = 0.5 * A * t * t, A * t
        s = min(1.6, x / k)
        cb.path([g(t - s, x - s * k), g(t + 1.6, x + 1.6 * k)], color="ink", width=style.VECTOR, dash="dashed")
        g.point(t, x, r=2.2)
    cb.helper(g(0, 50), g(T50, 50))
    cb.helper(g(T50, 50), g(T50, 0))
    cb.label(g(0, 50), "50", pos="left", size="footnotesize", gap=2.6, tick=True)
    cb.label(g(T50, 0), "7.07", pos="below", size="footnotesize", gap=2.6, tick=True)
