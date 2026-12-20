"""E1, Chapter 12, fig:mxw-curl. The curl as the circulation round a small square of side h. (a) The field (-y, x):
round the square at the origin every edge goes with the arrows, circulation 2h^2, curl 2. (b) The field (y, 0):
straight lines, but the top edge (y = h/2, going in -x round the square) meets arrows along +x and the bottom edge
(y = -h/2, going in +x) meets arrows along -x, so both go against the arrows; the circulation is -h^2 and the curl
-1. (c) Stokes' theorem: a surface cut into small squares, each with its circulation; on each inner edge the two
neighbours go in opposite directions, and only the outer edge remains."""

import numpy as np
from _e1_12 import arrow_field

from phb.figlib import FULL, figure, style, tint

ALT = ("Three panels. (a) Arrows of the field minus y, x go round the origin anticlockwise, longer farther out. A "
       "small square at the origin has arrows on its edges going anticlockwise, with the field. (b) Arrows of the "
       "field y, 0 point right above the x axis and left below it, longer farther from the axis. A small square at "
       "the origin with arrows anticlockwise: its top edge goes left against the arrows, and its bottom edge goes "
       "right, also against them. (c) A region cut into a grid of small squares, each with a small anticlockwise "
       "circulation. The arrows on the shared inner edges point in opposite directions, and the outer edge carries "
       "one large anticlockwise arrow.")

XS = np.arange(-1.0, 1.01, 0.5)
H = 0.5


def square(c, h, color="accent", width=style.CURVE, center=(0, 0)):
    x0, y0 = center[0] - h / 2, center[1] - h / 2
    corners = [(x0, y0), (x0 + h, y0), (x0 + h, y0 + h), (x0, y0 + h)]
    c.path(corners, color=color, width=width, closed=True, fill=tint(color, 0.85))
    for i in range(4):
        p, q = np.array(corners[i]), np.array(corners[(i + 1) % 4])
        m = (p + q) / 2
        u = (q - p) / np.linalg.norm(q - p)
        c.path([m - 0.06 * u * h / 0.5, m + 0.06 * u * h / 0.5], color=color, width=width, arrow="->")


@figure("e1-12-curl", size=(FULL, 1.9), panels=3, alt=ALT)
def curl(a, b, c):
    for p in (a, b, c):
        p.view(-1.3, 1.3, -1.3, 1.3)
    square(a, H)
    arrow_field(a, lambda x, y: (-y, x), XS, XS, 0.32, skip=lambda x, y: abs(x) < 0.3 and abs(y) < 0.3)
    a.caption = "the field $(-y, x)$"
    square(b, H)
    arrow_field(b, lambda x, y: (y, 0), XS, XS, 0.32, skip=lambda x, y: abs(x) < 0.3 and abs(y) < 0.3)
    b.caption = "the field $(y, 0)$"
    n, h = 4, 0.5
    for i in range(n):
        for j in range(n - (1 if i in (0, n - 1) else 0)):
            cy = -0.75 + h * j + (0.25 if i in (0, n - 1) else 0)
            square(c, 0.36, color="muted", width=style.CTRL, center=(-0.75 + h * i, cy))
    outer = [(-1.0, -0.75), (-0.5, -0.75), (-0.5, -1.0), (0.5, -1.0), (0.5, -0.75), (1.0, -0.75), (1.0, 0.75),
             (0.5, 0.75), (0.5, 1.0), (-0.5, 1.0), (-0.5, 0.75), (-1.0, 0.75)]
    c.path(outer, color="accent", width=style.CURVE, closed=True)
    c.path([(0.2, -1.0), (0.35, -1.0)], color="accent", width=style.CURVE, arrow="->")
    c.path([(-0.2, 1.0), (-0.35, 1.0)], color="accent", width=style.CURVE, arrow="->")
    c.caption = "Stokes' theorem"
