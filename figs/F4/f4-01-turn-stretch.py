"""F4, Chapter 1, fig:anf-turn-stretch. A small square under z^2 and under conj(z).

(a) The square of side 0.2 centred on z0 = 1 + 0.5i, with its bottom side h1 = 0.2 and its left side h2 = 0.2i
(arrows). (b) Its image under w = z^2 (shaded, edges computed on 20 points each) and the image under the linear map
w0 + f'(z0) h with f'(z0) = 2 z0 = 2 + i (dashed): a square, stretched by |2 + i| = 2.236 and turned by 26.57 degrees
(angle mark; asserted); the image of h1 is still a quarter turn clockwise from that of h2. (c) Its image under
conj(z): a square of the same size, mirrored, so that the image of h2 is now a quarter turn clockwise of the image
of h1.
"""

import math

import numpy as np
from _f4_01 import seg, square, xy

from phb.figlib import FULL, figure, style

Z0, S = 1 + 0.5j, 0.2
D = 2 * Z0
assert round(abs(D), 3) == 2.236 and round(math.degrees(math.atan2(D.imag, D.real)), 2) == 26.57
CORNERS = square(Z0, S)


def edges(f):
    pts = np.concatenate([seg(p, q, 20) for p, q in zip(CORNERS, CORNERS[1:] + CORNERS[:1])])
    return xy(f(pts))


ALT = ("(a) A small square in the z plane round the point z0 = 1 + 0.5i, with arrows along its bottom side, h1, and "
       "its left side, h2. (b) Its image under z squared: a shaded shape that is almost a square, about twice as "
       "large and turned counterclockwise; a dashed square, turned by 26.57 degrees from the horizontal, nearly "
       "covers it. The arrows h1 and h2 have turned with it. (c) Its image under z bar: a square of the same size, "
       "flipped upside down, with the arrow h2 now pointing down.")


def sides(c, f):
    """The images of h1 and h2 from the lower left corner, under the linear part of the map."""
    p0 = f(CORNERS[0])
    for q, name in ((CORNERS[1], "h_1"), (CORNERS[3], "h_2")):
        c.arrow((p0.real, p0.imag), (f(q).real, f(q).imag), color="ink", width=style.VECTOR)
        m = (f(q) + p0) / 2
        c.label((m.real, m.imag), name, pos="auto")


@figure("f4-01-turn-stretch", size=(FULL, 1.9), panels=3, ratios=(1.0, 1.25, 1.0), share=False, alt=ALT)
def turn_stretch(a, b, c):
    a.view(0.75, 1.25, 0.25, 0.75)
    a.region(xy(CORNERS), color="accent", k=0.75, edge="ink")
    sides(a, lambda z: z)
    a.point((Z0.real, Z0.imag), r=1.6)
    a.label((Z0.real, Z0.imag), "z_0", pos="above right")
    a.caption = "a small square"

    w0 = Z0 * Z0
    b.view(w0.real - 0.4, w0.real + 0.4, w0.imag - 0.33, w0.imag + 0.42)
    b.region(edges(lambda z: z * z), color="accent", k=0.75, edge="ink")
    lin = [w0 + D * (p - Z0) for p in CORNERS]
    b.path(xy(lin), color="ink", width=style.CTRL, dash="dashed", closed=True)
    p0 = lin[0]
    b.segment((p0.real, p0.imag), (p0.real + 0.25, p0.imag), color="muted", width=style.CONSTR)
    b.angle((p0.real, p0.imag), (p0.real + 1, p0.imag), (lin[1].real, lin[1].imag), label="26.57^\\circ", r=22)
    sides(b, lambda z: w0 + D * (z - Z0))
    b.caption = "under z squared"

    c.view(0.75, 1.25, -0.75, -0.25)
    c.region(xy(np.conj(CORNERS)), color="accent", k=0.75, edge="ink")
    sides(c, np.conj)
    c.caption = "under the conjugate"
