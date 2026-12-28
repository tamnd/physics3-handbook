"""E3, Chapter 9, fig:fpi-beams. The many beams between two parallel mirrors (der:fpi-airy), drawn at a slant so
that they stay apart (in the text the light may run along the normal, theta = 0).

Two thin mirrors, parallel and vertical, the distance d apart, with the index n between them. A beam of field E_0
comes from the upper left and enters the gap through the first mirror; in the gap it runs at the angle THETA = 10
degrees to the normal (the mirrors are drawn thin, so the beam is drawn straight through them). At each mirror part
of the light reflects and part passes. The beams that leave on the right, parallel to the beam that came in, are
TE_0, TRE_0, TR^2E_0: each is one round trip behind the one before it and R times weaker in field, and each is drawn
in a fainter tint of the accent (FADE). The beams in the gap fade in the same steps. The beams that leave on the left
are drawn faint, in grey.
"""

import math

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

THETA = 10.0                # degrees, in the gap
D = 2.2                     # the drawn gap
MT = 0.07                   # the drawn thickness of a mirror
LIN, LOUT, LLEFT = 1.5, 1.3, 0.9    # the drawn lengths of the beam that comes in, of those out on the right and left
NOUT = 3                    # labelled beams out on the right
FADE = ["accent", "accent!60", "accent!35", "accent!20"]
LEFT = "muted!55"
assert len(FADE) == NOUT + 1

T = math.tan(math.radians(THETA))
U = np.array([math.cos(math.radians(THETA)), -math.sin(math.radians(THETA))])   # the way of the beam, right and down
V = np.array([-U[0], U[1]])                                                       # after a reflection, left and down
STEP = D * T                # the drop of one crossing of the gap
TOP = 0.75                  # the mirrors reach this far above the point where the light enters
BOT = -(2 * NOUT + 0.6) * STEP

NAMES = ["TE_0", "TRE_0", "TR^2E_0"]

ALT = ("A sketch of two parallel mirrors, upright, a distance d apart, with a medium of index n between them. A beam "
       "of field E 0 comes in from the upper left and enters the gap through the left mirror, where it runs at the "
       "angle theta to the normal. It bounces back and forth between the mirrors, going down a little at each "
       "crossing. At each meeting with the right mirror a beam leaves to the right, parallel to the beam that came "
       "in: T E 0, then T R E 0, then T R squared E 0, each fainter than the one before, and so on. At each meeting "
       "with the left mirror a faint beam leaves to the left.")


def mirror(c, x):
    c.path([(x - MT / 2, BOT), (x + MT / 2, BOT), (x + MT / 2, TOP), (x - MT / 2, TOP)], color="ink",
           width=style.CTRL, fill="muted!30", closed=True)


@figure("e3-09-beams", size=(W(1.0), 2.5), alt=ALT)
def beams(c):
    mirror(c, 0.0)
    mirror(c, D)
    p = np.array([0.0, 0.0])
    ray(c, p - LIN * U, p, width=style.CURVE, at=0.5)
    c.label(p - LIN * U, "E_0", pos="above left", gap=2)
    # the first reflection at the left mirror leaves to the left, faint
    ray(c, p, p + LLEFT * V, color=LEFT, width=style.CTRL, at=0.6)
    hits = [p]
    for k in range(2 * NOUT + 1):
        q = hits[-1] + (D if k % 2 == 0 else -D, -STEP)
        hits.append(q)
    for k in range(2 * NOUT + 1):
        col = FADE[(k + 1) // 2]
        a, b = hits[k], hits[k + 1]
        if k == 2 * NOUT:
            b = a + 0.45 * (b - a)
        c.segment(a, b, color=col, width=style.CURVE if k == 0 else style.VECTOR)
    for k in range(NOUT):
        q = hits[2 * k + 1]
        ray(c, q, q + LOUT * U, color=FADE[k], width=style.CURVE if k == 0 else style.VECTOR, at=0.55)
        c.label(q + LOUT * U, NAMES[k], pos="right", gap=3)
        r = hits[2 * k + 2]
        if k < NOUT - 1:
            ray(c, r, r + LLEFT * V, color=LEFT, width=style.CTRL, at=0.6)
    c.label(hits[2 * NOUT - 1] + LOUT * U + (0.0, -0.5), r"\ldots", pos="right", gap=3)
    # the normal and the angle in the gap, the gap and the index
    c.segment((0.0, 0.0), (1.15, 0.0), color="muted", width=style.CTRL, dash="dashed")
    c.angle((0.0, 0.0), hits[1], (1.15, 0.0), r=48)
    c.label((1.13, -0.06), r"\theta", pos="right", gap=1)
    ph.dimension(c, (0.0, TOP + 0.12), (D, TOP + 0.12), "d")
    c.label((D / 2, -1.0 * STEP), "n", pos="center", gap=0)
