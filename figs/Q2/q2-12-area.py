"""Q2, Chapter 12, fig:vwk-area. The first four levels as closed curves in the plane of place and momentum.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402


def ring(outer, inner):
    return outer + [outer[0]] + [inner[0]] + inner[::-1] + [outer[0]]


def spring(n):
    r = math.sqrt(2 * n - 1)
    return [(r * math.cos(math.pi * t / 90), r * math.sin(math.pi * t / 90)) for t in range(181)]


def wedge(n):
    e = (3 * math.pi / 4 * (n - 0.5)) ** (2 / 3)
    top = [(e * math.cos(math.pi * t / 90), math.copysign(math.sqrt(e * (1 - abs(math.cos(math.pi * t / 90)))), 90 - t)) for t in range(181)]
    return top


def area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:], strict=False))) / 2


for curve in (spring, wedge):
    assert all(near(area(curve(n)), (n - 0.5) * 2 * math.pi, 0.02 * n) for n in range(1, 5)), [area(curve(n)) for n in range(1, 5)]
ALT = ("Two pictures with four closed curves inside one another, in the plane of place and momentum. Picture a: circles with the radii 1, "
       "1.7, 2.2 and 2.6. Picture b: longer curves with a point at the left and at the right end, where the momentum is zero. In both, "
       "the ring between the first and the second curve is shaded and marked h.")


@figure("q2-12-area", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def rings(a, b):
    for c, curve, lim, x, y, words in ((a, spring, 3, "x/x_0", r"p\,x_0/\hbar", "a spring"), (b, wedge, 4.5, r"x/\ell", r"p\,\ell/\hbar", "a wedge")):
        f = ph.Frame(c, (-lim, lim), (-3, 3), box=(0, 0, 4.0, 4.0))
        f.axes(x, y, xticks=range(-3, 4) if lim == 3 else range(-4, 5, 2), yticks=range(-3, 4), over=(0.2, 0.2), grid=False)
        paths = [[f(*p) for p in curve(n)] for n in range(1, 5)]
        c.region(ring(paths[1], paths[0]), color="accent", k=0.8)
        for p in paths:
            c.path(p, color="ink", width=style.VECTOR)
        c.label(f(0, 1.37 if lim == 3 else 1.29), "h", pos="center", color="accent")
        c.caption = words
