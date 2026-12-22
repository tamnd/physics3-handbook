"""T1, Chapter 5, fig:htr-cells. Two kinds of natural convection, not to scale.

(a) A pan of water on a hot plate: two pairs of cells, with the water rising in the two warm streams (the second series colour) and
sinking between them and at the walls (the first). (b) The air beside a warm wall: arrows of the speed of the air, zero at
the wall, largest close to it and small further out, in a layer that thickens upwards.
"""

import math

from _t1_05 import rect

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

WATER = tint("series1", 0.88)
ALT = ("Two sketches. (a) A pan of water stands on a hot plate. Two warm streams rise from the bottom, turn to both "
       "sides at the surface and sink as colder water at the walls and in the middle, so that four loops form side by "
       "side. (b) Air beside a warm wall. Upward arrows show the speed of the air: none at the wall, the longest "
       "close to it, and shorter ones further out. The layer of moving air grows thicker towards the top.")


def loop(c, x0, x1, y0, y1, up_left):
    """A cell between x0 and x1; the water rises on the left when up_left."""
    r = 0.12
    xu, xd = (x0, x1) if up_left else (x1, x0)
    s = 1 if up_left else -1
    c.path([(xu, y0 + r), (xu, y1 - r)], color="series2", width=style.CURVE, arrow="->")
    arc = [(xu + s * r * (1 - math.cos(a)), y1 - r + r * math.sin(a)) for a in [i * math.pi / 40 for i in range(21)]]
    c.path([*arc, (xd - s * r, y1)], color="muted", width=style.VECTOR, arrow="->")
    c.path([(xd, y1 - r), (xd, y0 + r)], color="series1", width=style.CURVE, arrow="->")
    arc = [(xd - s * r * (1 - math.cos(a)), y0 + r - r * math.sin(a)) for a in [i * math.pi / 40 for i in range(21)]]
    c.path([*arc, (xu + s * r, y0)], color="muted", width=style.VECTOR, arrow="->")


@figure("t1-05-cells", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def cells(a, b):
    # (a) the pan on its plate
    rect(a, 0.1, -0.22, 2.3, -0.06, fill=tint("series2", 0.4), color="ink", width=style.CTRL)
    rect(a, 0, 0, 2.4, 1.15, fill=WATER, color=None)
    a.path([(0, 1.4), (0, 0), (2.4, 0), (2.4, 1.4)], color="ink", width=1.6)
    a.path([(0, 1.15), (2.4, 1.15)], color="series1", width=style.VECTOR)
    for i in range(4):
        loop(a, 0.1 + 0.57 * i, 0.1 + 0.57 * i + 0.5, 0.12, 1.02, up_left=i % 2 == 1)
    a.text((1.2, -0.22), "hot plate", pos="below", gap=3)
    a.caption = "water in a pan"

    # (b) the wall and the speed of the air at three heights
    rect(b, -0.28, 0, 0, 1.6, fill=tint("series2", 0.6), color="ink", width=style.CTRL)
    edge = [(0.42 * (0.12 + 0.88 * y / 1.6) ** 0.5 * 1.9, y) for y in [1.6 * i / 40 for i in range(41)]]
    b.path(edge, color="muted", width=style.CTRL, dash="dashed")
    for y in (0.12, 0.62, 1.12):
        d = 0.42 * (0.12 + 0.88 * y / 1.6) ** 0.5 * 1.9
        b.path([(0, y), (d, y)], color="light", width=style.GRID)
        for u in (0.12, 0.28, 0.48, 0.72):
            v = 6.75 * u * (1 - u) ** 2 * (0.24 + 0.1 * y)
            b.arrow((u * d, y), (u * d, y + v), color="series2", width=style.VECTOR)
    b.text((-0.28, 0.8), "warm wall", pos="left", gap=4)
    b.text((1.1, 0.75), "still air", pos="right", gap=2)
    b.caption = "air beside a wall"
