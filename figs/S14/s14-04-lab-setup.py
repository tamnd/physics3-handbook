"""S14, Chapter 4, fig:ffa-lab-setup. The set-up of the acoustic lab, seen from the side (not to scale).

A ledge (a table top) on the left, with a small ball on its edge and a ruler held flat to tap it off from the side.
Below the edge: a cushion on the floor with a book on top. The phone with phyphox lies on the floor beside the cushion.
The height h is measured from the top of the book to the bottom of the ball. Dashed arcs show the sound of the tap on
its way down to the phone.
"""

import numpy as np

from _s14_04b import book

from phb.figlib import figure, style
from phb.figlib import physics as ph

LEDGE = 2.0       # the height of the ledge in the drawing
R = 0.07
EDGE = 1.2        # the x of the edge of the ledge

ALT = ("A side view of a table on the left with a small ball on its right edge and a ruler beside the ball. Below "
       "the edge, a cushion lies on the floor with a book on top. A phone lies on the floor to the right of the "
       "cushion. A dashed line shows the path of the ball down to the book, and a dimension marked h goes from the "
       "top of the book up to the bottom of the ball. Dashed arcs spread from the ball down toward the phone. Words "
       "name the ledge, the ball, the ruler, the book, the cushion, the phone and the tape measure.")


@figure("s14-04-lab-setup", size=(5.1, 2.5), alt=ALT)
def setup(c):
    ph.ground(c, -0.4, 3.9, y=0.0)
    # the ledge: a table with a leg
    c.rounded_rect(-0.3, LEDGE - 0.1, EDGE, LEDGE, 0.02, color="ink", width=style.CTRL, fill="muted!35")
    c.path([(0.0, LEDGE - 0.1), (0.0, 0.0)], color="ink", width=2.0)
    c.text((0.35, LEDGE - 0.1), "ledge", pos="below", gap=3)
    ball = np.array([EDGE - R, LEDGE + R])
    ph.ball(c, ball, r=R, fill="accent", k=0.45)
    c.text(ball + (0, R), "ball", pos="above", gap=2)
    # the ruler, held flat on the ledge, about to tap the ball from the side
    c.rounded_rect(EDGE - 1.0, LEDGE + 0.01, EDGE - 0.12, LEDGE + 0.05, 0.01, color="ink", width=style.CTRL,
                   fill="white")
    c.arrow((EDGE - 0.55, LEDGE + 0.22), (EDGE - 0.3, LEDGE + 0.22), color="ink", width=style.CTRL)
    c.text((EDGE - 0.75, LEDGE + 0.05), "ruler", pos="above", gap=3)
    # the cushion and the book
    xb = EDGE - 0.05
    c.rounded_rect(xb - 0.45, 0.0, xb + 0.45, 0.2, 0.09, color="ink", width=style.CTRL, fill="muted!20")
    book(c, xb - 0.32, 0.2, w=0.64, h=0.1)
    c.text((xb - 0.45, 0.1), "cushion", pos="left", gap=3)
    c.text((xb + 0.32, 0.3), "book", pos="above right", gap=2)
    # the path of the fall and the height
    c.path([ball - (0, R), (ball[0], 0.3)], color="accent", width=style.CTRL, dash="dashed")
    ph.dimension(c, (xb + 0.75, 0.3), (xb + 0.75, LEDGE), label="h", offset=0.0, color="ink")
    c.path([(xb + 0.32, 0.3), (xb + 0.85, 0.3)], color="muted", width=style.AXIS)
    c.path([(EDGE, LEDGE), (xb + 0.85, LEDGE)], color="muted", width=style.AXIS)
    c.text((xb + 0.75, 1.15), "tape measure", pos="right", gap=6)
    # the phone on the floor
    xp = xb + 1.6
    c.rounded_rect(xp - 0.3, 0.0, xp + 0.3, 0.06, 0.02, color="ink", width=style.CTRL, fill="ink!70")
    c.text((xp, 0.06), "phone with phyphox", pos="above", gap=3)
    # the sound of the tap
    for r in (0.35, 0.6, 0.85):
        a = np.linspace(-1.25, -0.55, 20)
        c.path([(ball[0] + r * np.cos(t), ball[1] + r * np.sin(t)) for t in a], color="muted", width=style.CTRL,
               dash="dashed")
