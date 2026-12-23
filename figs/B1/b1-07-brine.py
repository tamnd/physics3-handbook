"""B1, Chapter 7, fig:bol-brine, Section 5 (why salt lowers the freezing point). Molecules at the face of ice in
water, not to scale. (a) Pure water at 0 °C: as many molecules leave the ice each second as join it. (b) Salt water
at 0 °C: ions take some of the places in the liquid, so fewer molecules of water strike the ice and join it, while as
many leave it as before; the ice melts until the water is colder. The positions come from a fixed random seed, so
the drawing is the same each time."""

import math
import random

from phb.figlib import figure

ALT = ("Two drawings of a block of ice at the left and liquid at the right, with molecules as dots. The ice is a "
       "regular lattice of dots on a grey ground, labelled ice; the liquid has loose dots. (a) Pure water: three "
       "arrows carry dots away from the face of the ice into the water, and three arrows bring dots from the water "
       "to the face. (b) Salt water: some places in the liquid hold open circles of two sizes, labelled ions; "
       "three arrows carry dots away from the ice, and one arrow brings a dot to it.")

ICE, W, TOP = 1.6, 4.0, 3.1
LEAVE = (0.6, 1.5, 2.4)
JOIN = (1.05, 1.95, 2.85)
IONS_BIG = ((3, 7), (2, 4), (5, 2), (4, 0))      # (column, row) of the water places that ions take
IONS_SMALL = ((5, 7), (3, 1), (6, 5))


def leave_arrow(y):
    return (ICE - 0.08, y), (ICE + 0.55, y + 0.12)


def join_arrow(y):
    return (ICE + 0.62, y), (ICE + 0.08, y)


def dist(p, a, b):
    """The distance from p to the segment from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


def liquid(joins):
    """The places of the molecules of the liquid, keyed by (column, row), away from the arrows."""
    rng = random.Random(11)
    segs = [leave_arrow(y) for y in LEAVE] + [join_arrow(y) for y in joins]
    pts = {}
    for i in range(7):
        for j in range(8):
            p = (ICE + 0.3 + i * 0.335 + rng.uniform(-0.07, 0.07), 0.22 + j * 0.375 + rng.uniform(-0.06, 0.06))
            if all(dist(p, a, b) > 0.2 for a, b in segs):
                pts[(i, j)] = p
    return pts


def scene(cv, joins, ions):
    cv.region([(0, 0), (ICE, 0), (ICE, TOP), (0, TOP)], color="muted", k=0.75)
    cv.region([(ICE, 0), (W, 0), (W, TOP), (ICE, TOP)], color="accent", k=0.85)
    for i in range(5):
        for j in range(9):
            leaving = i == 4 and round(0.3 + j * 0.3, 1) in LEAVE
            cv.point((0.2 + i * 0.3, 0.3 + j * 0.3), color="accent" if leaving else "ink", r=1.3)
    pts = liquid(joins)
    for key, p in pts.items():
        if ions and key in IONS_BIG:
            cv.point(p, color="ink", r=2.6, hollow=True)
        elif ions and key in IONS_SMALL:
            cv.point(p, color="ink", r=1.8, hollow=True)
        else:
            cv.point(p, color="ink", r=1.3)
    for y in LEAVE:
        cv.arrow(*leave_arrow(y), color="accent", width=0.8)
    for y in joins:
        a, b = join_arrow(y)
        cv.point(a, color="accent", r=1.3)
        cv.arrow(a, b, color="accent", width=0.8)
    cv.text((ICE / 2, 0.0), "ice", pos="below")
    return pts


@figure("b1-07-brine", size=(4.8, 2.3), panels=2, alt=ALT)
def brine(a, b):
    scene(a, JOIN, False)
    a.text(((ICE + W) / 2, 0.0), "water", pos="below")
    a.caption = "pure water"
    a.view(-0.2, W + 0.2, -0.5, TOP + 0.6)

    pts = scene(b, JOIN[1:2], True)
    assert all(k in pts for k in IONS_BIG + IONS_SMALL)
    top = (pts[(3, 7)], pts[(5, 7)])
    for p, r in zip(top, (0.12, 0.09)):
        b.segment((p[0], p[1] + r), ((top[0][0] + top[1][0]) / 2, TOP + 0.22), color="ink", width=0.5)
    b.text(((top[0][0] + top[1][0]) / 2, TOP + 0.22), "ions", pos="above")
    b.text(((ICE + W) / 2, 0.0), "salt water", pos="below")
    b.caption = "salt water"
    b.view(-0.2, W + 0.2, -0.5, TOP + 0.6)
