"""E3, Chapter 2, fig:rfr-exr-layers (exr:rfr-layers). A ray in air meets the glass wall (n = 1.52) of an aquarium at
40 degrees from the normal and goes on into the water (n = 1.333): 25.0 degrees in the glass and 28.8 degrees in the
water (asserted). Only the angle in air is labelled, since the others are what the exercise asks for. The wall is
drawn thicker than it is.
"""

import numpy as np

from _e3_02 import N_GLASS, N_WATER, W, glass, mark, ray, snell, unit, water
from phb.figlib import figure, style

T1 = 40.0
TG = snell(T1, 1.0, N_GLASS)
TW = snell(TG, N_GLASS, N_WATER)
assert round(TG, 1) == 25.0 and round(TW, 1) == 28.8

WALL = 0.7
A = np.array([0.0, 0.0])
B = A + WALL / np.cos(np.radians(TG)) * unit(TG)
START = A - 2.0 * unit(T1)
END = B + 2.0 * unit(TW)

ALT = ("A vertical glass wall, shaded, with air on the left and water, shaded blue, on the right. A ray in the air "
       "rises to the right and meets the wall at 40 degrees from the normal. It bends in the glass, goes on into the "
       "water and bends again. The normals at the two faces of the wall are dashed and horizontal.")


@figure("e3-02-exr-layers", size=(W(0.7), 1.9), alt=ALT)
def exr_layers(c):
    c.view(-1.9, WALL + 2.1, -1.9, 1.6)
    glass(c, [(0.0, -1.4), (WALL, -1.4), (WALL, 1.5), (0.0, 1.5)])
    water(c, WALL, WALL + 2.0, -1.4, 1.5)
    for x in (0.0, WALL):
        c.segment((x, -1.4), (x, 1.5), color="ink", width=style.VECTOR)
    for p in (A, B):
        c.segment(p - (0.7, 0), p + (0.7, 0), color="muted", width=style.CTRL, dash="dashed")
    ray(c, START, A, width=style.VECTOR)
    ray(c, A, B, width=style.VECTOR, arrow=False)
    ray(c, B, END, width=style.VECTOR)
    mark(c, A, A - (1, 0), START, f"{T1:.0f}^\\circ", r=24)
    c.text((-1.8, 1.5), "air", pos="below right")
    c.text((WALL / 2, -1.4), "glass", pos="below")
    c.text((WALL + 2.0, -1.4), "water", pos="above left")
