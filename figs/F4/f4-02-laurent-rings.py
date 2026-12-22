"""F4, Chapter 2, fig:ctr-laurent-rings. The two Laurent series of f = 1/(z(z - 2)) round 0.

(a) The points 0 and 2 where f fails (dots), the inner ring 0 < |z| < 2 (shaded) and the outer ring |z| > 2, divided
by the dashed circle |z| = 2. (b) f on the real axis for 0 < x < 5 (ink) and the partial sums of 2, 4 and 8 terms
(accent, dashed) of the inner series -sum z^(n-1)/2^(n+1) on 0 < x < 2 and of the outer series sum 2^n/z^(n+2) on
x > 2, cut at the range -3 <= y <= 2 of the plot. At x = 1 the inner sums are -0.75, -0.9375 and -0.99609 against
f(1) = -1, and at x = 4 the outer sums are 0.09375, 0.1171875 and 0.12451 against f(4) = 0.125 (asserted).
"""

import numpy as np
from _f4_01 import zaxes
from _f4_02 import clip

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NS = [2, 4, 8]


def f(x):
    return 1 / (x * (x - 2))


def inner(x, n):
    return -sum(x ** (k - 1) / 2 ** (k + 1) for k in range(n))


def outer(x, n):
    return sum(2 ** k / x ** (k + 2) for k in range(n))


assert [round(inner(1.0, n), 5) for n in NS] == [-0.75, -0.9375, -0.99609] and f(1.0) == -1
assert [round(outer(4.0, n), 5) for n in NS] == [0.09375, 0.11719, 0.12451] and f(4.0) == 0.125

ALT = ("(a) A plane with axes x and y. A shaded disc of radius 2 round the origin, bounded by a dashed circle, with "
       "dots at the origin and at 2 on the edge of the disc; the plane outside the circle is the outer ring. (b) A "
       "graph of the function on the real axis from 0 to 5: between 0 and 2 it is a valley below the axis that "
       "plunges at both ends, and beyond 2 it falls from a high value toward 0. Three dashed coloured curves in each "
       "part come closer to it as more terms are added; near 2 they all leave it.")


@figure("f4-02-laurent-rings", size=(FULL, 2.1), panels=2, ratios=(0.85, 1.15), share=False, alt=ALT)
def laurent_rings(a, b):
    a.view(-3.4, 3.7, -3.2, 3.3)
    t = np.linspace(0, 2 * np.pi, 181)
    a.region(np.stack([2 * np.cos(t), 2 * np.sin(t)], 1), color="accent", k=0.85)
    zaxes(a, -3.1, 3.1, -3.0, 3.0, xticks=[], yticks=[])
    a.circle((0.0, 0.0), 2.0, color="ink", width=style.CTRL, dash="dashed")
    a.point((0.0, 0.0), r=2.0)
    a.point((2.0, 0.0), "2", pos="below right", r=2.0)
    a.caption = "the two rings"

    fr = ph.Frame(b, (0, 5), (-3, 2), box=(0, 0, 2.9, 1.9))
    fr.axes("x", "f", xticks=[1, 2, 3, 4, 5], yticks=[-3, -2, -1, 1, 2], grid=False, xat=0.0)
    for x0, x1 in ((0.005, 1.995), (2.005, 5.0)):
        xs = np.linspace(x0, x1, 600)
        for q in clip(fr, xs, f(xs)):
            b.path(q, color="ink", width=style.CURVE)
    for n in NS:
        xs = np.linspace(0.005, 1.995, 400)
        for q in clip(fr, xs, inner(xs, n)):
            b.path(q, color="accent", width=style.VECTOR, dash="dashed")
        xs = np.linspace(2.005, 5.0, 400)
        for q in clip(fr, xs, outer(xs, n)):
            b.path(q, color="accent", width=style.VECTOR, dash="dashed")
    b.caption = "the series on the real axis"
