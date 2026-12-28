"""B2, Chapter 2, fig:ebl-inverse, Section 1 (sunlight). The inverse square: the rays from the Sun through a square at
the distance d pass the edges of a square of twice the side at 2d, which holds four squares like the first. Each gets a
quarter of the flux. A drawing, not to scale."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NEAR = [(2.0, -0.3), (2.0, 0.3), (2.25, 0.45), (2.25, -0.15)]      # the square at d, seen at a slant
FAR = [(2 * x, 2 * y) for x, y in NEAR]                             # the square at 2d: the same rays

ALT = ("A drawing of the Sun at the left as a filled circle. Four straight rays leave its centre and pass "
       "through the corners of a small slanted square at the distance d, labelled S sub 0, and then through "
       "the corners of a square twice as wide at the distance 2d. The large square is divided into four "
       "squares, each the size of the small one, and is labelled S sub 0 over 4. Arrows under the drawing "
       "mark the distances d and 2d.")


@figure("b2-02-inverse", size=(4.1, 1.9), aspect="equal", alt=ALT)
def inverse(c):
    c.circle((0, 0), 0.35, color="series2", fill="series2")
    c.text((0, -0.45), "Sun", pos="below")
    for p in FAR:
        c.segment((0, 0), p, color="series2", width=0.5)
    c.region(NEAR, color="series2", k=0.4, edge="ink", width=0.6)
    c.region(FAR, color="series2", k=0.8, edge="ink", width=0.6)
    a, b, cc, d = FAR
    c.segment(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), ((cc[0] + d[0]) / 2, (cc[1] + d[1]) / 2), width=0.4)
    c.segment(((a[0] + d[0]) / 2, (a[1] + d[1]) / 2), ((b[0] + cc[0]) / 2, (b[1] + cc[1]) / 2), width=0.4)
    c.label((2.15, 0.5), "S_0", pos="above")
    c.label((4.55, 0.35), "S_0/4", pos="right")
    ph.dimension(c, (0, -1.0), (2.0, -1.0), label="d", offset=0)
    ph.dimension(c, (0, -1.45), (4.0, -1.45), label="2d", offset=0)
