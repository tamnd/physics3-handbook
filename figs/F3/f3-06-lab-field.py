"""F3, Chapter 6, fig:dvc-lab-field. The simulated readings of lab:dvc-magnet-map as arrows.

The readings of magnet_lab() in _f3_06.py with the field of the Earth taken away, in uT. The readings of the five
points round (12, 0) are those of the table of the lab (asserted). (a) The layer "table": the arrows of (Bx, By) at
the 25 points, at 1.0 cm per 50 uT, cut at 1.8 cm (the eight arrows nearest the magnet, all of x = 8 cm and three of x = 10 cm, are cut). (b) The layer "block",
the same arrows, and an open circle at each point with its area in proportion to -Bz, the radius 0.09 cm times the
square root of -Bz in uT (Bz is negative at all 25 points, from -3.7 to -58.6 uT, asserted).
"""

import math

import numpy as np
from _f3_06 import LAB_XS, LAB_YS, magnet_lab

from phb.figlib import FULL, figure, style, tint

G, EARTH = magnet_lab()
T, B = G["table"], G["block"]
assert list(EARTH) == [18.4, -6.1, -43.7]


def at(g, x, y):
    return list(g[list(LAB_YS).index(y), list(LAB_XS).index(x)])


assert at(T, 10, 0) == [105.7, 0.1, 0.0] and at(B, 10, 0) == [89.3, -3.4, -27.2]
assert at(T, 14, 0) == [36.7, 1.5, -0.2] and at(B, 14, 0) == [33.5, -0.3, -7.3]
assert at(T, 12, 2) == [52.1, 15.8, -0.4] and at(B, 12, 2) == [48.5, 11.8, -12.3]
assert at(T, 12, -2) == [54.2, -14.1, 0.2] and at(B, 12, -2) == [48.0, -11.9, -12.4]
assert at(T, 12, 0) == [58.7, 0.3, -0.1] and at(B, 12, 0) == [53.0, -1.3, -13.9]
assert (B[:, :, 2] < 0).all() and B[:, :, 2].max() == -3.7 and B[:, :, 2].min() == -58.6
SCALE, CAP = 1.0 / 50.0, 1.8
NCUT = int((np.hypot(T[:, :, 0], T[:, :, 1]) * SCALE > CAP).sum())
assert NCUT == 8


def rect(c, x0, y0, x1, y1, fill=None, **kw):
    """A rectangle with the corners (x0, y0) and (x1, y1)."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, **kw)


ALT = ("Two maps of the same grid of 25 points, with the magnet at the left. (a) The layer of the table: arrows "
       "that point away from the magnet along the middle row and fan out to the sides, toward the upper right in "
       "the top rows and the lower right in the bottom rows. They are longest near the magnet and shorter by "
       "about eight times at the far side. (b) The layer of the block: arrows of nearly the same pattern, a little "
       "shorter, and a circle at each point, largest near the magnet, for the field that points down.")


def panel(c, g, circles: bool):
    c.view(-1.5, 18.0, -6.0, 6.0)
    rect(c, -0.25, -0.5, 0.25, 0.5, color="ink", width=style.VECTOR, fill=tint("ink", 0.6))
    c.text((0.0, 0.5), "N", pos="above right", size="footnotesize", gap=1)
    for j, y in enumerate(LAB_YS):
        for i, x in enumerate(LAB_XS):
            c.point((x, y), r=1.0, color="muted")
            if circles:
                c.circle((x, y), 0.09 * math.sqrt(-g[j, i, 2]), color="muted", width=style.CONSTR)
            e = g[j, i, :2]
            n = math.hypot(*e)
            L = min(SCALE * n, CAP)
            d = e / n * L
            p0 = np.array([x, y]) - d / 2
            c.path([p0, p0 + d], color="ink", width=style.VECTOR, arrow="->")


@figure("f3-06-lab-field", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def field(a, b):
    panel(a, T, False)
    a.caption = "the layer of the table"
    panel(b, B, True)
    b.caption = "the layer of the block"
