"""F3, Chapter 6, fig:dvc-exr-wall. The flow v = a x x-hat - a y y-hat above a floor, exr:dvc-wall-flow.

In units of the drawing, a = 1. The lines of the flow are the curves x y = C, for C = +-0.15, +-0.4, +-0.8 and +-1.3,
with arrows (down near the axis x = 0, then out along the floor), and the axis x = 0 itself. A small square of water,
0.3 on a side with its lower left corner at (0.25, 1.05), is drawn at t = 0 and at a t = 0.7, when each point (x, y)
has moved to (x e^{at}, y e^{-at}): its area is the same (asserted).
"""

import math

import numpy as np
from _f3_06 import line_with_arrow

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

AT = 0.7
SQ = np.array([(0.25, 1.05), (0.55, 1.05), (0.55, 1.35), (0.25, 1.35)])
LATER = SQ * np.array([math.exp(AT), math.exp(-AT)])


def area(p):
    return 0.5 * abs(sum(p[i - 1, 0] * p[i, 1] - p[i, 0] * p[i - 1, 1] for i in range(len(p))))


assert abs(area(SQ) - area(LATER)) < 1e-12

ALT = ("The flow of water spreading along a floor, drawn as a hatched line at the bottom. Curved lines of the flow, "
       "shaped like hyperbolas, come down from above and turn outward along the floor to the left and to the "
       "right, with arrows; the vertical line in the middle comes straight down. A small coloured square of water "
       "high on the right side is drawn again later, lower and farther out, as a wide flat rectangle of the same "
       "area.")


@figure("f3-06-exr-wall", size=(3.6, 1.9), alt=ALT)
def wall(c):
    c.view(-2.1, 2.1, -0.2, 1.75)
    ph.ground(c, -2.0, 2.0, 0.0)
    for C in (0.15, 0.4, 0.8, 1.3):
        for sx in (-1, 1):
            xs = np.linspace(C / 1.7, 2.0, 120)
            pts = np.stack([sx * xs, C / xs], 1)
            line_with_arrow(c, pts, color="accent", width=style.VECTOR, at=0.45, head=0.05)
    line_with_arrow(c, np.array([(0, 1.7), (0, 1.1), (0, 0.5), (0, 0.02), (0, 0.0)]), color="accent",
                    width=style.VECTOR, at=0.5, head=0.05)
    c.polygon(SQ, color="ink", width=style.VECTOR, fill=tint("ink", 0.7))
    c.polygon(LATER, color="ink", width=style.VECTOR, fill=tint("ink", 0.7))
    c.label(SQ[2], "t = 0", pos="right", halo=True)
    c.label(LATER[1], "\\text{later}", pos="right", halo=True)
    c.label((2.0, 0.0), "x", pos="below")
    c.label((0, 1.7), "y", pos="right")
