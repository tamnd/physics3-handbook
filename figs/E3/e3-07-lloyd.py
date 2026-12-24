"""E3, Chapter 7, fig:ifr-lloyd. Lloyd's mirror.

(a) The layout, not to scale: a source S a height h above the plane of a flat mirror, its image S' as far below, and a
screen a distance L away. A point P on the screen gets the direct light from S and the light reflected at the mirror,
which seems to come from S' (dashed). The mirror reflects with r = -1 at grazing incidence, so the two arrive half a
wave out of step where their paths are equal.

(b) The irradiance on the screen for h = 0.50 mm, L = 1.0 m and 632.8 nm, from y = 0 (the plane of the mirror) to
3 mm: I = I_max sin^2(pi y / Delta y), Delta y = lambda L / (2 h) = 0.633 mm (LLOYD_DY, asserted in _e3_07), dark at
the mirror; above it the same as a strip of grey.
"""

import math

import numpy as np

from _e3_07 import LLOYD_DY, W, grey, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

HH = 0.55                   # the drawn height of S
XL = 4.0                    # the drawn screen
YP = 1.4                    # the drawn height of P
NSL = 240

ALT = ("Two panels. (a) A sketch, not to scale. A source S sits a height h above the plane of a flat mirror; its "
       "image S prime lies as far below. A screen stands a distance L away. A direct ray goes from S to a point P on "
       "the screen at a height y; a reflected ray goes from S down to the mirror and up to P, as if it came from S "
       "prime, shown by a dashed line. (b) The irradiance on the screen against y, from 0 at the mirror to 3 "
       "millimetres: it is zero at the mirror and rises and falls in equal fringes 0.633 millimetres apart, with a "
       "grey strip above that shows the same fringes, dark at the mirror.")


@figure("e3-07-lloyd", size=(W(1.0), 2.2), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def lloyd(a, b):
    # ------------------------------------------------------------------------------------- (a) the layout
    s, si, p = np.array([0.0, HH]), np.array([0.0, -HH]), np.array([XL, YP])
    m = si + (p - si) * (HH / (YP + HH))
    a.path([(0.3, 0), (3.7, 0), (3.7, -0.16), (0.3, -0.16)], color="ink", width=style.CTRL, fill="muted!45",
           closed=True)
    a.segment((0.0, 0.0), (0.3, 0.0), color="muted", width=style.CTRL, dash="dashed")
    a.segment((XL, -0.85), (XL, 2.0), color="ink", width=1.6)
    a.segment(s, (0.0, -0.85), color="muted", width=style.CONSTR, dash="dotted")
    a.segment(si, m, color="muted", width=style.CTRL, dash="dashed")
    ray(a, s, p, width=style.VECTOR, at=0.45)
    ray(a, s, m, width=style.VECTOR, at=0.55)
    ray(a, m, p, width=style.VECTOR, at=0.5)
    a.point(s, r=1.8)
    a.point(si, r=1.8, hollow=True)
    a.point(p, r=1.8)
    a.label(s, "S", pos="above left", gap=3)
    a.label(si, "S'", pos="left", gap=4)
    a.label(p, "P", pos="above left", gap=3)
    a.text(s + 0.32 * (p - s), "direct", pos="above", gap=3)
    a.text(m + 0.55 * (p - m), "reflected", pos="below right", gap=2)
    a.text((2.0, -0.16), "mirror", pos="below", gap=3)
    a.text((XL, 2.0), "screen", pos="above", gap=3)
    ph.dimension(a, (0.0, 0.0), s, "h", offset=0.3)
    ph.dimension(a, p, (XL, 0.0), "y", offset=0.3)
    ph.dimension(a, (0.0, -0.85), (XL, -0.85), "L")
    a.caption = "the layout"
    # ------------------------------------------------------------------------------------- (b) the fringes
    f = ph.Frame(b, (0, 3), (0, 1), box=(0, 0, 3.4, 1.4))
    f.axes("y", r"I/I_\mathrm{max}", r"\mathrm{mm}", "", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1])
    ys = np.linspace(0, 3, 601)
    f.curve((ys, np.sin(math.pi * ys / LLOYD_DY) ** 2), color="accent", width=style.CURVE)
    top = 1.62
    y1, y2 = 2.5 * LLOYD_DY, 3.5 * LLOYD_DY
    for yv in (y1, y2):
        b.segment(f(yv, 1.0), (f(yv, 1.0)[0], top), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((f(y1, 1)[0], top), (f(y2, 1)[0], top), color="ink", width=style.CONSTR, both=True)
    b.label((f(y2, 1)[0], top), r"0.633\ \mathrm{mm}", pos="right", gap=3)
    y0s, y1s = 1.95, 2.45
    edges = np.linspace(0, 3, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        v = math.sin(math.pi * 0.5 * (e0 + e1) / LLOYD_DY) ** 2
        x0, x1 = f(e0, 0)[0], f(min(3.0, e1 + 0.004), 0)[0]
        b.path([(x0, y0s), (x1, y0s), (x1, y1s), (x0, y1s)], color=None, fill=grey(v), closed=True)
    b.path([(f(0, 0)[0], y0s), (f(3, 0)[0], y0s), (f(3, 0)[0], y1s), (f(0, 0)[0], y1s)], color="ink",
           width=style.CONSTR, closed=True)
    b.caption = "the fringes"
