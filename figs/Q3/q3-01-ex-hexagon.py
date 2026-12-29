"""Q3, Chapter 1, fig:sym-ex-hexagon. A hexagon in a circle with the radius 2A, one corner at the bottom, and the heights of its corners.
"""

import math

from phb.figlib import FULL, figure, style

CORNER = [(2 * math.sin(math.pi * k / 3), -2 * math.cos(math.pi * k / 3)) for k in range(6)]
HEIGHT = sorted({round(y, 9) for _, y in CORNER})
assert HEIGHT == [-2, -1, 1, 2]
ALT = ("A circle with a hexagon inside, one corner at the bottom and one at the top. From the corners dashed lines run to the right to a vertical axis of energy. They "
       "meet it at minus 2A for the lowest corner, at minus A for the next two, at plus A for two more, and at plus 2A for the highest.")


@figure("q3-01-ex-hexagon", size=(0.8 * FULL, 2.6), alt=ALT)
def hexagon(c):
    c.circle((0, 0), 2, color="muted", width=style.AXIS)
    for y in HEIGHT:
        x = max(p[0] for p in CORNER if abs(p[1] - y) < 1e-6)
        left = min(p[0] for p in CORNER if abs(p[1] - y) < 1e-6)
        c.segment((left, y), (3.4, y), color="muted", width=style.CTRL, dash="dashed")
        c.segment((3.3, y), (3.5, y), color="ink", width=style.CTRL)
        name = {-2: "-2A", -1: "-A", 1: "+A", 2: "+2A"}[round(y)]
        c.label((3.5, y), name, pos="right", size="footnotesize")
        assert x >= left
    c.arrow((3.4, -2.4), (3.4, 2.7), color="ink", width=style.AXIS)
    c.label((3.4, 2.7), "E", pos="above", size="footnotesize")
    c.polygon(CORNER, color="ink", width=style.CURVE)
    for p in CORNER:
        c.point(p, color="accent", r=3)
    c.view(-2.4, 4.6, -2.5, 3.0)
