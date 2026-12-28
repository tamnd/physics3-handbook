"""F4, Chapter 12, fig:tns-exr-salt. A cube of salt, its axes along the edges, and a quarter turn about x3.

The cube has the side 1 in the oblique view P3 of _f4_12, with its centre at the origin. On each of the three faces
in view, the corners, the middles of the edges and the centre carry the ions of the rock-salt pattern, filled and
hollow by turns (the pattern of a cell two ions on a side). The axes x1, x2 and x3 run from the corner (-1/2, -1/2,
1/2) along the edges. A dashed line up from the centre of the top face is the axis of the quarter turn, shown by
a curved arrow above the top face.
"""

import math

import numpy as np

from _f4_12 import P3, box3

from phb.figlib import figure, style

H = 0.5


def site(c, p, k):
    c.point(P3(p), r=2.2, hollow=bool(k % 2))


ALT = ("A cube drawn in perspective with dots on its three faces in view, filled and hollow by turns, like the ions "
       "of sodium and chlorine in salt. Three arrows x1, x2 and x3 start at a top corner and run along the edges: "
       "x1 to the right, x2 back into the page and x3 up. An upright dashed line through the middle of the top face "
       "is the axis of a quarter turn, shown by a curved arrow round it marked 90 degrees.")


@figure("f4-12-exr-salt", size=(3.0, 2.2), alt=ALT)
def salt(c):
    box3(c, (0, 0, 0), (1, 1, 1), k=(0.9, 0.8, 0.72))
    g = (-H, 0.0, H)
    for i, u in enumerate(g):
        for j, v in enumerate(g):
            site(c, (u, -H, v), i + j)
            site(c, (u, v, H), i + j)
            site(c, (H, u, v), i + j)
    o = np.array([-H, -H, H])
    for e, name, pos in (((1.35, 0, 0), "x_1", "right"), ((0, 1.3, 0), "x_2", "above right"),
                         ((0, 0, 0.6), "x_3", "left")):
        tip = o + np.array(e)
        c.arrow(P3(o), P3(tip), color="ink", width=style.VECTOR)
        c.label(P3(tip), name, pos=pos, gap=2)
    c.path([P3(0, 0, H), P3(0, 0, H + 1.05)], color="muted", width=style.CONSTR, dash="dashed")
    t = np.radians(np.linspace(-60, 200, 60))
    ring = [P3(0.3 * math.cos(a), 0.3 * math.sin(a), H + 0.85) for a in t]
    c.path(ring, color="ink", width=style.VECTOR, arrow="->")
    c.label(P3(0.3, 0, H + 0.85), "90^\\circ", pos="right", size="small", gap=4)
