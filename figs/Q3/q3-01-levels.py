"""Q3, Chapter 1, fig:sym-levels. The levels of an electron on a ring of three atoms, and what a different atom 1 does to them.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import WAVES, clock, near  # noqa: E402


def pair(e):
    r = math.sqrt((e + 1) ** 2 + 8)
    return (e - 1 - r) / 2, (e - 1 + r) / 2


assert near(pair(0)[0], -2, 9) and near(pair(0)[1], 1, 9)
for e in (0.7, 2.0, 4.0):                   # the even states: x on atom 1, y on each of the other two
    for v in pair(e):
        x, y = 2.0, e - v
        assert abs(-x - y - v * y) < 1e-9
ALT = ("Picture a: one level line at minus 2A with three circles above it, whose hands all point to the right, marked k = 0. Higher up, at plus A, two level lines side "
       "by side. In the circles of the left one the hands turn by 120 degrees to the left from atom to atom, marked k = plus 1. In those of the right "
       "one they turn to the right, marked k = minus 1. Picture b: energies against epsilon from 0 to 4A. A flat line stays at A. A second line "
       "leaves it at the left edge and climbs to 4.4A. A third one starts at minus 2A and rises slowly to minus 1.4A.")


@figure("q3-01-levels", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def levels(a, b):
    for k, x0, y0, e, name in ((0, 2.1, 0, "-2A", "k = 0"), (1, 0, 2.7, "+A", "k = +1"), (-1, 4.2, 2.7, "", "k = -1")):
        a.segment((x0 - 1.7, y0), (x0 + 1.7, y0), color="ink", width=style.CURVE)
        for j, z in enumerate(WAVES[k]):
            clock(a, (x0 + 1.1 * (j - 1), y0 + 0.68), z, 0.45, scale=math.sqrt(3))
        a.label((x0, y0 - 0.12), name, pos="below", size="footnotesize")
        if e:
            a.label((x0 - 1.8, y0), e, pos="left", size="footnotesize")
    a.view(-2.7, 6.0, -0.8, 4.0)
    f = ph.Frame(b, (0, 4), (-3, 5), box=(0, 0, 4.2, 3.8))
    f.axes(r"\varepsilon/A", "E/A", xticks=range(0, 5), yticks=range(-2, 5, 2), grid=False)
    f.curve(lambda x: 1.0, n=2, color="ink")
    f.curve(lambda x: pair(x)[0], n=100, color="accent")
    f.curve(lambda x: pair(x)[1], n=100, color="accent")
    a.caption, b.caption = "equal atoms", "atom 1 is different"
