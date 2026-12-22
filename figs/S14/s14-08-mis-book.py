"""S14, Chapter 8, fig:trd-mis-book (mis:trd-weight-normal-pair). A book of weight 10 N in three cases (BOOK of
_s14_08b). Top: the scene. Bottom: the forces on the book, drawn on a small box, to one scale (0.03 per newton).
(a) On a table: weight 10 N, push of the table 10 N. (b) A hand presses down with 15 N: the push of the table is 25 N.
(c) The table is pulled away and the book falls: the weight alone. The weight is the same in all three.
"""

import numpy as np
from _s14_08a import book, table
from _s14_08b import BOOK

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.03          # the length of the arrow of 1 N
YB = 0.6          # the height of the middle of the box of the forces
assert BOOK == [(10.0, 0.0, 10.0), (10.0, 15.0, 25.0), (10.0, 0.0, 0.0)]

ALT = ("Three panels. Each shows a scene at the top and the forces on the book under it, drawn on a small box. "
       "(a) A book lies on a table. Under it, an arrow down marked weight and an arrow up of the same length marked "
       "push of the table. (b) A hand presses down on the book on the table. Under it, the same arrow of the weight, "
       "a longer arrow down marked push of the hand, and an arrow up, marked push of the table, as long as the two "
       "down arrows together. (c) The table has moved to the right and the book falls beside it. Under it, the same "
       "arrow of the weight, alone.")


def hand(c, x, y):
    """A flat hand pressing down at (x, y), its arm going up to the right."""
    c.rounded_rect(x - 0.12, y, x + 0.1, y + 0.06, 0.03, color="ink", width=style.CTRL, fill="white")
    c.path([(x + 0.06, y + 0.06), (x + 0.22, y + 0.36)], color="ink", width=3.0)


def forces(c, w, h, t):
    """The forces on the book drawn on a small box: the weight w, the push of the hand h, the push of the table t."""
    c.rounded_rect(-0.14, YB - 0.05, 0.14, YB + 0.05, 0.01, color="ink", width=style.CTRL, fill="muted!45")
    ph.force(c, (-0.07, YB - 0.05), (0.0, -K * w), kind="weight")
    c.text((-0.07, YB - 0.05 - K * w / 2), "weight", pos="left", gap=3, color="series1")
    if h:
        ph.force(c, (0.07, YB - 0.05), (0.0, -K * h), kind="push")
        c.text((0.07, YB - 0.05 - K * h / 2), "push of the hand", pos="right", gap=3)
    if t:
        ph.force(c, (0.0, YB + 0.05), (0.0, K * t), kind="normal")
        c.text((0.0, YB + 0.05 + K * t / 2), "push of the table", pos="right", gap=3, color="series3")


@figure("s14-08-mis-book", panels=3, size=(5.3, 3.4), share=True, alt=ALT)
def mis_book(a, b, c):
    top = 2.1
    for p in (a, b, c):
        p.view(-0.95, 1.0, 0.0, 2.7)              # one window for the three panels
    for p in (a, b):
        table(p, -0.35, 0.35, top, leg=0.3)
        book(p, -0.2, top, w=0.4, h=0.1)
    hand(b, 0.0, top + 0.1)
    table(c, 0.15, 0.85, top, leg=0.3)
    book(c, -0.35, top - 0.2, w=0.4, h=0.1)
    for p, (w, h, t) in zip((a, b, c), BOOK):
        forces(p, w, h, t)
