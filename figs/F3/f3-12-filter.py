"""F3, Chapter 12, fig:fod-filter. The two forces on a falling coffee filter at three moments (ex:fod-filter).

A paper filter falls bottom first. Its weight m g (ink arrow, down, length 0.7) is the same at each moment; the drag
c v^2 (accent arrow, up) grows with the square of the speed: zero at release, 0.49 m g at v = 0.7 vt, and m g at the
terminal speed vt, where the net force is zero.
"""

import numpy as np

from phb.figlib import HALF, figure, style

W = 0.7
SPEEDS = [0.0, 0.7, 1.0]
assert [round(s * s, 2) for s in SPEEDS] == [0.0, 0.49, 1.0]

ALT = ("Three drawings of a fluted paper filter, bottom down, side by side and each lower than the one before. Each "
       "has an arrow of the same length pointing down from it, the weight. The first has no upward arrow, at "
       "release. The second has an upward arrow half as long as the weight, at seven tenths of the terminal speed. "
       "The third has an upward arrow as long as the weight, at the terminal speed.")


def cup(c, x, y):
    top = [(x - 0.32 + 0.64 * k / 12, y + 0.22 + (0.02 if k % 2 else 0.0)) for k in range(13)]
    c.path([(x - 0.32, y + 0.22), (x - 0.2, y), (x + 0.2, y), (x + 0.32, y + 0.22)], color="ink",
           width=style.CURVE)
    c.path(top, color="ink", width=style.CTRL)
    for k in (-1, 0, 1):
        c.segment((x + 0.1 * k, y), (x + 0.16 * k, y + 0.22), color="muted", width=style.CONSTR)


@figure("f3-12-filter", size=(HALF, 1.75), alt=ALT)
def filter_forces(c):
    c.view(-0.5, 2.7, -1.35, 0.75)
    for i, s in enumerate(SPEEDS):
        x, y = 1.1 * i, 0.3 - 0.45 * i
        cup(c, x, y)
        c.arrow((x, y), (x, y - W), color="ink", width=style.VECTOR)
        if s > 0:
            c.arrow((x, y + 0.22), (x, y + 0.22 + W * s * s), color="accent", width=style.CURVE)
    c.label((0.0, 0.3 - W), "m g", pos="below", gap=2)
    c.label((2.2, 0.3 - 0.9 + 0.22 + W), "c v^2", pos="left", gap=3, color="accent")
