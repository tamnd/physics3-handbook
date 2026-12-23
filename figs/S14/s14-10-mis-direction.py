"""S14, Chapter 10, fig:frc-mis-direction (mis:frc-opposes-motion). Two bodies on which friction does not point
against the motion. (a) A book at rest on a board propped at h / d = 0.30: the friction of the board on the book
points up the slope, and a dashed arrow from its lower end shows how it would slide with no friction (down the
slope). (b) A box on the flat bed of a truck that speeds up to the right (acceleration arrow a, as in Chapter 3): the
friction of the bed on the box points forward, and a dashed arrow shows that on a bed with no friction the box would
slide back along the bed. Only the friction is drawn; no numbers.
"""

import math

import numpy as np

from _s14_03a import acc_arrow
from _s14_10a import board, book_on
from _s14_10b import wheel_plain

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 2.2
HD = 0.30
H = L * HD / math.sqrt(1 + HD * HD)
FL = 0.5                                  # the length of the friction arrows

ALT = ("Two panels. (a) A book lies on a board that is propped up at its right end. From the upper end of the book "
       "an arrow points up the slope, marked friction of the board. From its lower end a dashed arrow points down the "
       "slope, marked slide without friction. (b) A truck with a flat bed, facing right, with an arrow above it that "
       "points to the right, marked a. A box stands on the bed. From the front of the box an arrow along the bed "
       "points forward, marked friction of the bed. Above the box a dashed arrow points backward, marked "
       "slide without friction.")


@figure("s14-10-mis-direction", size=(5.3, 1.9), aspect="equal", alt=ALT)
def mis_direction(c):
    # (a) the book at rest on the board
    s = board(c, 0.0, L, H, prop=True, ground=(0.2, 0.2))
    b = book_on(c, s, 1.0, w=0.5, h=0.11)
    tf = ph.force(c, b.corner("bottom right") + 0.03 * s.n, FL * s.u, kind="friction")
    c.text(tuple(tf), "friction of the board", pos="above left", gap=3, color=ph.FORCES["friction"])
    p = b.corner("bottom left") + 0.03 * s.n
    q = p - 0.45 * s.u
    c.path([tuple(p), tuple(q)], color="ink", width=style.CTRL, dash="dashed", arrow="->")
    c.text(tuple(q), "slide without friction", pos="above left", gap=3)
    c.text((L / 2, -0.25), "(a) a book at rest on a slope", pos="below", gap=2)

    # (b) the box on the bed of a truck that speeds up
    x0, y0, r = 3.0, 0.0, 0.2
    ph.ground(c, x0 - 0.15, x0 + 3.55, y0)
    bed = y0 + 2 * r + 0.05
    c.path([(x0, bed - 0.08), (x0 + 2.75, bed - 0.08), (x0 + 2.75, bed), (x0, bed)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!45")
    c.path([(x0 + 2.75, bed - 0.08), (x0 + 3.4, bed - 0.08), (x0 + 3.4, bed + 0.35), (x0 + 3.17, bed + 0.62),
            (x0 + 2.75, bed + 0.62)], color="ink", width=style.VECTOR, closed=True, fill="muted!30")
    c.path([(x0 + 2.85, bed + 0.3), (x0 + 3.25, bed + 0.3), (x0 + 3.25, bed + 0.36), (x0 + 3.11, bed + 0.52),
            (x0 + 2.85, bed + 0.52)], color="ink", width=style.CTRL, closed=True, fill="white")
    for xw in (x0 + 0.4, x0 + 3.0):
        wheel_plain(c, (xw, y0 + r), r)
    bx0, bx1, bh = x0 + 0.08, x0 + 0.46, 0.38
    c.path([(bx0, bed), (bx1, bed), (bx1, bed + bh), (bx0, bed + bh)], color="ink", width=style.CTRL, closed=True,
           fill="muted!20")
    ph.force(c, np.array([bx1 + 0.03, bed + 0.03]), (FL, 0.0), kind="friction")
    c.text((bx1 + 0.06, bed + 0.08), "friction of the bed", pos="above right", gap=2, color=ph.FORCES["friction"])
    p = np.array([bx0 + 0.35, bed + bh + 0.1])
    q = p - (0.6, 0.0)
    c.path([tuple(p), tuple(q)], color="ink", width=style.CTRL, dash="dashed", arrow="->")
    c.text(tuple((p + q) / 2), "slide without friction", pos="above", gap=4)
    acc_arrow(c, (x0 + 1.9, bed + 1.0), (x0 + 2.5, bed + 1.0))
    c.label((x0 + 2.2, bed + 1.0), r"\mathbf{a}", pos="above", gap=3)
    c.text((x0 + 1.7, -0.25), "(b) a box on a truck that speeds up", pos="below", gap=2)
