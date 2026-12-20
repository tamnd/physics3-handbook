"""M2, Chapter 11, fig:wsp-exr-square-13 (an exercise). Two modes of a square membrane (the unit square) with the
frequency of (1, 3) and (3, 1), f = (v/2L) sqrt 10: (a) the sum sin(pi x) sin(3 pi y) + sin(3 pi x) sin(pi y)
= sin(pi x) sin(pi y) (6 - 4 sin^2 pi x - 4 sin^2 pi y), whose nodal line is the closed curve
sin^2 pi x + sin^2 pi y = 3/2; (b) the difference, whose nodal lines are both diagonals."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

from _m2_11d import strips

PI = math.pi


def plus(x, y):
    return math.sin(PI * x) * math.sin(3 * PI * y) + math.sin(3 * PI * x) * math.sin(PI * y)


def minus(x, y):
    return math.sin(PI * x) * math.sin(3 * PI * y) - math.sin(3 * PI * x) * math.sin(PI * y)


for _x, _y in ((0.2, 0.3), (0.41, 0.77), (0.9, 0.05)):        # the factored form of the sum
    _s = math.sin(PI * _x) * math.sin(PI * _y) * (6 - 4 * math.sin(PI * _x) ** 2 - 4 * math.sin(PI * _y) ** 2)
    assert abs(plus(_x, _y) - _s) < 1e-12

ALT = ("Two squares seen from above with the parts that move up tinted red and those that move down grey. Left: the "
       "nodal line is a closed rounded curve around the centre, and the corners move opposite to the middle. Right: "
       "the nodal lines are the two diagonals, which cut the square into four triangles.")


@figure("m2-11-exr-square-13", size=(FULL * 0.62, 1.75), panels=2, alt=ALT)
def square13(a, b):
    for c, f in ((a, plus), (b, minus)):
        strips(c, f, 0, 1, 0, 1, rows=90)
        c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.9)
    for pts in ph.contour(lambda x, y: math.sin(PI * x) ** 2 + math.sin(PI * y) ** 2 - 1.5, (0, 1, 0, 1), 0.0, 120):
        if len(pts) > 1:
            a.path(pts, color="accent", width=1.2)
    b.path([(0, 0), (1, 1)], color="accent", width=1.2)
    b.path([(0, 1), (1, 0)], color="accent", width=1.2)
    a.caption = "pattern A"
    b.caption = "pattern B"
