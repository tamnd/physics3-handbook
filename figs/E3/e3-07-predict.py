"""E3, Chapter 7, fig:ifr-predict. A question to answer before reading on, seen from the side, not to scale.

(a) A laser lights two narrow slits close together; on the wall the light makes bright and dark fringes (a strip of
grey from I = cos^2(pi y / s), s the drawn spacing).

(b) The same, with a card over one slit. The wall is left blank, with a "?" at the place of the first dark fringe of
(a): does it get brighter, darker, or stay the same?
"""

import math

import numpy as np

from _e3_07 import W, grey
from phb.figlib import figure, style

XW = 2.3                    # the wall
HS = 0.17                   # half the distance between the slits
SP = 0.42                   # the drawn fringe spacing on the wall
YDARK = SP / 2              # the first dark fringe above the axis
HW = 1.05                   # half the height of the wall

ALT = ("Two panels, seen from the side. (a) A laser on the left shines on a screen with two narrow slits close "
       "together. The light spreads out from the slits to a wall on the right, where it makes a strip of bright and "
       "dark fringes. (b) The same, but a card covers the lower slit, so the light spreads from the upper slit "
       "alone. The wall is left blank, with a question mark where the first dark fringe was in (a).")


def setup(c, card):
    c.path([(-2.3, -0.2), (-1.25, -0.2), (-1.25, 0.2), (-2.3, 0.2)], color="ink", width=style.VECTOR, fill="muted!45",
           closed=True)
    c.path([(-1.25, -0.27), (0.0, -0.27), (0.0, 0.27), (-1.25, 0.27)], color=None, fill="accent!30", closed=True)
    w = 0.045
    for y0, y1 in ((-HW, -HS - w), (-HS + w, HS - w), (HS + w, HW)):
        c.segment((0.0, y0), (0.0, y1), color="ink", width=1.6)
    slits = [HS] if card else [HS, -HS]
    for ys in slits:
        c.path([(0.0, ys), (XW, HW), (XW, -HW)], color=None, fill="accent!12", closed=True)
    if card:
        c.path([(-0.16, -0.5), (-0.05, -0.5), (-0.05, 0.05), (-0.16, 0.05)], color="ink", width=style.VECTOR,
               fill="muted!70", closed=True)
    c.segment((XW, -HW - 0.1), (XW, HW + 0.1), color="ink", width=1.6)
    c.text((-1.775, -0.2), "laser", pos="below", gap=3)
    c.text((0.0, HW), "two slits", pos="above", gap=3)
    c.text((XW, -HW - 0.1), "wall", pos="below", gap=3)


@figure("e3-07-predict", size=(W(0.75), 1.75), panels=2, share=True, alt=ALT)
def predict(a, b):
    setup(a, False)
    x0, x1 = XW + 0.04, XW + 0.26
    edges = np.linspace(-HW, HW, 211)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        v = math.cos(math.pi * 0.5 * (e0 + e1) / SP) ** 2
        top = min(HW, e1 + 0.004)
        a.path([(x0, e0), (x1, e0), (x1, top), (x0, top)], color=None, fill=grey(v), closed=True)
    a.path([(x0, -HW), (x1, -HW), (x1, HW), (x0, HW)], color="ink", width=style.CONSTR, closed=True)
    a.caption = "two slits"
    setup(b, True)
    b.path([(x0, -HW), (x1, -HW), (x1, HW), (x0, HW)], color="ink", width=style.CONSTR, closed=True)
    b.segment((x1, YDARK), (x1 + 0.12, YDARK), color="ink", width=style.VECTOR)
    b.label((x1 + 0.12, YDARK), "?", pos="right", gap=2, math=False)
    b.segment((-0.1, -0.48), (-0.35, -0.95), color="muted", width=style.CONSTR)
    b.text((-0.35, -0.95), "card", pos="left", gap=2)
    b.caption = "one slit covered"
