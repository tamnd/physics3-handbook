"""E1, Chapter 9, fig:mmt-ampere-m. A cut through the right side of a rod magnetized upward. The bound current on the
side surface goes into the page (K_b = M). A rectangular loop of height l has its left side inside the rod and its
right side outside. Taken clockwise, so that its normal points into the page, it encloses the bound current K_b l,
and the line integral of M round it is M l, from the left side only: M is zero outside, and at a right angle to the
top and bottom sides."""

import numpy as np
from _e1_09 import into

from phb.figlib import HALF, figure, style, tint

L = 2.0

ALT = ("A cut through the side of a magnetized rod: the rod is shaded on the left, with arrows M pointing up, and "
       "its surface is a vertical line with crosses in circles along it for the bound current into the page. A "
       "rectangle of height l crosses the surface, with its left side inside the rod and its right side outside, "
       "and arrows show that it is taken clockwise.")


@figure("e1-09-ampere-m", size=(HALF + 0.4, 2.3), alt=ALT)
def amp(c):
    c.view(-2.2, 1.9, -0.75, 2.75)
    c.path([(-2.2, -0.7), (0, -0.7), (0, 2.7), (-2.2, 2.7)], color=None, closed=True, fill=tint("muted", 0.82),
           layer=0)
    c.segment((0, -0.7), (0, 2.7), color="ink", width=style.CTRL)
    for x in (-1.75, -0.5):
        for y0 in (-0.5, 1.3):
            c.arrow((x, y0), (x, y0 + 0.8), color="ink", width=style.VECTOR)
    c.label((-1.75, 0.0), r"\mathbf{M}", pos="left")
    for y in np.linspace(-0.45, 2.45, 8):
        into(c, (0, y), r=0.09, color="accent")
    c.text((0.15, 2.6), "surface", pos="right", color="mutedtext")
    c.text((-1.1, 2.6), "rod", pos="center", color="mutedtext")
    x0, x1 = -1.0, 1.1
    c.path([(x0, 0), (x0, L), (x1, L), (x1, 0)], color="ink", width=style.VECTOR, closed=True, dash="dashed")
    c.arrow((x0, 0.9), (x0, 1.1), color="ink", width=style.VECTOR)
    c.arrow((0.45, L), (0.65, L), color="ink", width=style.VECTOR)
    c.arrow((x1, 1.1), (x1, 0.9), color="ink", width=style.VECTOR)
    c.arrow((0.65, 0), (0.45, 0), color="ink", width=style.VECTOR)
    c.segment((x1 + 0.25, 0), (x1 + 0.25, L), color="muted", width=style.CTRL)
    c.label((x1 + 0.25, L / 2), r"\ell", pos="right")
