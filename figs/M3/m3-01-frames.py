"""M3, Chapter 1, fig:cns-frames. Frames of rods and pins in a plane: (a) a triangle, rigid; (b) a square, with a
fourth degree of freedom, the shear into a rhombus (dashed); (c) the square with a diagonal rod, rigid again."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three frames of rods joined by small circles, the pins. (a) A triangle. (b) A square, with a dashed "
       "rhombus over it that leans to the right, and an arrow above the top that shows the shear. (c) A square "
       "with one diagonal rod.")


def frame(c, pts, rods, color="ink", dash="solid"):
    for i, j in rods:
        c.segment(pts[i], pts[j], color=color, width=style.CURVE if dash == "solid" else style.CTRL, dash=dash)
    if dash == "solid":
        for p in pts:
            c.point(p, hollow=True, r=2.2)


@figure("m3-01-frames", size=(0.9 * FULL, 1.75), panels=3, alt=ALT)
def frames(a, b, c):
    for cv in (a, b, c):
        cv.view(-0.2, 1.5, -0.15, 1.2)
    frame(a, [(0, 0), (1.2, 0), (0.6, 1.0)], [(0, 1), (1, 2), (2, 0)])
    a.caption = "triangle"
    sq = [(0.1, 0), (1.1, 0), (1.1, 1.0), (0.1, 1.0)]
    s = 0.3
    rh = [(0.1, 0), (1.1, 0), (1.1 + s, math.sqrt(1 - s * s)), (0.1 + s, math.sqrt(1 - s * s))]
    frame(b, rh, [(0, 1), (1, 2), (2, 3), (3, 0)], color="accent", dash="dashed")
    frame(b, sq, [(0, 1), (1, 2), (2, 3), (3, 0)])
    b.arrow((0.35, 1.08), (0.7, 1.08), color="accent", width=style.VECTOR)
    b.caption = "square"
    frame(c, sq, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)])
    c.caption = "braced square"
