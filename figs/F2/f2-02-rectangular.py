"""F2, Chapter 2, fig:ins-rectangular. The rectangular distribution of half-width a about the reading r.

In units of a: the height is 1/(2a), so the area is 1. The band r +- u with u = a/sqrt(3) holds 1/sqrt(3) = 57.7
percent of the area; the band r +- 2u has the half-width 2a/sqrt(3) = 1.15a > a, so it holds all of it (asserted).
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A = 1.0
U = A / math.sqrt(3)
HEIGHT = 1 / (2 * A)
assert math.isclose(2 * A * HEIGHT, 1.0)
assert round(100 * (2 * U * HEIGHT), 1) == 57.7
assert 2 * U > A and round(2 * U, 2) == 1.15

ALT = ("A rectangle on a horizontal axis x, from r - a to r + a, with the height 1/(2a) marked on the vertical axis "
       "p(x). The band from r - u to r + u inside the rectangle is shaded and labelled 57.7%. Below the axis, a "
       "double arrow from r - 2u to r + 2u, wider than the rectangle at both ends, is labelled r ± 2u, 100%.")


@figure("f2-02-rectangular", size=(FULL, 1.9), alt=ALT)
def rectangular(c):
    f = ph.Frame(c, (-1.5, 1.5), (0, 0.65), box=(0, 0, 4.2, 1.3))
    f.axes("x", "p(x)", xticks=[-A, -U, 0, U, A], yticks=[HEIGHT],
           xticklabels=["r-a", "r-u", "r", "r+u", "r+a"], yticklabels=["1/(2a)"], grid=False, yat=-1.5,
           over=0.15)
    c.region([f(-U, 0), f(U, 0), f(U, HEIGHT), f(-U, HEIGHT)], color="accent", k=0.6)
    c.path([f(-1.5, 0), f(-A, 0), f(-A, HEIGHT), f(A, HEIGHT), f(A, 0), f(1.5, 0)], color="accent",
           width=style.CURVE)
    c.label(f(0, HEIGHT / 2), r"57.7\%", pos="center")
    y2 = -0.2
    for s in (-1, 1):
        c.helper(f(s * 2 * U, 0), f(s * 2 * U, y2 - 0.03))
    c.arrow(f(-2 * U, y2), f(2 * U, y2), both=True, color="ink", width=style.VECTOR)
    c.label(f(0, y2), r"r \pm 2u,\ 100\%", pos="below", gap=3)
