"""S14, Chapter 2, fig:vel-chord. A curved position-time graph and one chord with its slope triangle (sec:vel-average).

A cart rolls down a slope from rest, x = A t^2 / 2 with A = 1 m/s^2 (made-up motion). The chord joins the points at
t = 2.0 s (x = 2.0 m) and t = 5.0 s (x = 12.5 m): the run is 3.0 s, the rise 10.5 m and the slope 3.5 m/s, the
average velocity over the interval.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

A = 1.0
T1, T2 = 2.0, 5.0


def x(t):
    return A * t ** 2 / 2


X1, X2 = x(T1), x(T2)
SLOPE = (X2 - X1) / (T2 - T1)
assert (X1, X2) == (2.0, 12.5) and abs(SLOPE - 3.5) < 1e-12

ALT = ("A graph of position x from 0 to 18 metres against time t from 0 to 6 seconds, with a light grid. A curve "
       "starts flat at the origin and bends up more and more steeply. A straight accent line, the chord, joins two "
       "points of the curve at 2 s and 5 s. Under the chord a shaded right triangle has a horizontal side marked "
       "Delta t = 3.0 s and a vertical side marked Delta x = 10.5 m.")


@figure("s14-02-chord", size=(4.4, 2.7), aspect="auto", alt=ALT)
def chord(c):
    f = ph.Frame(c, (0, 6), (0, 18))
    f.axes("t", "x", "s", "m", xticks=range(7), yticks=range(0, 19, 3))
    c.region([f(T1, X1), f(T2, X1), f(T2, X2)], color="accent")
    f.curve(x, 0, 6, color="ink", width=style.CURVE)
    c.path([f(T1 - 0.6, X1 - 0.6 * SLOPE), f(T2 + 0.4, X2 + 0.4 * SLOPE)], color="accent", width=style.VECTOR)
    c.path([f(T1, X1), f(T2, X1), f(T2, X2)], color="accent", width=style.CONSTR)
    c.label(f((T1 + T2) / 2, X1), r"\Delta t = 3.0\,\mathrm{s}", pos="below")
    c.label(f(T2, (X1 + X2) / 2), r"\Delta x = 10.5\,\mathrm{m}", pos="right")
    c.text(f(3.2, X1 + 1.2 * SLOPE), "chord", pos="above left", color="accent")
    for t in (T1, T2):
        f.point(t, x(t), r=2.2)
