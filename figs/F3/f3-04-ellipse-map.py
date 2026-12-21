"""F3, Chapter 4, fig:mul-ellipse-map. The stretch x = a xi, y = b eta takes the unit disc onto the ellipse.

(a) The unit disc of the xi eta plane with a grid of squares of side 0.2, cut at the circle; the square
0.2 <= xi <= 0.4, 0.4 <= eta <= 0.6 in the accent. (b) The ellipse with a = 2 and b = 1 (drawing units), drawn at the
same scale, with the image of the grid, rectangles 0.4 by 0.2; the image of the accent square has the area
ab dxi deta = 0.08 (asserted). J = ab = 2 (asserted). Counting the image cells, each of area ab dxi deta, over a grid
of step 1/400 gives the area pi ab to 0.1 percent (asserted). The arrow between the panels carries the map.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

AX, BX = 2.0, 1.0                               # the semi-axes a and b
H = 0.2                                         # the side of a square of the grid
SQ = (0.2, 0.4)                                 # the lower left corner of the accent square
JAC = np.linalg.det(np.array([[AX, 0.0], [0.0, BX]]))
assert JAC == AX * BX == 2.0
assert abs(JAC * H * H - 0.08) < 1e-12
_k = 1 / 400
_g = np.arange(-1 + _k / 2, 1, _k)
_n = np.count_nonzero(_g[:, None] ** 2 + _g[None, :] ** 2 <= 1)
assert abs(_n * JAC * _k ** 2 / (math.pi * AX * BX) - 1) < 1e-3
CELL = tint("accent", 0.7)

ALT = ("(a) The unit disc in the xi eta plane, with axes xi and eta through its centre and a grid of small squares "
       "cut at the circle. One square, of area d xi d eta, is shaded in the accent colour. An arrow labelled x = a "
       "xi, y = b eta leads to (b): an ellipse twice as wide as it is high, with the semi-axes a = 2 and b = 1 "
       "marked. The grid has become a grid of rectangles twice as wide as high, and the accent square has become "
       "the accent rectangle of area a b d xi d eta. The area of the ellipse is pi a b.")


def grid(c, sx, sy):
    """The lines of the grid of step H inside the unit disc, stretched by sx and sy."""
    for k in range(-4, 5):
        t = k * H
        h = math.sqrt(1 - t * t)
        c.segment((sx * t, -sy * h), (sx * t, sy * h), color="muted", width=style.CONSTR)
        c.segment((-sx * h, sy * t), (sx * h, sy * t), color="muted", width=style.CONSTR)


def square(c, sx, sy):
    x0, y0 = SQ
    pts = [(sx * x0, sy * y0), (sx * (x0 + H), sy * y0), (sx * (x0 + H), sy * (y0 + H)), (sx * x0, sy * (y0 + H))]
    c.polygon(pts, fill=CELL, color="accent", width=style.VECTOR)
    return np.array(pts[2])


@figure("f3-04-ellipse-map", size=(FULL, 2.2), panels=2, ratios=(1, 2.15), share=True, alt=ALT)
def stretch(a, b):
    grid(a, 1, 1)
    a.circle((0, 0), 1, color="ink", width=style.VECTOR)
    a.arrow((-1.2, 0), (1.3, 0), color="ink", width=style.AXIS, label="\\xi", pos="right")
    a.arrow((0, -1.2), (0, 1.3), color="ink", width=style.AXIS, label="\\eta", pos="above")
    q = square(a, 1, 1)
    tip = np.array([0.95, 1.12])
    a.segment(q - (0.05, 0.05), tip, color="accent", width=style.CONSTR)
    a.label(tip, "\\mathrm{d}\\xi\\,\\mathrm{d}\\eta", pos="right", color="accent", gap=2)
    a.caption = "the unit disc"

    grid(b, AX, BX)
    ph.ellipse(b, (0, 0), AX, BX, color="ink", width=style.VECTOR)
    b.arrow((-2.25, 0), (2.35, 0), color="ink", width=style.AXIS, label="x", pos="right")
    b.arrow((0, -1.2), (0, 1.3), color="ink", width=style.AXIS, label="y", pos="above")
    q = square(b, AX, BX)
    tip = np.array([1.7, 1.12])
    b.segment(q - (0.05, 0.05), tip, color="accent", width=style.CONSTR)
    b.label(tip, "ab\\,\\mathrm{d}\\xi\\,\\mathrm{d}\\eta", pos="right", color="accent", gap=2)
    ph.dimension(b, (0, -1.35), (AX, -1.35), "a")
    ph.dimension(b, (-2.35, 0), (-2.35, BX), "b")
    b.text((-1.0, -1.35), "area $\\pi ab$", pos="center")
    b.arrow((-3.6, -0.75), (-2.6, -0.75), color="ink", width=style.VECTOR)
    b.label((-3.1, -0.75), "x = a\\xi,\\ y = b\\eta", pos="above", gap=3)
    b.caption = "the ellipse, $a = 2$, $b = 1$"
