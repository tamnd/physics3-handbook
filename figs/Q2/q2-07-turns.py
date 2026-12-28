"""Q2, Chapter 7, fig:agm-turns. A card after two turns of 30 degrees about fixed axes, in both orders.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import act, between, flat, mul, near, turn  # noqa: E402

ONE = mul(turn("y", 30), turn("x", 30))
TWO = mul(turn("x", 30), turn("y", 30))
assert near(between(ONE, TWO), 15.4, 1) and near(between(mul(turn("y", 10), turn("x", 10)), mul(turn("x", 10), turn("y", 10))), 1.74, 2)
CARD = [(0.7, -1.05, 0), (0.7, 1.05, 0), (-0.7, 1.05, 0), (-0.7, -1.05, 0)]
ALT = ("Three pictures of a card in space, with the axes x, y and z as thin grey lines. a: the card after a turn about x and "
       "then about y. b: the card after a turn about y and then about x. It points in another direction. c: the outlines of "
       "both cards together. One is black and one is red, and they are turned against each other by about 15 degrees.")


def see(p):
    return flat(p, side=25, up=50)


def card(c, m, color, fill):
    pts = [see(act(m, p)) for p in CARD]
    if fill:
        c.region(pts, color="muted", k=0.8, edge="ink")
        c.point(see(act(m, (0.5, -0.8, 0))), color="accent", r=2.6)
        c.segment(see(act(m, (0.0, -0.8, 0))), see(act(m, (0.0, 0.8, 0))), color="ink", width=style.VECTOR)
    else:
        c.path(pts, color=color, width=style.CURVE, closed=True)
        c.point(see(act(m, (0.5, -0.8, 0))), color=color, r=2.4)


@figure("q2-07-turns", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def turns(*canvases):
    names = ("first about $x$", "first about $y$", "both")
    for c, m, name in zip(canvases, ((ONE,), (TWO,), (ONE, TWO)), names):
        for e, n, pos in (((1.75, 0, 0), "x", "below left"), ((0, 1.75, 0), "y", "right"), ((0, 0, 1.5), "z", "above")):
            c.arrow((0, 0), see(e), color="muted", width=style.CTRL)
            c.label(see(e), n, pos=pos, size="footnotesize", gap=2)
        for i, k in enumerate(m):
            card(c, k, "accent" if i else "ink", len(m) == 1)
        c.view(-1.7, 2.0, -1.75, 1.35)
        c.caption = name
