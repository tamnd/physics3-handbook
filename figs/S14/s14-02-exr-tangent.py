"""S14, Chapter 2, fig:vel-exr-tangent. A curved position-time graph with a tangent drawn at 5 s (exr:vel-tangent).

The curve is x = 0.2 t^2 (made up). The tangent at (5 s, 5 m) is x = 2 t - 5: it crosses the time axis at 2.5 s and
reaches 15 m at 10 s, so its slope is 2.0 m/s. The chord from the origin to (5 s, 5 m) has the slope 1.0 m/s.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph


def x_of(t):
    return 0.2 * t * t


def tangent(t):
    return 2.0 * t - 5.0


assert x_of(5) == tangent(5) == 5.0 and tangent(2.5) == 0 and tangent(10) == 15

ALT = ("A graph of position x from 0 to 20 metres against time t from 0 to 10 seconds, with a light grid. A curve "
       "rises from the origin, more and more steeply, to 20 m at 10 s. A dot marks the curve at 5 s and 5 m. A dashed "
       "straight line touches the curve at the dot; it crosses the time axis at 2.5 s and reaches 15 m at 10 s.")


@figure("s14-02-exr-tangent", size=(4.6, 2.4), aspect="auto", alt=ALT)
def tan(c):
    f = ph.Frame(c, (0, 10), (0, 20))
    f.axes("t", "x", "s", "m", xticks=range(0, 11, 1), yticks=range(0, 21, 5))
    f.curve(x_of, 0, 10, color="accent")
    c.path([f(2.5, 0), f(10, tangent(10))], color="ink", width=style.VECTOR, dash="dashed")
    f.point(5, x_of(5), r=2.4)
