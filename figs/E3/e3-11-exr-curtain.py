"""E3, Chapter 11, fig:fop-exr-curtain (exercise exr:fop-curtain). A street lamp seen through a net curtain.

A sketch of what the eye sees, with no numbers and no scale (the exercise asks for the angle). A dark sky (a black
square) holds the lamp, a bright spot in the middle, and a 7 x 7 square grid of fainter spots, the orders (m, n) with
m and n from -3 to 3, at one unit apart in both directions (0.9 in the drawing). The threads take a quarter of the
period, so the open part is 3/4 of it, and the order (m, n) has the brightness sinc^2(3 pi m / 4) sinc^2(3 pi n / 4)
of the middle (0.090 for (1, 0), 0.045 for (2, 0), 0.0081 for (1, 1)). The eye sees brightness on a roughly
logarithmic scale, so each spot is shaded by g = 1 + log10(v) / 4 (0 below 1e-4), in the yellow of sodium light, as a
dim halo and a brighter core whose radii grow with g; the lamp is a white core in a yellow glow. The order (2, 2)
has g = 0.33, and the corners (3, 3), 1e-4, are black. A leader runs from the lamp between the rows to the label
"lamp" outside the sky, white on the sky and ink outside.
"""

import math

from _e3_11b import W, hexcol, sinc2
from phb.figlib import figure, style

OPEN = 0.75                       # the open part of the period
SP = 0.9                          # the spacing of the spots in the drawing
HALF = 3.4                        # the half-width of the sky
YEL = (1.0, 0.82, 0.40)           # the colour of the halo
CORE = (1.0, 0.94, 0.72)          # the colour of the core


def bright(m, n):
    return sinc2(math.pi * OPEN * m) * sinc2(math.pi * OPEN * n) if (m or n) else 1.0


def g_of(v):
    return max(0.0, 1 + math.log10(v) / 4) if v > 0 else 0.0


assert round(bright(1, 0), 3) == 0.090 and round(bright(2, 0), 3) == 0.045 and round(bright(1, 1), 4) == 0.0081
assert round(g_of(bright(2, 2)), 2) == 0.33 and g_of(bright(3, 3)) < 0.01

ALT = ("A sketch of what the eye sees: a dark night sky with a bright yellow street lamp in the middle, labelled "
       "lamp. Around it a square grid of smaller yellow spots, seven by seven, evenly spaced in rows and columns. "
       "The spots next to the lamp are the brightest; they grow fainter outwards, and the corners of the grid fade "
       "into the dark.")


@figure("e3-11-exr-curtain", size=(W(0.75), 2.2), alt=ALT)
def curtain(c):
    c.polygon([(-HALF, -HALF), (HALF, -HALF), (HALF, HALF), (-HALF, HALF)], fill="#000000", color=None)
    for m in range(-3, 4):
        for n in range(-3, 4):
            if m == 0 and n == 0:
                continue
            g = g_of(bright(m, n))
            if g < 0.01:
                continue
            p = (m * SP, n * SP)
            c.circle(p, 0.06 + 0.16 * g, color=None, fill=hexcol([0.45 * g * v for v in YEL]))
            c.circle(p, 0.03 + 0.08 * g, color=None, fill=hexcol([g * v for v in CORE]))
    for r, col in ((0.42, [0.35 * v for v in YEL]), (0.3, [0.7 * v for v in YEL]), (0.2, CORE), (0.11, (1, 1, 1))):
        c.circle((0, 0), r, color=None, fill=hexcol(col))
    yl = SP / 2
    c.path([(0.33, 0.25), (0.55, yl), (HALF, yl)], color="white", width=style.CONSTR)
    c.segment((HALF, yl), (HALF + 0.35, yl), color="ink", width=style.CONSTR)
    c.text((HALF + 0.35, yl), "lamp", pos="right", gap=2)
