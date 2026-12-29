"""Q2, Chapter 13, fig:tdp-emission. Light through a gas with most atoms below, and through one with most atoms above.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IN = 4


def wave(c, x, y):
    """A photon: a short wave with an arrow head."""
    pts = [(x + 0.02 * k, y + 0.09 * math.sin(2 * math.pi * k / 14)) for k in range(43)]
    c.path(pts, color="accent", width=style.VECTOR)
    c.arrow((x + 0.84, y), (x + 1.12, y), color="accent", width=style.VECTOR)


ALT = ("Two boxes of gas, each with two levels and nine dots for the atoms. Four red waves enter from the left. Picture a: seven dots lie on the lower level and two on the upper one, "
       "and two waves leave on the right. Picture b: two dots lie below and seven above, and seven waves leave.")


@figure("q2-13-emission", size=(FULL, 2.1), panels=2, alt=ALT)
def emission(a, b):
    for c, low, out in ((a, 7, 2), (b, 2, 7)):
        c.region([(0, -1.15), (2.6, -1.15), (2.6, 1.15), (0, 1.15)], color="muted", k=0.88, edge="ink")
        for y, n, name in ((-0.65, low, "1"), (0.55, 9 - low, "2")):
            c.segment((0.3, y), (2.3, y), color="ink", width=style.VECTOR)
            for k in range(n):
                c.point((0.48 + 0.27 * k, y + 0.14), color="ink", r=2.6)
            c.label((2.3, y), name, pos="below left", gap=2)
        for k in range(IN):
            wave(c, -1.3, 0.3 * (k - (IN - 1) / 2))
        for k in range(out):
            wave(c, 2.75, 0.3 * (k - (out - 1) / 2))
        c.view(-1.4, 4.0, -1.25, 1.25)
    a.caption, b.caption = "most atoms are below", "most atoms are above"
